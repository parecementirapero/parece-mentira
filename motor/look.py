"""Look de color del canal: negros profundos, color vivo y brillo en lo luminoso («OLED»). DECISIONS 2026-12-10.

Se aplica a cada fotograma ya compuesto, **antes** de los subtítulos (el texto que se lee no cambia). Tres pasos:

1. **Curva y color** (una tabla 3D de 33³ calculada una vez): baja los tonos oscuros hacia el negro sin tocar medios
   ni luces, y sube la saturación más en los colores apagados que en los que ya son vivos (los blancos, grises y la
   piel casi no se mueven). Nunca recorta: si un color se sale, se le quita saturación hasta que cabe.
2. **Brillo**: lo muy luminoso deja un halo suave de su propio color. Solo en planos oscuros (en un plano claro no
   se nota y lo lavaría).
3. **Tramado**: ±1 nivel de ruido fijo, para que los halos y degradados oscuros no hagan bandas al comprimir.

No es grano, ni papel, ni un LUT que apague la imagen (eso se probó y se descartó el 2026-11-16).

Elegir look: clave `"look"` del episodio (`"oled"` por defecto, `"ninguno"` para dejarlo como sale el dibujo) o la
variable de entorno `MOTOR_LOOK`, que manda sobre el episodio (sirve para comparar sin tocar el JSON).

    python3 -m motor.look entrada.png salida.png [look]     # probar sobre una imagen suelta
"""
import os
import sys

import numpy as np
from PIL import Image, ImageChops, ImageFilter, ImageStat

LOOKS = {
    "ninguno": None,
    "oled": {
        "pie": 0.72,          # cuánto se hunden los oscuros (0 = nada)
        "pie_ancho": 0.13,    # hasta qué luminosidad llega el efecto (≈ 3 veces este valor)
        "contraste": 0.06,    # curva en S muy suave en los medios
        "viveza": 0.38,       # saturación extra para colores apagados
        "viveza_min": 0.06,   # saturación extra para los que ya son vivos
        "piel": 0.45,         # parte de la viveza que se aplica a los tonos de piel
        "brillo": 0.85,       # fuerza del halo
        "brillo_umbral": 178, # a partir de qué nivel (0–255, por canal) algo «da luz»
        "brillo_radio": 0.020,  # radio del halo, en fracción del lado largo
        "brillo_oscuro": (0.20, 0.42),  # luminosidad media del plano: halo entero por debajo, nada por encima
        "tramado": 1,
    },
}
POR_DEFECTO = "oled"
N = 33
_cache = {}


def nombre(spec=None):
    """Look que toca: MOTOR_LOOK del entorno > clave "look" del episodio > por defecto."""
    n = os.environ.get("MOTOR_LOOK") or (spec or {}).get("look") or POR_DEFECTO
    if n not in LOOKS:
        raise SystemExit(f"look desconocido: {n!r} (hay: {', '.join(LOOKS)})")
    return n


def _luma(c):
    return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]


def _tabla(p):
    """Tabla 3D (r es el índice que cambia más deprisa, como pide Pillow)."""
    e = np.linspace(0, 1, N, dtype=np.float64)
    b, g, r = np.meshgrid(e, e, e, indexing="ij")
    c = np.stack([r, g, b], -1)
    y = _luma(c)
    # 1a. pie de la curva: hunde los oscuros; por encima de ~3·ancho ya no hace nada
    y2 = y * (1 - p["pie"] * np.exp(-y / p["pie_ancho"]))
    # 1b. S suave centrada en el gris medio (no mueve ni el negro ni el blanco)
    y2 = y2 - p["contraste"] * np.sin(2 * np.pi * y2) / (2 * np.pi)
    c2 = c * (y2 / np.maximum(y, 1e-6))[..., None]
    # 2. viveza: más para lo apagado, menos para lo ya saturado y para la piel
    mx, mn = c.max(-1), c.min(-1)
    sat = (mx - mn) / np.maximum(mx, 1e-6)
    k = p["viveza_min"] + (p["viveza"] - p["viveza_min"]) * (1 - sat) ** 1.5
    ang = np.degrees(np.arctan2(np.sqrt(3) * (g - b), 2 * r - g - b)) % 360   # tono, 0° = rojo
    d = np.abs((ang - 25 + 180) % 360 - 180)                                   # distancia al naranja de la piel
    piel = np.clip(1 - d / 22, 0, 1) * np.clip((sat - 0.12) / 0.15, 0, 1) * np.clip(1 - (sat - 0.55) / 0.2, 0, 1)
    k = k * (1 - (1 - p["piel"]) * piel)
    k = k * np.clip(y2 / 0.06, 0.35, 1)          # en lo casi negro, menos (no inventar color en el ruido)
    yy = _luma(c2)[..., None]
    c3 = yy + (c2 - yy) * (1 + k)[..., None]
    # 3. si se sale de 0–1, se le quita saturación hasta que cabe (no se recorta: el tono no cambia)
    cr = c3 - yy
    arriba = np.where(cr > 1e-9, (1 - yy) / np.maximum(cr, 1e-9), np.inf).min(-1)
    abajo = np.where(cr < -1e-9, (0 - yy) / np.minimum(cr, -1e-9), np.inf).min(-1)
    s = np.clip(np.minimum(arriba, abajo), 0, 1)[..., None]
    return np.clip(yy + cr * s, 0, 1).astype(np.float32)


