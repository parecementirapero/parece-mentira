"""Piezas comunes de los generadores del lote 2026-12-10-banco-q (copia de comun_1210a = comun_1209l con el flip corregido; estilo del vídeo largo)
y `refleja` y `hexagono` para el espejo de Uyuni y el panal de los círculos de hadas."""
import os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(AQUI, "..", "..", "..")))
from motor.denso import *  # noqa: E402,F401,F403

SVG_DIR = None
_DIM = {}
OSC = ["#141428", "#06060e"]
ESP = ["#02030a", "#0a1030"]
# suelo (y) de cada fondo vertical
SUELO = {"bg_ciudad": 1390, "bg_estadio_noche": 1395, "bg_oficina_gris": 1440, "bg_cielo_naranja": 1370, "bg_via_lactea": 1450,
         "bg_galeria": 1380, "bg_amanecer": 1360, "bg_ventana_invierno": 1480, "bg_tienda_noche": 1380, "bg_cerebro": 1300, "bg_dormitorio": 1560, "bg_estudio_1800": 1420, "bg_marte": 1050, "bg_marte_cima": 1120, "bg_cocina": 1480, "bg_granja": 1180, "bg_luna_superficie": 1150, "bg_luna_superficie_estrellas": 1150, "bg_lago_invierno": 640, "bg_santa_elena": 1000, "bg_calle_roma": 1380, "bg_calle_roma_tarde": 1380, "bg_taller_roma": 1400, "bg_paris": 1440, "bg_hd189": 1760,
         "bg_giza": 1380, "bg_nilo": 1540, "bg_mar_superficie": 880,
         "bg_fogon": 1420, "bg_laboratorio": 1400, "bg_sabana": 1400, "bg_cubierta": 1450, "bg_bodega": 1500, "bg_mar_abierto": 1010, "bg_camarote": 1450,
         "bg_polo_luna": 1250, "bg_luna_tierra": 1150, "bg_kelp": 1660, "bg_rocas_marea": 1420, "bg_machu": 1460, "bg_machu_tarde": 1460, "bg_andes_noche": 1450,
         "bg_namib": 1560, "bg_namib_noche": 1560, "bg_namib_ocaso": 1560, "bg_corte_namib": 720, "bg_uyuni": 1500, "bg_uyuni_espejo": 1500, "bg_uyuni_lago": 1500, "bg_corte_salar": 760}


def dim(n):
    if n not in _DIM:
        t = open(os.path.join(SVG_DIR, n + ".svg")).read(400)
        m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', t)
        _DIM[n] = (float(m.group(1)), float(m.group(2)))
    return _DIM[n]


def PZ(n, x, suelo, alto, z=0.5, keys=None, pie=25, **k):
    """Pieza posada en el suelo: `alto` = altura en pantalla del lienzo; los pies (h - pie) caen en `suelo`."""
    w, h = dim(n)
    ancho = alto * w / h
    y = suelo - alto / 2 + pie / h * alto
    return IMG(n, ancho=ancho, x=x, y=y, z=z, keys=keys or [], **k)


def OB(n, x, y, ancho, z=0.5, keys=None, **k):
    return IMG(n, ancho=ancho, x=x, y=y, z=z, keys=keys or [], **k)


def flota(d, amp=14, y=0, periodo=2.0):
    ks, t, s = [], 0.0, 1
    while t <= d + 0.01:
        ks.append({"t": round(t, 3), "y": y + s * amp, "ease": "suave"})
        t += periodo / 2
        s = -s
    return ks


def vibra(t0, t1, x, amp=9, paso=0.05):
    """Temblor horizontal rápido (vibración del teléfono) entre t0 y t1."""
    ks, t, s = [{"t": 0, "x": x}], t0, 1
    while t < t1:
        ks.append({"t": round(t, 3), "x": x + s * amp, "ease": "lineal"})
        t += paso
        s = -s
    ks.append({"t": round(t1 + 0.02, 3), "x": x})
    return ks


def tacha(x, y, t0, r=150, z=0.9):
    return [flecha([[x - r, y - r], [x + r, y + r]], t0, t0 + 0.15, "#ff3d3d", 22, punta=False, z=z),
            flecha([[x + r, y - r], [x - r, y + r]], t0 + 0.1, t0 + 0.25, "#ff3d3d", 22, punta=False, z=z)]


