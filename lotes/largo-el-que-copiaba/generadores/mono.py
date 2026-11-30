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
    """Peón blanco: cabeza + cuerpo de campana; pies en `apoyo`·H. Variantes por nombre (sentado, cara, brazo, triste…)."""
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
    color = "#cfcfcf" if triste else BLANCO
    partes = []
    glow = max(W, H) * 0.012
    if cara:
        r = min(W, H) * 0.28
        hy = vy + H * 0.40
        partes.append(f'<circle cx="{_f(cx)}" cy="{_f(hy)}" r="{_f(r)}" fill="{color}"/>')
        partes.append(f'<path d="M{_f(cx - r * 2.0)} {_f(vy + H)} Q{_f(cx - r * 1.9)} {_f(hy + r * 1.35)} {_f(cx)} {_f(hy + r * 1.25)} '
                      f'Q{_f(cx + r * 1.9)} {_f(hy + r * 1.35)} {_f(cx + r * 2.0)} {_f(vy + H)} Z" fill="{color}"/>')
        if "marta" in n:
            partes.append(f'<circle cx="{_f(cx + r * 0.85)}" cy="{_f(hy - r * 0.85)}" r="{_f(r * 0.32)}" fill="{color}"/>')
        if "sorpresa" in n:
            partes.append(f'<circle cx="{_f(cx)}" cy="{_f(hy - r * 1.6)}" r="{_f(r * 0.12)}" fill="{color}"/>'
                          f'<rect x="{_f(cx - r * 0.07)}" y="{_f(hy - r * 2.5)}" width="{_f(r * 0.14)}" height="{_f(r * 0.7)}" rx="{_f(r * 0.07)}" fill="{color}"/>')
    else:
        if sentado:
            r = alto * 0.17
            cw = alto * 0.34
        elif nino:
            r = alto * 0.17
            cw = alto * 0.31
        else:
            r = alto * 0.15
            cw = alto * 0.29
        cw = min(cw, W * 0.46)
        r = min(r, W * 0.36, cw * 0.62)
        hy = arriba + r
        if triste:
            hy += r * 0.25
        cuello = hy + r * 1.05
        base = pies
        inc = 0
        if n.endswith("camina_a") or n.endswith("se_va_a") or "regate_a" in n:
            inc = -4
        elif n.endswith("camina_b") or n.endswith("se_va_b") or "regate_b" in n:
            inc = 4
        body = (f'<path d="M{_f(cx - cw * 0.42)} {_f(cuello)} Q{_f(cx)} {_f(cuello - r * 0.35)} {_f(cx + cw * 0.42)} {_f(cuello)} '
                f'Q{_f(cx + cw * 0.62)} {_f(cuello + (base - cuello) * 0.55)} {_f(cx + cw)} {_f(base - r * 0.15)} '
                f'Q{_f(cx + cw)} {_f(base)} {_f(cx + cw - r * 0.3)} {_f(base)} L{_f(cx - cw + r * 0.3)} {_f(base)} '
                f'Q{_f(cx - cw)} {_f(base)} {_f(cx - cw)} {_f(base - r * 0.15)} '
                f'Q{_f(cx - cw * 0.62)} {_f(cuello + (base - cuello) * 0.55)} {_f(cx - cw * 0.42)} {_f(cuello)} Z" fill="{color}"/>')
        head = f'<circle cx="{_f(cx)}" cy="{_f(hy)}" r="{_f(r)}" fill="{color}"/>'
        extra = []
        if "marta" in n:   # coleta
            extra.append(f'<circle cx="{_f(cx + r * 0.8)}" cy="{_f(hy - r * 0.8)}" r="{_f(r * 0.34)}" fill="{color}"/>')
        if "profesora" in n:   # moño
            extra.append(f'<circle cx="{_f(cx)}" cy="{_f(hy - r * 1.05)}" r="{_f(r * 0.32)}" fill="{color}"/>')
        if False:
            extra.append(f'<path d="M{_f(cx - cw * 0.35)} {_f(cuello + r * 0.6)} L{_f(cx + cw * 0.35)} {_f(cuello + r * 0.6)} '
                         f'L{_f(cx + cw * 0.5)} {_f(base - r * 0.4)} L{_f(cx - cw * 0.5)} {_f(base - r * 0.4)} Z" fill="none" '
                         f'stroke="#1a1a1a" stroke-width="{_f(r * 0.12)}" stroke-linejoin="round"/>')
        brazo = None
        if re.search(r"senala|explica|mano|entrega|idea|aplaude|saluda|pide", n):
            ang = -35 if re.search(r"idea|mano|saluda", n) else 10
            if n.endswith("_b"):
                ang -= 15
            hx, hy2 = cx + cw * 0.45, cuello + r * 0.7
            L = alto * (0.32 if not sentado else 0.3)
            ex, ey = hx + L * math.cos(math.radians(ang)), hy2 + L * math.sin(math.radians(ang))
            brazo = (f'<path d="M{_f(hx)} {_f(hy2)} L{_f(ex)} {_f(ey)}" stroke="{color}" stroke-width="{_f(r * 0.42)}" stroke-linecap="round"/>'
                     f'<circle cx="{_f(ex)}" cy="{_f(ey)}" r="{_f(r * 0.3)}" fill="{color}"/>')
        g = head + body + "".join(extra) + (brazo or "")
        if inc:
            g = f'<g transform="rotate({inc} {_f(cx)} {_f(base)})">{g}</g>'
        partes.append(g)
        # sombra en el suelo
        partes.insert(0, f'<ellipse cx="{_f(cx)}" cy="{_f(base)}" rx="{_f(cw * 1.25)}" ry="{_f(cw * 0.12)}" fill="#ffffff" opacity="0.10"/>')
    fid = "mg" + re.sub(r"\W", "", nombre)
    defs = (f'<defs><filter id="{fid}" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur in="SourceAlpha" stdDeviation="{_f(glow)}" result="b"/>'
            f'<feFlood flood-color="#ffffff" flood-opacity="0.55"/><feComposite in2="b" operator="in" result="h"/>'
            f'<feMerge><feMergeNode in="h"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>')
    return defs + f'<g filter="url(#{fid})">' + "".join(partes) + "</g>"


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


def monocromar_episodio(ruta):
    e = json.load(open(ruta, encoding="utf-8"))
    e.setdefault("estilo_subtitulos", {}).update({"color_capsula": "#2a2a2ae0", "color_capsula_borde": "#ffffff70"})
    for esc in e["escenas"]:
        _recorre(esc)
        for el in esc.get("elementos", []):
            if el.get("tipo") == "rotulo" and "capsula" not in el:
                el["capsula"] = "#111111d8"
        esc["vineta"] = max(esc.get("vineta", 0.5), 0.6)
    json.dump(e, open(ruta, "w", encoding="utf-8"), ensure_ascii=False)


if __name__ == "__main__":
    d = sys.argv[1]
    print(monocromar_svg(os.path.join(d, "svg")))
    monocromar_episodio(os.path.join(d, "episodio.json"))
    print("ok", d)
