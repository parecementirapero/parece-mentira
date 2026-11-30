"""Estilo «mono» de «El que copiaba» (v3, 2026-11-30, Jorge: «mucho más simple con tonos negros y monigotes»; referencia:
vídeo de fondo negro con figuras blancas tipo peón, líneas blancas finas, focos y contadores).

No cambia ningún plano: transforma lo ya construido.
  1) `monocromar_svg(dir)`: reescribe las piezas de la carpeta svg/ de un episodio construido:
     - personas → monigote blanco tipo peón (cabeza redonda + cuerpo de campana), mismo lienzo y misma línea de pies;
     - fondos → negro con rejilla de puntos, línea de suelo discontinua y, según el sitio, el contorno de lo esencial;
     - objetos → gris oscuro con contorno blanco y halo (filtro SVG: el dibujo original se apaga y se perfila).
  2) `monocromar_episodio(json)`: fondos de plano a negro y todos los colores (brillos, flechas, rótulos, formas) a gris.
Uso: python3 mono.py DIR_EPISODIO   (después: python3 -m motor.render DIR/episodio.json …)"""
import json, math, os, re, sys

AQUI_M = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- qué es cada pieza
PERSONA = re.compile(r"^(marta|lucas|profesora|cliente|cola_|voluntario|nino_|guitarrista|cocinero|bebe|padres|adulto|cara_|"
                     r"p\d_(marta|lucas|nino|cliente|gente|persona)|siffre|bea_|medic|enfermer|chica|chico|mira_arriba|dormilon|compradora|policia)")
FONDO = re.compile(r"^bg_")
# suelo (fracción del alto) de los fondos: vertical, horizontal (de comun_cp.ANCLA: 1420/1920 ≈ 0.74; 870/1080 ≈ 0.805)
SUELO_V, SUELO_H = 0.742, 0.808
SUELO_ESP = {"bg_estudio_oscuro": (1400 / 1920, 860 / 1080), "bg_ciudad": (1390 / 1920, 0.80)}

BLANCO = "#f4f4f2"
GRIS = "#9a9a9a"


def _cab(txt):
    m = re.search(r"<svg\b[^>]*>", txt)
    vb = re.search(r'viewBox="\s*([-\d.]+)[ ,]+([-\d.]+)[ ,]+([\d.]+)[ ,]+([\d.]+)"', m.group(0))
    return m, [float(g) for g in vb.groups()]


def _f(x):
    return f"{x:.1f}"


# ---------------------------------------------------------------- monigote
def _apoyo(nombre):
    try:
        sys.path.insert(0, AQUI_M)
        import comun_cp  # noqa
        return comun_cp.comun.APOYO.get(nombre)
    except Exception:
        return None


