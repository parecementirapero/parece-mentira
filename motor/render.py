"""Renderiza un episodio descrito en JSON a MP4 9:16.

Uso:
  python3 -m motor.render <episodio.json> [--salida DIR] [--hoja] [--cada 2] [--desde S --hasta S]

  --hoja     solo genera la hoja de fotogramas (1 cada --cada s) para revisar, sin vídeo
  --desde/--hasta  renderiza un tramo (pruebas rápidas)
  --look    look de color: oled (por defecto) o ninguno (motor/look.py)
"""
import argparse
import datetime as dt
import hashlib
import json
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from .core import W, H, FPS, rgb, lerp_arr, vineta, EASE
from .elementos import crear
from . import tiempos
from .subtitulos import SubtitulosKaraoke, SubtitulosPalabra
from . import musica as musica_mod
from . import sfx as sfx_mod
from . import look as look_mod

AQUI = os.path.dirname(os.path.abspath(__file__))
FUENTE = os.path.join(AQUI, "fuentes", "Poppins-Bold.ttf")

# Color del MP4 (DECISIONS.md, 2026-12-10): los fotogramas son RGB de rango completo; se pasan a YUV con la matriz
# BT.709 de forma explícita y el archivo se etiqueta. Sin esto ffmpeg usa BT.601 y no etiqueta nada, y los móviles
# (que suponen BT.709 en HD) enseñan el verde y el cian más apagados y el rojo tirando a naranja.
COLOR_VF = "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p"
COLOR_TAGS = ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]


# ====================================================================== fondos
def fondo_img(spec):
    t = spec.get("tipo", "degradado")
    cols = spec.get("colores", ["#1b1f3b", "#0b0d1a"])
    if t == "radial":
        cx, cy = spec.get("centro", [W / 2, H * 0.35])
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt((x - cx) ** 2 + (y - cy) ** 2) / spec.get("radio", H * 0.8)
        u = np.clip(d, 0, 1)
    else:
        u = np.linspace(0, 1, H, dtype=np.float32)[:, None].repeat(W, 1)
    if len(cols) == 3:
        arr = np.where((u < 0.5)[..., None], lerp_arr(cols[0], cols[1], np.clip(u * 2, 0, 1)),
                       lerp_arr(cols[1], cols[2], np.clip(u * 2 - 1, 0, 1)))
    else:
        arr = lerp_arr(cols[0], cols[1], u)
    # grano muy suave para que el degradado no haga bandas
    rng = np.random.default_rng(1)
    arr = arr + rng.normal(0, 1.4, arr.shape[:2])[..., None]
    out = np.concatenate([np.clip(arr, 0, 255), np.full((H, W, 1), 255.0)], 2).astype(np.uint8)
    return Image.fromarray(out, "RGBA")


# ====================================================================== transiciones
def _desenfoque_h(img, k):
    """Desenfoque de movimiento horizontal barato (reducir y ampliar en x)."""
    if k < 2:
        return img
    return img.resize((max(8, int(W / k)), H), Image.BILINEAR).resize((W, H), Image.BILINEAR)


def _latigazo(prev, cur, u):
    """Barrido rápido de cámara con desenfoque de movimiento (como en los vídeos objetivo)."""
    k = 1 + 34 * math.sin(math.pi * u)
    off = int(W * u)
    comp = Image.new("RGBA", (W, H))
    comp.alpha_composite(_desenfoque_h(prev, k).crop((off, 0, W, H)), (0, 0))
    comp.alpha_composite(_desenfoque_h(cur, k).crop((0, 0, off, H)), (W - off, 0))
    return comp