def cap(t0, t1, txt, color="#141414", fondo="#ffd23fe6", tam=100, y=560, x=540):
    return rotulo(t0, t1, txt, tam=tam, color=color, capsula=fondo, y=y, x=x)


def BANDA():
    """Franja oscura bajo el subtítulo en fondos claros (fija, sin sonido)."""
    return {**IMG("banda_sub", ancho=1080, x=540, y=330), "hud": True, "z": 0.5, "sin_pop": True,
            "keys": [{"t": 0, "op": 1}, {"t": 98, "op": 1}, {"t": 99, "op": 1}]}


def gente(n_tot, n_on, t0, y=1100, ancho=150, color="#2ff3ff", piezas=("voluntario_1", "voluntario_2", "voluntario_3", "voluntario_4", "voluntario_5", "voluntario_6")):
    """Personas en dos filas de cinco; las n_on primeras se encienden (halo) una tras otra desde t0."""
    els = []
    por_fila = (n_tot + 1) // 2
    for i in range(n_tot):
        fila, col = divmod(i, por_fila)
        x = 140 + col * (800 / (por_fila - 1))
        yy = y - 170 + fila * 330
        p = piezas[i % len(piezas)]
        alto = ancho * dim(p)[1] / dim(p)[0]
        on = i < n_on
        ti = t0 + i * 0.07
        els.append(IMG(p, ancho=ancho, x=x, y=yy, z=0.5 + fila * 0.01, keys=[{"t": 0, "op": 0.4}, {"t": ti, "op": 0.4}, {"t": ti + 0.1, "op": 1.0 if on else 0.3}]))
        if on:
            els.append(brillo(x, yy, alto * 0.5, color, 0.5, 0.45 + fila * 0.01, keys=[{"t": ti, "op": 0}, {"t": ti + 0.12, "op": 0.55}]))
    return els


def flip(nombres, d, fps=10.0, base=None):
    """Fotogramas que se alternan (martillo del despertador): lista de IMG con claves de opacidad."""
    out, paso = [], 1.0 / fps
    for i, nm in enumerate(nombres):
        e = base(nm)
        ks, t, j, prev = [{"t": 0, "op": 1.0 if i == 0 else 0.0}], paso, 1, 1.0 if i == 0 else 0.0
        while t < d + paso:   # cambio seco: se mantiene el valor anterior hasta t y salta en t + 0,001 (sin fundido)
            on = 1.0 if (j % len(nombres) == i) else 0.0
            ks += [{"t": round(t, 3), "op": prev, "ease": "lineal"}, {"t": round(t + 0.001, 3), "op": on, "ease": "lineal"}]
            prev = on
            t += paso
            j += 1
        e["keys"] = e.get("keys", []) + ks
        out.append(e)
    return out


def suena(x, y, ancho, d, t1=None, z=0.55, temblor=8):
    """Despertador sonando: martillo que alterna, temblor y ondas."""
    t1 = d if t1 is None else t1
    els = flip(["despertador_a", "despertador_b"], min(t1, d), 14, base=lambda n: OB(n, x, y, ancho, z=z, keys=vibra(0.0, t1, x, temblor, 0.04)))
    if t1 < d:   # se calla: queda el a
        els[1]["keys"].append({"t": round(t1 + 0.01, 3), "op": 0})
        els[0]["keys"].append({"t": round(t1 + 0.01, 3), "op": 1})
    els.append(OB("ondas_vibra", x, y - ancho * 0.25, ancho * 1.5, z=z + 0.05, keys=[{"t": 0, "op": 1}, {"t": t1, "op": 1}, {"t": t1 + 0.08, "op": 0}] + late(0.0, 3, 0.07, 0.25)))
    return els


MARCOS = {  # ventana del marco: (centro_x, centro_y, ancho_ventana) en px del lienzo y ancho del lienzo
    "marco_oval": (380, 470, 560, 760), "marco_cuadro": (400, 500, 640, 800), "marco_foto": (350, 350, 640, 700)}