def monigote(nombre, vx, vy, W, H, apoyo=None):
    """Stickman blanco (v3b, 2026-11-30, Jorge: «que los monigotes sean como stickmans»): cabeza rellena, cuerpo y
    extremidades de línea gruesa con puntas redondas, halo suave. Mismo lienzo y misma línea de pies que la pieza original.
    Poses por nombre: de pie, camina a/b (piernas y brazos alternos), sentado (escribe a/b), señala/explica/entrega/idea,
    triste (cabeza baja), cara_* (primer plano), niño (cabeza más grande). Marta con coleta, la profesora con moño."""
    n = nombre
    ap = apoyo or 0.96
    pies = vy + H * ap
    arriba = vy + H * 0.03
    alto = pies - arriba
    cx = vx + W / 2
    sentado = bool(re.search(r"(nina|nino)_(escribe|orgullosa|mano)|nino_reojo|nino_pillado|nino_triste", n))
    cara = n.startswith("cara_")
    nino = "nina" in n or "nino" in n or "bebe" in n
    triste = "triste" in n or "se_va" in n or "confuso" in n
    C = BLANCO
    glow = max(W, H) * 0.006
    L = []

    def linea(pts, g):
        d = "M" + " L".join(f"{_f(x)} {_f(y)}" for x, y in pts)
        L.append(f'<path d="{d}" fill="none" stroke="{C}" stroke-width="{_f(g)}" stroke-linecap="round" stroke-linejoin="round"/>')

    def bola(x, y, r):
        L.append(f'<circle cx="{_f(x)}" cy="{_f(y)}" r="{_f(r)}" fill="{C}"/>')

    if cara:
        r = min(W, H) * 0.26
        hy = vy + H * 0.40
        g = r * 0.22
        bola(cx, hy, r)
        cuello = hy + r
        linea([(cx, cuello), (cx, vy + H)], g)
        linea([(cx - r * 1.5, vy + H), (cx - r * 0.9, cuello + r * 0.55), (cx + r * 0.9, cuello + r * 0.55), (cx + r * 1.5, vy + H)], g)
        if "marta" in n:
            linea([(cx + r * 0.7, hy - r * 0.7), (cx + r * 1.25, hy - r * 0.3)], g * 1.3)
        if "sorpresa" in n:
            linea([(cx, hy - r * 2.3), (cx, hy - r * 1.7)], g * 0.8); bola(cx, hy - r * 1.45, g * 0.5)
    else:
        # proporciones del vídeo de referencia (v4b, Jorge: «no con las piernas tan largas»): cabeza grande,
        # tronco y piernas cortos
        if sentado:
            r = alto * 0.17
        elif nino:
            r = alto * 0.17
        else:
            r = alto * 0.15
        g = max(alto * 0.035, r * 0.36)
        hy = arriba + r
        cuello = hy + r * 1.05
        if triste:
            hy += r * 0.35
        if sentado:   # tronco y brazos sobre la mesa; las piernas, dobladas detrás de la mesa
            cadera = arriba + alto * 0.68
            hombro = cuello + r * 0.4
            linea([(cx, cuello), (cx, cadera)], g)
            fase = 1 if n.endswith("_b") else 0
            if "mano" in n:
                linea([(cx, hombro), (cx + r * 0.9, hombro - r * 1.6), (cx + r * 1.0, hombro - r * 2.6)], g)
                linea([(cx, hombro), (cx - r * 1.2, hombro + r * 1.6)], g)
            else:
                mx = cx + r * (1.6 + 0.25 * fase)
                linea([(cx, hombro), (cx + r * 1.0, hombro + r * 1.2), (mx, hombro + r * 1.9)], g)
                linea([(cx, hombro), (cx - r * 0.6, hombro + r * 1.3), (cx + r * 0.2, hombro + r * 2.0)], g)
            linea([(cx, cadera), (cx + r * 1.6, cadera), (cx + r * 1.6, pies)], g)
            linea([(cx, cadera), (cx + r * 1.2, cadera + r * 0.2), (cx + r * 1.1, pies)], g)
        else:
            cadera = arriba + alto * (0.70 if not nino else 0.72)
            hombro = cuello + r * 0.25
            pierna = pies - cadera
            brazo = alto * 0.25
            paso = 0
            if re.search(r"camina_a|se_va_a|regate_a", n):
                paso = 1
            elif re.search(r"camina_b|se_va_b|regate_b", n):
                paso = -1
            ab = 0.22 if paso == 0 else 0.42
            # piernas
            linea([(cx, cadera), (cx - pierna * ab * (1 if paso >= 0 else 0.4) + pierna * 0.05 * paso, cadera + pierna * 0.5),
                   (cx - pierna * ab * (1 if paso >= 0 else 0.3), pies)], g)
            linea([(cx, cadera), (cx + pierna * ab * (1 if paso <= 0 else 0.4), cadera + pierna * 0.5),
                   (cx + pierna * ab * (1 if paso <= 0 else 0.3), pies)], g)
            # tronco
            tilt = r * (0.25 if triste else 0)
            linea([(cx, cuello), (cx + tilt * 0.3, cadera)], g)
            # brazos
            caido = 0.95 if triste else 0.85
            sx = 0.28 + 0.12 * paso
            linea([(cx, hombro), (cx - brazo * sx * 0.6, hombro + brazo * 0.5), (cx - brazo * sx, hombro + brazo * caido)], g)
            if re.search(r"senala|explica|entrega|pide", n):
                ang = 5 if "entrega" not in n else 20
                if n.endswith("_b"):
                    ang -= 20
                ex = cx + brazo * 1.05 * math.cos(math.radians(ang)); ey = hombro + brazo * 1.05 * math.sin(math.radians(ang))
                linea([(cx, hombro), ((cx + ex) / 2, (hombro + ey) / 2 + r * 0.15), (ex, ey)], g)
            elif re.search(r"idea|saluda|aplaude", n):
                b = -1 if n.endswith("_b") else 1
                linea([(cx, hombro), (cx + brazo * 0.45, hombro - brazo * 0.35 * b), (cx + brazo * 0.55, hombro - brazo * 0.85 * b)], g)
            else:
                linea([(cx, hombro), (cx + brazo * sx * 0.6, hombro + brazo * 0.5), (cx + brazo * sx, hombro + brazo * caido)], g)
            L.insert(0, f'<ellipse cx="{_f(cx)}" cy="{_f(pies)}" rx="{_f(pierna * 0.45)}" ry="{_f(pierna * 0.05)}" fill="#ffffff" opacity="0.10"/>')
        bola(cx + (r * 0.15 if triste else 0), hy, r)
        if "marta" in n:
            linea([(cx + r * 0.75, hy - r * 0.6), (cx + r * 1.35, hy - r * 0.05)], g * 1.25)
        if "profesora" in n:
            bola(cx, hy - r * 1.1, r * 0.38)
    # que nada se salga del lienzo: escalar en horizontal si hace falta
    cuerpo = "".join(L)
    xs = [float(x) for x in re.findall(r'(?:M|L| )(-?[\d.]+) -?[\d.]+', cuerpo)]
    trans = ""
    if xs:
        ext = max(abs(max(xs) - cx), abs(cx - min(xs))) + glow * 3
        lim = W * 0.48
        if ext > lim:
            k = lim / ext
            fy = pies if not cara else vy + H   # se encoge entero, con los pies (o el borde de abajo) en su sitio
            trans = f' transform="translate({_f(cx)} {_f(fy)}) scale({k:.3f}) translate({_f(-cx)} {_f(-fy)})"'
    fid = "mg" + re.sub(r"\W", "", nombre)
    defs = (f'<defs><filter id="{fid}" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur in="SourceAlpha" stdDeviation="{_f(glow)}" result="b"/>'
            f'<feFlood flood-color="#ffffff" flood-opacity="0.45"/><feComposite in2="b" operator="in" result="h"/>'
            f'<feMerge><feMergeNode in="h"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>')
    return defs + f'<g filter="url(#{fid})"{trans}>' + cuerpo + "</g>"