def _zoom_paso(prev, cur, u):
    """Entra en la escena siguiente atravesando la anterior (zoom + fundido)."""
    z1 = 1 + 0.9 * u
    cw, ch = W / z1, H / z1
    a = prev.crop((int((W - cw) / 2), int((H - ch) / 2), int((W + cw) / 2), int((H + ch) / 2))).resize((W, H), Image.BILINEAR)
    z2 = 1.35 - 0.35 * u
    cw, ch = W / z2, H / z2
    b = cur.crop((int((W - cw) / 2), int((H - ch) / 2), int((W + cw) / 2), int((H + ch) / 2))).resize((W, H), Image.BILINEAR)
    return Image.blend(a, b, u)


# ====================================================================== escena
class Escena:
    def __init__(self, spec, base_dir):
        self.s = spec
        self.ini = float(spec["inicio"])
        self.fin = float(spec["fin"])
        self.fondo = fondo_img(spec.get("fondo", {}))
        self.elems = [crear(e, base_dir) for e in spec.get("elementos", []) if not e.get("hud")]
        # elementos "hud": se pintan después de la cámara (no se recortan al acercar el plano)
        self.hud = [crear(e, base_dir) for e in spec.get("elementos", []) if e.get("hud")]
        cam = spec.get("camara", {})
        self.foco = cam.get("foco")  # [[x0, y0], [x1, y1]] punto que queda en el centro del encuadre
        self.zoom = cam.get("zoom", [1.0, 1.04])
        self.pan = cam.get("pan", [[0, 0], [0, -24]])
        self.temblor = cam.get("temblor", 0)
        self.entrada = spec.get("entrada", "fundido")
        self.dur_entrada = spec.get("dur_entrada", 0.35)
        self.vineta = spec.get("vineta", 0.5)

    def frame(self, t_abs, vin_cache):
        t = t_abs - self.ini
        dur = max(self.fin - self.ini, 1e-3)
        u = EASE["suave"](min(max(t / dur, 0), 1))
        dx = self.pan[0][0] + (self.pan[1][0] - self.pan[0][0]) * u
        dy = self.pan[0][1] + (self.pan[1][1] - self.pan[0][1]) * u
        if self.temblor:
            dx += self.temblor * math.sin(t * 23.0)
            dy += self.temblor * math.cos(t * 19.0)
        img = self.fondo.copy()
        for e in self.elems:
            e.dibujar(img, t, (dx, dy))
        z = self.zoom[0] + (self.zoom[1] - self.zoom[0]) * u
        if abs(z - 1) > 1e-3:
            cw, ch = W / z, H / z
            cx, cy = W / 2, H / 2
            if self.foco:
                (fx0, fy0), (fx1, fy1) = self.foco
                cx = min(max(fx0 + (fx1 - fx0) * u, cw / 2), W - cw / 2)
                cy = min(max(fy0 + (fy1 - fy0) * u, ch / 2), H - ch / 2)
            img = img.crop((int(cx - cw / 2), int(cy - ch / 2),
                            int(cx + cw / 2), int(cy + ch / 2))).resize((W, H), Image.BICUBIC)
        for e in self.hud:
            e.dibujar(img, t, (0, 0))
        if self.vineta:
            k = round(self.vineta, 2)
            if k not in vin_cache:
                vin_cache[k] = vineta(k)
            img.alpha_composite(vin_cache[k])
        return img