def retrato(persona, x, y, ancho, marco="marco_oval", fondo="fondo_sepia", z=0.5, keys=None, persona2=None, t2=None, dy=0.0):
    """Retrato enmarcado: fondo + busto dentro de la ventana + marco encima. Todo se mueve con las mismas `keys`.
    `persona2` sustituye a `persona` en el instante `t2` (la sonrisa que se apaga, etc.)."""
    cx, cy, vw, mw = MARCOS[marco]
    s = ancho / mw
    wx, wy = x + (cx - mw / 2) * s, y + (cy - dim(marco)[1] / 2) * s
    k = keys or []
    els = [OB(fondo, wx, wy, vw * 1.02 * s, z=z, keys=list(k)),
           OB(persona, wx, wy + (110 + dy) * s, vw * 1.15 * s, z=z + 0.01, keys=list(k) + ([{"t": 0, "op": 1}, {"t": t2, "op": 1}, {"t": t2 + 0.25, "op": 0}] if persona2 else [])),
           OB(marco, x, y, ancho, z=z + 0.03, keys=list(k))]
    if persona2:
        els.append(OB(persona2, wx, wy + (110 + dy) * s, vw * 1.15 * s, z=z + 0.02, keys=list(k) + [{"t": 0, "op": 0}, {"t": t2, "op": 0}, {"t": t2 + 0.25, "op": 1}]))
    return els


def onda(x, y, t0, r1=420, color="#2ff3ff", dur=0.9, z=0.7, grosor=8, ey=1.0):
    """Anillo que se expande y se apaga (onda sísmica, sonido de campana)."""
    return {"tipo": "forma", "forma": "elipse", "ancho": r1 * 2, "alto": r1 * 2 * ey, "relleno": "#ffffff", "op_relleno": 0, "grosor": grosor,
            "borde": color, "x": x, "y": y, "z": z,
            "keys": [{"t": 0, "escala": 0.05, "op": 0}, {"t": t0, "escala": 0.05, "op": 0}, {"t": t0 + 0.05, "op": 1},
                     {"t": t0 + dur, "escala": 1.0, "op": 0, "ease": "salida"}]}


def ondas(x, y, t0, d, cada=0.45, **k):
    """Ondas repetidas mientras dura el plano."""
    out, t = [], t0
    while t < d - 0.2:
        out.append(onda(x, y, t, **k))
        t += cada
    return out


def tiembla(x, y, t0, t1, amp=10, paso=0.05):
    """Temblor en x e y (la Luna vibra)."""
    ks, t, s = [{"t": 0, "x": x, "y": y}], t0, 1
    while t < t1:
        ks.append({"t": round(t, 3), "x": x + s * amp, "y": y - s * amp * 0.5, "ease": "lineal"})
        t += paso
        s = -s
    ks.append({"t": round(t1 + 0.02, 3), "x": x, "y": y})
    return ks


def golpes(v, n=7, minimo=0.32, maximo=0.66, deja=1.25, zoom=(1.45, 1.6)):
    """Micro planos de 0,3–0,7 s (ritmo, GUIA_CALIDAD): justo antes de un corte, un golpe de detalle que reencuadra el plano
    anterior más cerca (mismos elementos, sin rótulos). Solo donde el plano anterior conserva al menos `deja` s, para no
    recortar el tiempo de lectura de sus rótulos. Elige los `n` huecos más largos."""
    pl = sorted(v.PLANOS, key=lambda p: p[0])
    cand = []
    for k in range(len(pl) - 1):
        ini, nom, fn = pl[k]
        sig = pl[k + 1][0]
        if nom.startswith("micro") or k == 0:
            continue
        for i, p in enumerate(v.PAL):
            t = v.w(i)
            if minimo <= sig - t <= maximo and t - ini >= deja:
                cand.append((t - ini, t, nom, fn, sig))
                break
    cand.sort(key=lambda c: -c[0])
    for _, t, nom, fn, sig in cand[:n]:
        def g(d, fn=fn, t=t, ini=None):
            p = fn(max(d, 0.5))
            f = p["cam"]["foco"][1]
            p["cam"] = cam(zoom[0], zoom[1], tuple(f))
            p["hud"] = []
            p["sfx"] = [(0.01, "tic", -20)]
            return p
        v.PLANOS.append((t, "micro golpe: " + nom[:40], g))