# ---------------------------------------------------------------- fondos
def fondo(nombre, vx, vy, W, H):
    base = nombre[:-2] if nombre.endswith("_h") else nombre
    horiz = nombre.endswith("_h") or W > H
    base = re.sub(r"_b$", "", base)
    fv, fh = SUELO_ESP.get(base, (SUELO_V, SUELO_H))
    ys = vy + H * (fh if horiz else fv)
    out = [f'<rect x="{_f(vx)}" y="{_f(vy)}" width="{_f(W)}" height="{_f(H)}" fill="#050505"/>',
           f'<defs><radialGradient id="rg{base}" cx="0.5" cy="0.45" r="0.7"><stop offset="0" stop-color="#1b1b1b"/>'
           f'<stop offset="1" stop-color="#030303"/></radialGradient></defs>',
           f'<rect x="{_f(vx)}" y="{_f(vy)}" width="{_f(W)}" height="{_f(H)}" fill="url(#rg{base})"/>']
    paso = max(W, H) / 38
    pts = []
    y = vy + paso / 2
    while y < vy + H:
        x = vx + paso / 2
        while x < vx + W:
            pts.append(f"M{_f(x)} {_f(y)}h0.1")
            x += paso
        y += paso
    out.append(f'<path d="{" ".join(pts)}" stroke="#ffffff" stroke-opacity="0.07" stroke-width="{_f(paso * 0.09)}" stroke-linecap="round"/>')
    lw = max(W, H) * 0.0018
    linea = (f'<path d="M{_f(vx)} {_f(ys)} L{_f(vx + W)} {_f(ys)}" stroke="#ffffff" stroke-opacity="0.75" stroke-width="{_f(lw * 1.6)}" '
             f'stroke-dasharray="{_f(lw * 6)} {_f(lw * 6)}"/>')
    st = f'fill="none" stroke="#ffffff" stroke-width="{_f(lw * 2.2)}" stroke-linejoin="round"'
    U = min(W, H)
    props = []
    if "aula" in base:   # pizarra
        px, py = vx + W * (0.08 if horiz else 0.1), vy + H * (0.18 if horiz else 0.3)
        pw, ph = U * 0.42, U * 0.24
        props.append(f'<rect x="{_f(px)}" y="{_f(py)}" width="{_f(pw)}" height="{_f(ph)}" rx="{_f(U * 0.012)}" {st} stroke-opacity="0.8"/>'
                     f'<path d="M{_f(px + pw * 0.08)} {_f(py + ph * 0.3)} h{_f(pw * 0.45)} M{_f(px + pw * 0.08)} {_f(py + ph * 0.5)} h{_f(pw * 0.35)} '
                     f'M{_f(px + pw * 0.08)} {_f(py + ph * 0.7)} h{_f(pw * 0.4)}" {st} stroke-opacity="0.8"/>')
    elif "colegio" in base:   # casa-colegio con tejado
        cx2 = vx + W / 2
        bw, bh = U * 0.8, U * 0.42
        props.append(f'<path d="M{_f(cx2 - bw / 2)} {_f(ys)} V{_f(ys - bh)} L{_f(cx2)} {_f(ys - bh - U * 0.2)} L{_f(cx2 + bw / 2)} {_f(ys - bh)} V{_f(ys)}" {st} stroke-opacity="0.8"/>'
                     f'<circle cx="{_f(cx2)}" cy="{_f(ys - bh - U * 0.07)}" r="{_f(U * 0.035)}" {st} stroke-opacity="0.8"/>')
    elif any(k in base for k in ("calle", "campo", "ciudad")):   # edificios en contorno
        x = vx + W * 0.02
        i = 0
        while x < vx + W * 0.98:
            bw = U * (0.12 + 0.05 * (i % 3))
            bh = U * (0.25 + 0.12 * ((i * 7) % 4))
            props.append(f'<rect x="{_f(x)}" y="{_f(ys - bh)}" width="{_f(bw)}" height="{_f(bh)}" {st} stroke-opacity="0.35"/>')
            for k in range(int(bh / (U * 0.07))):
                if (i + k) % 3 == 0:
                    props.append(f'<rect x="{_f(x + bw * 0.3)}" y="{_f(ys - bh + U * 0.04 + k * U * 0.07)}" width="{_f(bw * 0.15)}" '
                                 f'height="{_f(U * 0.025)}" fill="#ffffff" opacity="0.25"/>')
            x += bw + U * 0.05
            i += 1
    elif "cafe" in base or "cocina" in base:   # mostrador y estantes
        props.append(f'<rect x="{_f(vx + W * 0.06)}" y="{_f(ys - U * 0.2)}" width="{_f(W * 0.88)}" height="{_f(U * 0.2)}" {st} stroke-opacity="0.45"/>'
                     f'<path d="M{_f(vx + W * 0.1)} {_f(vy + H * 0.3)} h{_f(W * 0.3)} M{_f(vx + W * 0.6)} {_f(vy + H * 0.3)} h{_f(W * 0.3)}" {st} stroke-opacity="0.35"/>')
        if "triste" in base:
            props.append(f'<rect x="{_f(vx)}" y="{_f(vy)}" width="{_f(W)}" height="{_f(H)}" fill="#000" opacity="0.35"/>')
    elif "habitacion" in base:   # ventana
        props.append(f'<rect x="{_f(vx + W * 0.62)}" y="{_f(vy + H * 0.2)}" width="{_f(U * 0.25)}" height="{_f(U * 0.3)}" {st} stroke-opacity="0.5"/>')
    return "".join(out) + "".join(props) + linea