def _prep(n, tam):
    clave = (n, tam)
    if clave not in _cache:
        p = LOOKS[n]
        w, h = tam
        lut = ImageFilter.Color3DLUT(N, _tabla(p).reshape(-1).tolist())
        u = p["brillo_umbral"]
        # umbral con rodilla suave: por debajo no aporta, por encima crece hasta 255
        rodilla = [int(round(255 * max(0.0, (v - u) / (255 - u)) ** 1.6 * p["brillo"])) for v in range(256)] * 3
        rng = np.random.default_rng(11)
        a = p["tramado"]
        tr = None
        if a:
            ru = rng.integers(0, a + 1, (h, w, 3)) + rng.integers(0, a + 1, (h, w, 3))   # triangular, 0..2a
            tr = Image.fromarray(ru.astype(np.uint8), "RGB")
        # el halo solo sale hacia lo oscuro: dentro de una zona clara (un rótulo de color con su texto negro) se apaga
        fuera = [int(round(255 * (1 - min(1.0, v / 85)) ** 2)) for v in range(256)]
        _cache[clave] = (lut, rodilla, tr, max(2.0, p["brillo_radio"] * max(w, h) / 4), fuera)
    return _cache[clave]


def aplicar(img, n=POR_DEFECTO):
    """Devuelve la imagen (RGB o RGBA opaca) con el look `n`. Con "ninguno", la misma imagen."""
    p = LOOKS[n]
    if p is None:
        return img
    modo = img.mode
    rgb = img.convert("RGB") if modo != "RGB" else img
    lut, rodilla, tr, radio, fuera = _prep(n, rgb.size)
    out = rgb.filter(lut)
    if p["brillo"] > 0:
        peq = out.reduce(4)
        media = ImageStat.Stat(peq.convert("L").reduce(4)).mean[0] / 255
        lo, hi = p["brillo_oscuro"]
        f = min(1.0, max(0.0, (hi - media) / (hi - lo)))
        if f > 0.02:
            halo = peq.point(rodilla)
            # dos radios: núcleo prieto + halo ancho, como una lente
            h1 = halo.filter(ImageFilter.GaussianBlur(radio * 0.45))
            h2 = halo.filter(ImageFilter.GaussianBlur(radio * 1.6))
            halo = ImageChops.add(h1, h2, 2.0 / f)
            masc = peq.convert("L").filter(ImageFilter.GaussianBlur(radio * 0.9)).point(fuera)
            halo = ImageChops.multiply(halo, Image.merge("RGB", (masc, masc, masc)))
            out = ImageChops.screen(out, halo.resize(out.size, Image.BILINEAR))
    if tr is not None:
        out = ImageChops.add(out, tr, 1, -p["tramado"])
    return out.convert(modo) if modo != "RGB" else out


def prueba():
    """Comprobaciones rápidas (las llama `motor.prueba`): devuelve la lista de fallos."""
    fallos = []
    def px(c):
        return aplicar(Image.new("RGB", (64, 64), c), POR_DEFECTO).resize((1, 1), Image.BOX).getpixel((0, 0))
    b = px((255, 255, 255))
    if min(b) < 252: fallos.append(f"el blanco se oscurece: {b}")
    n = px((0, 0, 0))
    if max(n) > 2: fallos.append(f"el negro se levanta: {n}")
    for v in (40, 128, 200):
        g = px((v, v, v))
        if max(g) - min(g) > 2: fallos.append(f"un gris {v} coge color: {g}")
    o = px((24, 28, 52))
    if sum(o) >= 24 + 28 + 52: fallos.append(f"un fondo oscuro no baja: {o}")
    r = px((230, 40, 40))
    if not (r[0] > 200 and r[0] > 3 * max(r[1], r[2])): fallos.append(f"el rojo cambia de tono: {r}")
    m = Image.new("RGBA", (64, 64), (10, 20, 30, 255))
    if aplicar(m, POR_DEFECTO).mode != "RGBA" or aplicar(m, "ninguno") is not m: fallos.append("modo o look «ninguno»")
    return fallos


if __name__ == "__main__":
    if sys.argv[1:] == ["--prueba"]:
        f = prueba()
        print("\n".join(f) or "look: bien")
        sys.exit(1 if f else 0)
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    aplicar(Image.open(sys.argv[1]).convert("RGB"), sys.argv[3] if len(sys.argv) > 3 else POR_DEFECTO).save(sys.argv[2])