def _desplaza(p, off):
    """Mismo plano visto `off` s más tarde: claves de los elementos corridas (la animación sigue donde iba)."""
    for e in p["els"]:
        if isinstance(e, dict) and e.get("keys"):
            e["keys"] = [{**k, "t": round(k["t"] - off, 3)} for k in e["keys"]]
    p["sfx"] = []
    return p


def partir(v, n=4, largo=2.2, golpe=0.45, zoom=(1.5, 1.62)):
    """En los `n` planos más largos (≥ `largo` s), a mitad: un golpe de detalle de `golpe` s (el mismo plano más cerca)
    y vuelta al plano, que sigue donde iba. Los rótulos se quedan en el tramo inicial (ya leídos)."""
    pl = sorted(v.PLANOS, key=lambda p: p[0])
    fin = [pl[k + 1][0] if k + 1 < len(pl) else v.FIN for k in range(len(pl))]
    largos = sorted([(fin[k] - pl[k][0], k) for k in range(len(pl)) if fin[k] - pl[k][0] >= largo and k > 0], reverse=True)[:n]
    for dur, k in largos:
        ini, nom, fn = pl[k]
        t = ini + max(1.2, dur * 0.55)
        for h in fn(dur).get("hud", []):   # que los rótulos se lean enteros antes del golpe
            txt = h.get("texto") or ""
            if h.get("contar"):
                txt = "0000000000"
            if h.get("keys"):
                t = max(t, ini + h["keys"][0]["t"] + 0.35 + len(txt) / 17 + 0.1)
        if fin[k] - t < golpe + 0.5:
            continue

        def g(d, fn=fn, off=t - ini, dur=dur):
            p = _desplaza(fn(dur), off)
            p["cam"] = cam(zoom[0], zoom[1], tuple(p["cam"]["foco"][1]))
            p["hud"] = []
            p["sfx"] = [(0.01, "tic", -20)]
            return p

        def c(d, fn=fn, off=t - ini + golpe, dur=dur):
            p = _desplaza(fn(dur), off)
            p["hud"] = []
            return p
        v.PLANOS.append((t, "golpe: " + nom[:40], g))
        v.PLANOS.append((t + golpe, "sigue: " + nom[:40], c))


def refleja(n, x, suelo, alto, z=0.5, keys=None, op=0.5, pie=25):
    """Pieza posada en el suelo de un espejo de agua + su reflejo boca abajo (mismas claves de x; el reflejo, más tenue)."""
    a = PZ(n, x, suelo, alto, z=z, keys=list(keys or []), pie=pie)
    b = PZ(n, x, suelo, alto, z=z - 0.01, keys=[], pie=pie)
    b["y"] = 2 * suelo - a["y"]
    kb = [{"t": 0, "ey": -1, "op": op}]
    for k in (keys or []):
        k2 = {kk: vv for kk, vv in k.items() if kk in ("t", "x", "ease", "escala")}
        if "y" in k:
            k2["y"] = 2 * suelo - k["y"]
        if "op" in k:
            k2["op"] = k["op"] * op
        k2["ey"] = -1
        kb.append(k2)
    b["keys"] = kb
    return [b, a]


def hexagono(cx, cy, r, t0, t1, color="#ffd23f", g=6, z=0.6):
    """Contorno de un hexágono (vértices arriba y abajo) que se dibuja entre t0 y t1."""
    import math
    pts = [[cx + r * math.cos(math.radians(90 + 60 * k)), cy + r * math.sin(math.radians(90 + 60 * k))] for k in range(7)]
    return flecha(pts, t0, t1, color, g, punta=False, z=z)


def aro(cx, cy, rx, ry, t0, t1, color="#2ff3ff", g=8, z=0.6, n=40):
    """Elipse que se dibuja (como si alguien la trazara) entre t0 y t1."""
    import math
    pts = [[cx + rx * math.cos(-math.pi / 2 + 2 * math.pi * k / n), cy + ry * math.sin(-math.pi / 2 + 2 * math.pi * k / n)] for k in range(n + 1)]
    return flecha(pts, t0, t1, color, g, punta=False, z=z)