# ====================================================================== subtítulos
class Subtitulos:
    def __init__(self, lineas, estilo):
        self.l = lineas
        self.e = estilo
        self.font = ImageFont.truetype(FUENTE, estilo.get("tam", 66))
        self.cache = {}

    def _render(self, texto):
        if texto in self.cache:
            return self.cache[texto]
        f = self.font
        maxw = self.e.get("ancho_max", 900)
        lineas = []
        for parte in texto.split("\n"):
            pal, cur = parte.split(), ""
            for p in pal:
                prueba = (cur + " " + p).strip()
                if f.getlength(prueba) > maxw and cur:
                    lineas.append(cur)
                    cur = p
                else:
                    cur = prueba
            if cur:
                lineas.append(cur)
        asc, desc = f.getmetrics()
        lh = int((asc + desc) * 1.08)
        w = int(max(f.getlength(x) for x in lineas)) + 80
        h = lh * len(lineas) + 80
        img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        sombra = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ds, d = ImageDraw.Draw(sombra), ImageDraw.Draw(img)
        for i, ln in enumerate(lineas):
            x = (w - f.getlength(ln)) / 2
            y = 40 + i * lh
            ds.text((x, y + 6), ln, font=f, fill=(0, 0, 10, 200), stroke_width=10, stroke_fill=(0, 0, 10, 200))
            d.text((x, y), ln, font=f, fill=(255, 255, 255, 255), stroke_width=self.e.get("contorno", 5),
                   stroke_fill=(16, 14, 32, 255))
        sombra = sombra.filter(ImageFilter.GaussianBlur(9))
        sombra.alpha_composite(img)
        self.cache[texto] = sombra
        return sombra

    def dibujar(self, lienzo, t):
        for ln in self.l:
            if ln["inicio"] <= t < ln["fin"]:
                spr = self._render(ln["texto"])
                k = min(1.0, (t - ln["inicio"]) / 0.12)
                esc = 0.9 + 0.1 * EASE["rebote"](k)
                if esc < 0.999:
                    spr = spr.resize((int(spr.width * esc), int(spr.height * esc)), Image.BICUBIC)
                if k < 1:
                    r, g, b, a = spr.split()
                    spr = Image.merge("RGBA", (r, g, b, a.point(lambda v: int(v * min(1, k * 1.5)))))
                cy = self.e.get("y", 1430)
                lienzo.alpha_composite(spr, (int((W - spr.width) / 2), int(cy - spr.height / 2)))
                return