# ---------------------------------------------------------------- objetos: apagar y perfilar
def filtro_objeto(W, H, fid):
    R = max(1.5, max(W, H) * 0.006)
    return (f'<filter id="{fid}" x="-15%" y="-15%" width="130%" height="130%" color-interpolation-filters="sRGB">'
            f'<feColorMatrix in="SourceGraphic" type="saturate" values="0" result="g"/>'
            f'<feComponentTransfer in="g" result="d"><feFuncR type="linear" slope="0.5" intercept="0.02"/>'
            f'<feFuncG type="linear" slope="0.5" intercept="0.02"/><feFuncB type="linear" slope="0.5" intercept="0.02"/></feComponentTransfer>'
            f'<feMorphology in="SourceAlpha" operator="dilate" radius="{R:.1f}" result="dil"/>'
            f'<feComposite in="dil" in2="SourceAlpha" operator="out" result="ring"/>'
            f'<feFlood flood-color="#ffffff"/><feComposite in2="ring" operator="in" result="line"/>'
            f'<feGaussianBlur in="line" stdDeviation="{R * 2.2:.1f}" result="glow"/>'
            f'<feMerge><feMergeNode in="glow"/><feMergeNode in="d"/><feMergeNode in="line"/></feMerge></filter>')


def monocromar_svg(dirsvg):
    n = {"persona": 0, "fondo": 0, "objeto": 0}
    for f in sorted(os.listdir(dirsvg)):
        if not f.endswith(".svg"):
            continue
        nombre = f[:-4]
        p = os.path.join(dirsvg, f)
        txt = open(p, encoding="utf-8").read()
        if "data-mono" in txt[:400]:
            continue
        m, (vx, vy, W, H) = _cab(txt)
        cab = m.group(0).replace("<svg", '<svg data-mono="1"', 1)
        if FONDO.match(nombre):
            cuerpo = fondo(nombre, vx, vy, W, H); n["fondo"] += 1
        elif PERSONA.match(nombre):
            cuerpo = monigote(nombre, vx, vy, W, H, _apoyo(nombre)); n["persona"] += 1
        else:
            fid = "mo" + re.sub(r"\W", "", nombre)
            interior = txt[m.end():txt.rfind("</svg>")]
            cuerpo = f'<defs>{filtro_objeto(W, H, fid)}</defs><g filter="url(#{fid})">{interior}</g>'; n["objeto"] += 1
        open(p, "w", encoding="utf-8").write(cab + cuerpo + "</svg>")
    return n