# ====================================================================== episodio
class Episodio:
    def __init__(self, ruta):
        self.ruta = os.path.abspath(ruta)
        self.dir = os.path.dirname(self.ruta)
        with open(self.ruta, encoding="utf-8") as fh:
            self.s = json.load(fh)
        s = self.s
        self.audio = self._abs(s["audio"]) if s.get("audio") else None
        self.dur_audio = tiempos.duracion(self.audio) if self.audio else None
        self.duracion = float(s.get("duracion") or (self.dur_audio + s.get("cola", 0.5)))
        self.escenas = [Escena(e, self.dir) for e in s["escenas"]]
        self.escenas.sort(key=lambda e: e.ini)
        est = s.get("estilo_subtitulos", {})
        if est.get("modo", "karaoke") == "clasico":
            self.subs = Subtitulos(self._subtitulos(), est)
        elif est.get("modo") == "palabra":
            self.subs = SubtitulosPalabra(self._subtitulos(), est)
        else:
            self.subs = SubtitulosKaraoke(self._subtitulos(), est)
        self._vin = {}
        self.grano = float(s.get("grano", 0.0))
        self.look = look_mod.nombre(s)
        self._granos = None

    def _abs(self, p):
        return p if os.path.isabs(p) else os.path.join(self.dir, p)

    def _subtitulos(self):
        s = self.s
        if "subtitulos" in s and isinstance(s["subtitulos"], list):
            return s["subtitulos"]
        src = s.get("subtitulos", {})
        if isinstance(src, dict) and src.get("srt"):
            return tiempos.leer_srt(self._abs(src["srt"]))
        if isinstance(src, dict) and src.get("alineacion"):
            pal = tiempos.palabras_de_alineacion(self._abs(src["alineacion"]))
            return tiempos.trocear(pal, src.get("max_chars", 26))
        if s.get("guion") and self.dur_audio:
            return tiempos.proporcional(s["guion"], self.dur_audio, src.get("max_chars", 26) if isinstance(src, dict) else 26)
        return []

    def escena_en(self, t):
        act = [e for e in self.escenas if e.ini <= t < e.fin + 1e-6]
        return act[-1] if act else self.escenas[-1]

    def frame(self, t):
        esc = self.escena_en(t)
        img = esc.frame(t, self._vin)
        i = self.escenas.index(esc)
        dt_ = t - esc.ini
        if i > 0 and esc.entrada != "corte" and dt_ < esc.dur_entrada:
            prev = self.escenas[i - 1].frame(t, self._vin)
            u = EASE["suave"](dt_ / esc.dur_entrada)
            if esc.entrada == "barrido":
                off = int(W * (1 - u))
                comp = prev.copy()
                comp.alpha_composite(img.crop((0, 0, W - off, H)), (off, 0))
                img = comp
            elif esc.entrada == "desenfoque":
                img = _latigazo(prev, img, u)
            elif esc.entrada == "zoom":
                img = _zoom_paso(prev, img, u)
            else:
                img = Image.blend(prev, img, u)
        b = float(self.s.get("bucle") or 0)
        if b > 0 and t > self.duracion - b and i > 0:
            # cierre en bucle: los últimos `bucle` segundos se funden con el primer fotograma, para que al repetirse
            # el Short el final enlace con el principio sin salto (GUIA_CALIDAD §8)
            if getattr(self, "_primero", None) is None:
                self._primero = self.escenas[0].frame(self.escenas[0].ini, self._vin)
            img = Image.blend(img, self._primero, EASE["suave"](min(1.0, (t - (self.duracion - b)) / b)))
            img = look_mod.aplicar(img, self.look)
        else:
            # el look de color va antes de los subtítulos: el texto que se lee no cambia
            img = look_mod.aplicar(img, self.look)
            self.subs.dibujar(img, t)
        out = img.convert("RGB")
        if self.grano > 0:
            out = self._con_grano(out, t)
        return out

    def _con_grano(self, img, t):
        # grano fijo (textura de papel): uno animado multiplica el peso del MP4 por 20
        if self._granos is None:
            rng = np.random.default_rng(7)
            g = rng.normal(0, 255 * self.grano, (H // 2, W // 2)).astype(np.float32)
            g = np.repeat(np.repeat(g, 2, 0), 2, 1)
            g = np.asarray(Image.fromarray(np.clip(g + 128, 0, 255).astype(np.uint8)).filter(
                ImageFilter.GaussianBlur(0.8)), np.float32) - 128
            self._granos = g[..., None]
        arr = np.asarray(img, np.float32) + self._granos
        return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")

    # ------------------------------------------------------------------ salida
    def nombre(self):
        return f"{self.s['id']}_v{self.s.get('version', 1)}"

    def hoja(self, salida, cada=2.0):
        self.precalentar(min(4, os.cpu_count() or 1))
        ts = list(np.arange(0.25, self.duracion, cada))
        tw, th = (270, 480) if H > W else (480, 270)          # miniaturas con el formato del vídeo (9:16 o 16:9)
        miniaturas = [self.frame(float(t)).resize((tw, th), Image.LANCZOS) for t in ts]
        cols = 6 if H > W else 4
        filas = math.ceil(len(miniaturas) / cols)
        hoja = Image.new("RGB", (cols * (tw + 8), filas * (th + 30)), (20, 20, 24))
        d = ImageDraw.Draw(hoja)
        f = ImageFont.truetype(FUENTE, 20)
        for i, (t, m) in enumerate(zip(ts, miniaturas)):
            x, y = (i % cols) * (tw + 8) + 4, (i // cols) * (th + 30) + 26
            hoja.paste(m, (x, y))
            d.text((x, y - 24), f"{t:5.2f}s", font=f, fill=(230, 230, 230))
        os.makedirs(salida, exist_ok=True)
        ruta = os.path.join(salida, self.nombre() + "_hoja.jpg")
        hoja.save(ruta, quality=88)
        return ruta

    def _video(self, mp4, desde, n, extra=()):
        """Renderiza n fotogramas desde `desde` a un MP4 (vídeo solo, o con audio si `extra` trae sus argumentos)."""
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *extra,
               "-vf", COLOR_VF, "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-maxrate", "8M", "-bufsize", "16M", *COLOR_TAGS, mp4]
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for i in range(n):
            t = desde + i / FPS
            p.stdin.write(self.frame(t).tobytes())
            if i % 90 == 0:
                print(f"  {t:6.2f}s", file=sys.stderr, flush=True)
        p.stdin.close()
        if p.wait() != 0:
            raise SystemExit("ffmpeg falló")

    def precalentar(self, procesos=2):
        """Rasteriza de antemano (y en paralelo) todos los SVG del episodio a la caché de disco."""
        from concurrent.futures import ThreadPoolExecutor
        from .elementos import rasterizar
        pend = set()
        for e in self.s["escenas"]:
            for x in e.get("elementos", []):
                if x.get("tipo") == "imagen" and str(x.get("archivo", "")).lower().endswith(".svg"):
                    pend.add((os.path.join(self.dir, x["archivo"]), int(x.get("ancho", 600))))
        with ThreadPoolExecutor(max(1, procesos)) as ex:
            list(ex.map(lambda a: rasterizar(*a), sorted(pend)))
        return len(pend)

    def render(self, salida, desde=0.0, hasta=None, procesos=None):
        """procesos: nº de procesos en paralelo (por defecto, los núcleos de la máquina, máx. 4). Cada uno renderiza un
        tramo y luego se unen sin recodificar; el resultado es el mismo vídeo en menos tiempo."""
        os.makedirs(salida, exist_ok=True)
        hasta = self.duracion if hasta is None else min(hasta, self.duracion)
        n = int(round((hasta - desde) * FPS))
        mp4 = os.path.join(salida, self.nombre() + ".mp4")
        audio = self._audio_final(salida) if self.audio else None
        a_args = []
        if audio:
            a_args = ["-ss", f"{desde:.3f}", "-i", audio, "-filter_complex", f"[1:a]apad,atrim=0:{hasta - desde:.3f},aresample=48000[a]",
                      "-map", "0:v", "-map", "[a]", "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-ar", "48000"]
        procesos = procesos or min(4, os.cpu_count() or 1)
        self.precalentar(procesos)
        if procesos <= 1 or n < 120:
            self._video(mp4, desde, n, [*a_args, "-movflags", "+faststart", "-t", f"{hasta - desde:.3f}"])
        else:
            import multiprocessing as mp
            cortes = [round(n * i / procesos) for i in range(procesos + 1)]
            partes = [os.path.join(salida, f"_parte{i}.mp4") for i in range(procesos)]
            ctx = mp.get_context("fork")
            hijos = [ctx.Process(target=self._video, args=(partes[i], desde + cortes[i] / FPS, cortes[i + 1] - cortes[i])) for i in range(procesos)]
            for h in hijos: h.start()
            for h in hijos: h.join()
            if any(h.exitcode for h in hijos):
                raise SystemExit("falló un tramo del render en paralelo")
            lista = os.path.join(salida, "_partes.txt")
            open(lista, "w").write("".join(f"file '{os.path.abspath(x)}'\n" for x in partes))
            cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista]
            if audio:
                cmd += ["-ss", f"{desde:.3f}", "-i", audio, "-filter_complex", f"[1:a]apad,atrim=0:{hasta - desde:.3f},aresample=48000[a]",
                        "-map", "0:v", "-map", "[a]", "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-ar", "48000"]
            cmd += ["-c:v", "copy", "-movflags", "+faststart", "-t", f"{hasta - desde:.3f}", mp4]
            subprocess.check_call(cmd)
            for x in partes + [lista]: os.remove(x)
        srt = os.path.join(salida, self.nombre() + ".srt")
        tiempos.escribir_srt(self.subs.l, srt)
        self._manifiesto(salida, mp4, srt, n)
        return mp4

    def _audio_final(self, salida):
        """Voz (+ música de fondo) (+ efectos de sonido), a -19 LUFS (DECISIONS.md)."""
        m = self.s.get("musica")
        lufs = self.s.get("lufs", -19.0)
        mix = os.path.join(salida, self.nombre() + "_mezcla.wav")
        fx = None
        if self.s.get("sfx"):
            fx = sfx_mod.pista(self.s["sfx"], self.duracion + 0.2, os.path.join(salida, self.nombre() + "_sfx.wav"))
        if not m and not fx:
            subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", self.audio, "-af",
                                   f"loudnorm=I={lufs}:TP=-1.5:LRA=11,aresample=48000", "-ac", "2", mix])
            return mix
        pista = None
        if m and m.get("archivo"):
            pista = self._abs(m["archivo"])
        elif m:
            pista = os.path.join(salida, self.nombre() + "_musica.wav")
            musica_mod.generar(pista, self.duracion + (0.0 if m.get("bucle") else 0.2), m.get("generar", "curiosidad"), m.get("semilla", 1),
                               energia=m.get("energia"), bucle=bool(m.get("bucle")))
        self.musica_usada = pista
        return musica_mod.mezclar(self.audio, pista, mix, self.duracion, (m or {}).get("db", -17.0), lufs, sfx=fx,
                                  sfx_bajo_voz=self.s.get("sfx_bajo_voz", True))

    def _manifiesto(self, salida, mp4, srt, n):
        def sha(p):
            h = hashlib.sha256()
            with open(p, "rb") as fh:
                for b in iter(lambda: fh.read(1 << 20), b""):
                    h.update(b)
            return h.hexdigest()
        try:
            commit = subprocess.check_output(["git", "-C", AQUI, "rev-parse", "--short", "HEAD"],
                                             text=True, stderr=subprocess.DEVNULL).strip()
        except Exception:
            commit = None
        ff = subprocess.check_output(["ffmpeg", "-version"], text=True).splitlines()[0]
        man = {
            "id": self.s["id"], "version": self.s.get("version", 1),
            "creado": dt.datetime.now().isoformat(timespec="seconds"),
            "duracion_s": round(self.duracion, 3), "fotogramas": n, "fps": FPS, "resolucion": [W, H],
            "sha256": {"mp4": sha(mp4), "srt": sha(srt), "episodio_json": sha(self.ruta),
                       "audio": sha(self.audio) if self.audio else None,
                       "musica": sha(self.musica_usada) if getattr(self, "musica_usada", None) else None},
            "musica": self.s.get("musica"),
            "motor_commit": commit, "ffmpeg": ff, "look": self.look, "fuente": os.path.basename(FUENTE),
            "escenas": [{"inicio": e.ini, "fin": e.fin} for e in self.escenas],
        }
        with open(os.path.join(salida, self.nombre() + "_manifest.json"), "w", encoding="utf-8") as fh:
            json.dump(man, fh, ensure_ascii=False, indent=2)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("episodio")
    ap.add_argument("--salida", default=None)
    ap.add_argument("--hoja", action="store_true")
    ap.add_argument("--cada", type=float, default=2.0)
    ap.add_argument("--desde", type=float, default=0.0)
    ap.add_argument("--hasta", type=float, default=None)
    ap.add_argument("--procesos", type=int, default=None, help="procesos en paralelo (por defecto: núcleos, máx. 4)")
    ap.add_argument("--look", default=None, choices=sorted(look_mod.LOOKS), help="look de color (por defecto: el del episodio, o «oled»); «ninguno» para comparar")
    a = ap.parse_args(argv)
    if a.look:
        os.environ["MOTOR_LOOK"] = a.look
    ep = Episodio(a.episodio)
    salida = a.salida or os.path.join(ep.dir, "out")
    if a.hoja:
        print(ep.hoja(salida, a.cada))
    else:
        print(ep.render(salida, a.desde, a.hasta, a.procesos))
        print(ep.hoja(salida, a.cada))


if __name__ == "__main__":
    main()