# ---------------------------------------------------------------- episodio
HEX = re.compile(r"^#([0-9a-fA-F]{6})([0-9a-fA-F]{2})?$")


def _gris(c, aclara=0.0):
    m = HEX.match(c)
    if not m:
        return c
    h = m.group(1)
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    y = 0.299 * r + 0.587 * g + 0.114 * b
    y = min(255, y + (255 - y) * aclara)
    v = f"{int(y):02x}"
    return "#" + v * 3 + (m.group(2) or "")


def _recorre(o, clave=None):
    if isinstance(o, dict):
        for k, v in list(o.items()):
            if k == "fondo" and isinstance(v, dict) and "colores" in v:
                v["colores"] = ["#0c0c0c", "#020202"]
            elif k in ("intensidad",) and isinstance(v, (int, float)) and o.get("tipo") == "brillo":
                o[k] = round(v * 0.6, 3)
            else:
                o[k] = _recorre(v, k)
        return o
    if isinstance(o, list):
        return [_recorre(x, clave) for x in o]
    if isinstance(o, str):
        # rótulos y brillos: más claros para que destaquen sobre negro
        return _gris(o, 0.35 if clave in ("color", "borde") else 0.0)
    return o


def calmar(el):
    """Personas: nada de transparencias (parecían fantasmas) ni de latidos o bamboleos fuertes.
    - opacidad fija < 1 → 1; claves de opacidad intermedias → 1 (se respetan 0/1 de los fotogramas a/b);
    - giros ×0,25 y cambios de escala ×0,3 (respiran, no tiemblan)."""
    if isinstance(el.get("op"), (int, float)) and 0 < el["op"] < 1:
        el["op"] = 1
    for k in el.get("keys", []):
        if "op" in k and 0.05 < k["op"] < 1:
            k["op"] = 1
        if "rot" in k:
            k["rot"] = round(k["rot"] * 0.25, 3)
        if "escala" in k:
            k["escala"] = round(1 + (k["escala"] - 1) * 0.3, 4)
    if "rot" in el and isinstance(el["rot"], (int, float)):
        el["rot"] = el["rot"] * 0.5
    # fotogramas a/b: el motor los fundía en rampa (de 1 a 0 en 0,25 s) → parpadeo de «fantasma».
    # Ahora cambian de golpe: se mantiene el valor anterior hasta justo antes de cada clave.
    ks = el.get("keys", [])
    opk = [k for k in ks if "op" in k and len(k) <= 3]
    if len(opk) > 3:
        otras = [k for k in ks if k not in opk]
        opk.sort(key=lambda k: k["t"])
        nuevas, prev = [], None
        for k in opk:
            if prev is not None and k["op"] != prev and k["t"] > 0.002:
                nuevas.append({"t": round(k["t"] - 0.001, 4), "op": prev})
            nuevas.append({"t": k["t"], "op": k["op"]})
            prev = k["op"]
        el["keys"] = otras + nuevas


def monocromar_episodio(ruta):
    e = json.load(open(ruta, encoding="utf-8"))
    e.setdefault("estilo_subtitulos", {}).update({"color_capsula": "#2a2a2ae0", "color_capsula_borde": "#ffffff70"})
    for esc in e["escenas"]:
        _recorre(esc)
        for el in esc.get("elementos", []):
            if el.get("tipo") == "rotulo" and "capsula" not in el:
                el["capsula"] = "#111111d8"
            if el.get("tipo") == "imagen" and PERSONA.match(os.path.basename(el.get("archivo", ""))[:-4]):
                calmar(el)
        esc["vineta"] = max(esc.get("vineta", 0.5), 0.6)
    json.dump(e, open(ruta, "w", encoding="utf-8"), ensure_ascii=False)


if __name__ == "__main__":
    d = sys.argv[1]
    print(monocromar_svg(os.path.join(d, "svg")))
    monocromar_episodio(os.path.join(d, "episodio.json"))
    print("ok", d)
