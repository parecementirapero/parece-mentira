"""Ilustraciones del vídeo 02 («Un Fórmula 1 podría ir por el techo») del lote 2026-11-20-manana, redibujadas con el
ESTILO DEL VÍDEO LARGO (luz principal, degradados de volumen, luz de borde, sombra de contacto, grano, reflejos y fondos por capas).
Mismos nombres, lienzos y composición que las de `ilus_1120m.py`, para que `gen_02.py` las use sin cambios de posición.
Sin marcas, logos, patrocinadores, números ni letras.
Uso: python3 ilus_1120m_v02.py DIR_SVG"""
import math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_personajes import Lz, F, mix, sombra_suelo, suave  # noqa: E402

FRIO = dict(luz=(-0.6, -0.8), rim="#cfefff")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _pp(pts):
    return " ".join(f"{F(x)} {F(y)}" for x, y in pts)


# =========================================================================== RUEDA DE PERFIL
def _rueda(z, cx, cy, R, acento):
    """Neumático de perfil con llanta de radios, luz arriba-izquierda y brillo en el flanco."""
    z(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{z.rad((cx - R * 0.25, cy - R * 0.3), R * 1.15, [(0, "#3a3a40"), (0.7, "#1a1a1e"), (1, "#060608")])}"/>')
    # banda de la goma (sin letras) y flanco
    z(f'<circle cx="{cx}" cy="{cy}" r="{F(R * 0.83)}" fill="none" stroke="#e8c84a" stroke-width="{F(R * 0.035)}" opacity="0.85"/>',
      f'<path d="M{F(cx - R * 0.92)} {F(cy - R * 0.1)} A{R * 0.92} {R * 0.92} 0 0 1 {F(cx - R * 0.1)} {F(cy - R * 0.92)}" stroke="#9a9aa6" stroke-width="{F(R * 0.07)}" fill="none" opacity="0.45" stroke-linecap="round"/>',
      f'<path d="M{F(cx + R * 0.55)} {F(cy + R * 0.7)} A{R * 0.9} {R * 0.9} 0 0 0 {F(cx + R * 0.88)} {F(cy + R * 0.2)}" stroke="#cfefff" stroke-width="{F(R * 0.04)}" fill="none" opacity="0.35" stroke-linecap="round"/>')
    rr = R * 0.66
    z(f'<circle cx="{cx}" cy="{cy}" r="{F(rr)}" fill="{z.rad((cx + rr * 0.2, cy + rr * 0.2), rr, [(0, "#2a2c32"), (0.85, "#141418"), (1, "#050506")])}"/>')
    met = z.lin((cx - rr, cy - rr), (cx + rr, cy + rr), [(0, "#f4f6fa"), (0.45, "#9aa2ae"), (1, "#3a3e46")])
    for k in range(10):
        a = math.radians(k * 36 + 8)
        b1, b2 = a - 0.16, a + 0.16
        p0 = (cx + math.cos(a) * rr * 0.2, cy + math.sin(a) * rr * 0.2)
        p1 = (cx + math.cos(b1) * rr * 0.9, cy + math.sin(b1) * rr * 0.9)
        p2 = (cx + math.cos(b2) * rr * 0.9, cy + math.sin(b2) * rr * 0.9)
        z(f'<path d="M{_pp([p0, p1])} A{F(rr * 0.9)} {F(rr * 0.9)} 0 0 1 {_pp([p2])} Z" fill="{met}" opacity="0.92"/>')
    z(f'<circle cx="{cx}" cy="{cy}" r="{F(rr * 0.93)}" fill="none" stroke="{met}" stroke-width="{F(R * 0.07)}"/>',
      f'<circle cx="{cx}" cy="{cy}" r="{F(rr * 0.24)}" fill="{z.rad((cx - 4, cy - 4), rr * 0.26, [(0, mix(acento, "#ffffff", 0.5)), (0.6, acento), (1, mix(acento, "#000000", 0.5))])}"/>',
      f'<circle cx="{cx}" cy="{cy}" r="{F(rr * 0.08)}" fill="#e8ecf2"/>',
      f'<path d="M{F(cx - rr * 0.8)} {F(cy - rr * 0.35)} A{F(rr * 0.88)} {F(rr * 0.88)} 0 0 1 {F(cx - rr * 0.1)} {F(cy - rr * 0.87)}" stroke="#ffffff" stroke-width="{F(R * 0.04)}" fill="none" opacity="0.7" stroke-linecap="round"/>')


def _tonos(col):
    """Luz, sombra y sombra profunda de la pintura (la blanca se sombrea más suave para que siga leyéndose blanca)."""
    c = col.lstrip("#")
    lum = sum(int(c[i:i + 2], 16) for i in (0, 2, 4)) / 765
    if lum > 0.8:
        return mix(col, "#ffffff", 0.7), mix(col, "#3a4258", 0.38), mix(col, "#0e1220", 0.62)
    return mix(col, "#ffffff", 0.55), mix(col, "#0a1a2a", 0.45), mix(col, "#04070c", 0.72)


# =========================================================================== MONOPLAZA DE PERFIL
def f1(n="f1", col="#19b6c8", col2="#ff7a1a"):
    """Monoplaza genérico de perfil mirando a la derecha. Lienzo 1200×380. Ruedas: trasera (300, 280) r92, delantera (960, 280) r88;
    apoyan en y≈370 (0,97 de la altura). Piloto con casco blanco en la cabina, halo, alerones trasero (izq.) y delantero (der.)."""
    w, h = 1200, 380
    z = Lz(n, w, h, **FRIO)
    claro, sombra, hondo = _tonos(col)
    carb = z.lin((0, 60), (0, 320), [(0, "#4a4e58"), (0.4, "#1e2026"), (1, "#08090c")])
    sombra_suelo(z, 640, 370, 590, 20, op=0.55)
    for x, rx in ((300, 120), (960, 112)):
        z(f'<ellipse cx="{x}" cy="371" rx="{rx}" ry="9" fill="{z.rad((x, 371), rx, [(0, "#000", 0.7), (1, "#000", 0)])}"/>')
    # ---- alerón trasero: pilón, perfiles (main plane + flap + beam wing) y placa lateral de carbono con acento
    z(f'<path d="M180 252 C190 200 198 150 214 112 L228 112 C214 150 208 200 204 254 Z" fill="{carb}"/>')
    pl = z.lin((50, 56), (210, 250), [(0, "#5a5e6a"), (0.35, "#24262e"), (1, "#0a0b0e")])
    z(f'<path d="M50 60 L204 56 C210 56 212 60 211 66 L198 140 C194 164 186 182 172 194 L96 200 C84 200 76 194 74 184 L48 68 C47 64 47 60 50 60 Z" fill="{pl}"/>',
      f'<path d="M54 64 L206 60 L204 74 L58 82 Z" fill="{col2}"/>',
      f'<path d="M84 186 C120 150 160 120 200 108" stroke="{col2}" stroke-width="9" fill="none"/>',
      '<path d="M64 96 C110 88 160 88 204 92 M66 122 C110 114 160 112 200 116" stroke="#8a90a0" stroke-width="2.5" opacity="0.55" fill="none"/>',
      '<path d="M52 60 L204 56" stroke="#ffffff" stroke-width="3.5" opacity="0.8" stroke-linecap="round"/>',
      '<path d="M98 198 L170 192 C184 180 192 164 196 140" stroke="#cfefff" stroke-width="3" opacity="0.5" fill="none"/>')
    z(f'<path d="M112 226 C140 218 170 216 196 220 L194 232 C170 230 140 232 114 238 Z" fill="{carb}"/>')
    # ---- suelo / fondo plano y difusor
    z(f'<path d="M140 300 L170 282 L1060 284 L1072 296 L1040 306 L180 310 Z" fill="{carb}"/>',
      '<path d="M178 284 L1056 286" stroke="#8a90a0" stroke-width="2" opacity="0.6"/>',
      f'<path d="M150 304 L176 286 L196 296 L170 316 Z" fill="{carb}"/>')
    # ---- suspensión (detrás de las ruedas)
    for (x0, y0), (x1, y1) in (((214, 236), (300, 268)), ((214, 268), (300, 292)), ((880, 236), (960, 270)), ((880, 262), (960, 290)), ((860, 250), (952, 236))):
        z(f'<path d="M{x0} {y0} L{x1} {y1}" stroke="#14161a" stroke-width="9" stroke-linecap="round"/>',
          f'<path d="M{x0} {y0 - 2} L{x1} {y1 - 2}" stroke="#7a808c" stroke-width="2.5" stroke-linecap="round" opacity="0.7"/>')
    # ---- piloto: casco (detrás de la carrocería de la cabina)
    hx, hy, hr = 616, 118, 31
    z(f'<circle cx="{hx}" cy="{hy}" r="{hr}" fill="{z.rad((hx - 12, hy - 14), hr * 1.25, [(0, "#ffffff"), (0.55, "#e6e8ee"), (0.9, "#9aa0ae"), (1, "#5a6070")])}"/>',
      f'<path d="M{hx - 29} {hy + 10} C{hx - 10} {hy + 5} {hx + 12} {hy + 6} {hx + 30} {hy + 10}" stroke="{col2}" stroke-width="7" fill="none"/>',
      f'<path d="M{hx - 8} {hy - 14} C{hx + 8} {hy - 18} {hx + 24} {hy - 14} {hx + 31} {hy - 6} L{hx + 31} {hy + 4} C{hx + 20} {hy + 1} {hx + 6} {hy} {hx - 8} {hy + 2} Z" '
      f'fill="{z.lin((hx, hy - 14), (hx + 30, hy + 2), [(0, "#7ae8ff"), (0.35, "#1a2a5a"), (0.8, "#0a0e1e"), (1, "#5a2a8a")])}"/>',
      f'<path d="M{hx + 2} {hy - 13} L{hx + 22} {hy - 12}" stroke="#ffffff" stroke-width="2.5" opacity="0.8" stroke-linecap="round"/>',
      f'<path d="M{hx - 20} {hy - 18} A{hr - 6} {hr - 6} 0 0 1 {hx + 4} {hy - 25}" stroke="#ffffff" stroke-width="4" fill="none" opacity="0.9" stroke-linecap="round"/>')
    # ---- carrocería principal
    cuerpo = ("M178 286 L166 248 C168 224 178 210 202 204 C290 190 400 168 482 138 C500 116 514 100 548 98 C566 98 574 108 576 124 "
              "L580 140 C622 141 668 143 706 148 C800 160 900 192 1010 226 C1080 246 1130 255 1158 262 C1170 266 1168 278 1154 280 "
              "C1100 283 1030 281 960 276 L700 286 Z")
    gc = z.lin((0, 96), (0, 292), [(0, claro), (0.28, col), (0.62, sombra), (1, hondo)])
    z(f'<path d="{cuerpo}" fill="{gc}"/>')
    cl = z.clip(cuerpo)
    z(f'<g clip-path="{cl}">',
      # reflejo de horizonte: arriba cielo claro, abajo suelo oscuro
      f'<rect x="150" y="228" width="1050" height="70" fill="{z.lin((0, 228), (0, 298), [(0, "#000000", 0.0), (0.08, "#000000", 0.35), (1, "#000000", 0.15)])}"/>',
      '<path d="M170 230 C400 226 800 228 1160 270" stroke="#ffffff" stroke-width="2" opacity="0.35" fill="none"/>',
      # franja de acento a lo largo del morro y el capó
      f'<path d="M520 200 C640 196 760 200 860 214 C960 230 1060 252 1170 268" stroke="{col2}" stroke-width="13" fill="none"/>',
      f'<path d="M520 194 C640 190 760 194 860 208 C960 224 1060 246 1170 262" stroke="{mix(col2, "#ffffff", 0.5)}" stroke-width="3" fill="none" opacity="0.8"/>',
      f'<path d="M200 214 C290 200 380 186 470 158" stroke="{col2}" stroke-width="10" fill="none"/>',
      # rejillas de refrigeración en la tapa del motor
      *[f'<path d="M{x} {y} l26 -9" stroke="{hondo}" stroke-width="4" opacity="0.6" stroke-linecap="round"/>' for x, y in ((300, 196), (320, 190), (340, 184), (360, 178))],
      # luz de borde (rim) abajo
      f'<path d="M180 284 L700 284 L960 274 C1030 279 1100 281 1154 278" stroke="#cfefff" stroke-width="4" fill="none" opacity="0.45"/>',
      "</g>")
    # toma de aire del airbox y reflejos largos
    z('<path d="M540 104 C552 100 562 102 568 112 L566 124 C558 116 548 112 540 112 Z" fill="#05070a"/>', f'<g clip-path="{cl}">',
      f'<path d="M210 200 C300 186 400 164 480 136" stroke="#ffffff" stroke-width="5" fill="none" opacity="0.65" stroke-linecap="round"/>',
      f'<path d="M712 152 C800 163 900 194 1010 228 C1080 248 1120 255 1150 262" stroke="#ffffff" stroke-width="4" fill="none" opacity="0.75" stroke-linecap="round"/>',
      f'<path d="M760 166 C860 180 960 210 1060 244" stroke="#ffffff" stroke-width="16" fill="none" opacity="0.12" stroke-linecap="round"/>', "</g>")
    # ---- pontón lateral
    pont = "M726 190 C700 180 640 178 590 184 C500 194 420 216 384 262 C380 272 386 282 400 284 L704 284 C722 270 730 236 726 190 Z"
    z(f'<path d="{pont}" fill="{z.lin((0, 178), (0, 286), [(0, claro), (0.25, col), (0.7, sombra), (1, hondo)])}"/>')
    cp = z.clip(pont)
    z(f'<g clip-path="{cp}"><rect x="380" y="240" width="360" height="50" fill="#000" opacity="0.25"/>',
      f'<path d="M420 250 C500 226 600 214 720 214" stroke="{col2}" stroke-width="9" fill="none"/></g>',
      '<path d="M728 188 C738 200 740 220 734 238 L722 236 C726 220 724 204 714 192 Z" fill="#05070a"/>',
      '<path d="M600 186 C660 182 700 184 722 190" stroke="#ffffff" stroke-width="4" fill="none" opacity="0.8" stroke-linecap="round"/>',
      '<path d="M404 282 L700 282" stroke="#cfefff" stroke-width="3" opacity="0.5"/>')
    # ---- halo y retrovisor
    z('<path d="M560 104 C600 92 660 92 690 104 C702 112 708 128 708 150" stroke="#16181e" stroke-width="10" fill="none" stroke-linecap="round"/>',
      '<path d="M562 100 C600 89 660 89 688 100" stroke="#9aa2b0" stroke-width="2.5" fill="none" opacity="0.8" stroke-linecap="round"/>',
      '<path d="M716 152 L738 140" stroke="#16181e" stroke-width="4"/>',
      f'<path d="M732 128 L760 130 L758 146 L734 146 Z" fill="{carb}"/><path d="M736 132 L756 133" stroke="#ffffff" stroke-width="2" opacity="0.6"/>')
    # ---- alerón delantero (varios perfiles y placa)
    z(f'<path d="M1046 300 C1100 296 1160 296 1196 298 L1196 310 C1150 312 1090 312 1046 310 Z" fill="{carb}"/>',
      f'<path d="M1050 288 C1090 280 1130 280 1170 286 L1168 294 C1130 290 1090 292 1052 298 Z" fill="{carb}"/>',
      f'<path d="M1054 276 C1084 266 1112 266 1140 274 L1138 282 C1110 276 1086 278 1056 286 Z" fill="{carb}"/>')
    pe = z.lin((1040, 262), (1196, 312), [(0, mix(col2, "#ffffff", 0.35)), (0.5, col2), (1, mix(col2, "#000000", 0.5))])
    z(f'<path d="M1150 268 L1194 266 C1198 266 1199 270 1198 274 L1196 312 L1150 314 C1144 300 1144 282 1150 268 Z" fill="{pe}"/>',
      '<path d="M1152 270 L1192 268" stroke="#ffffff" stroke-width="3" opacity="0.7"/>',
      '<path d="M1050 300 C1100 296 1160 296 1194 298" stroke="#9aa2b0" stroke-width="2" fill="none" opacity="0.7"/>')
    # ---- ruedas
    _rueda(z, 300, 280, 92, col2)
    _rueda(z, 960, 280, 88, col2)
    z.guardar()
    return _a(n)


def f1_arriba(n="f1_arriba", col="#19b6c8", col2="#ff7a1a"):
    """Monoplaza visto desde arriba, morro hacia arriba. Lienzo 300×640: alerón delantero y≈20–62, ruedas delanteras y≈120–230,
    traseras y≈440–570, alerón trasero y≈580–625. Luz cenital desde arriba a la izquierda."""
    w, h = 300, 640
    z = Lz(n, w, h, **SOL)
    claro, sombra, hondo = _tonos(col)
    carb = z.lin((0, 0), (300, 0), [(0, "#4a4e58"), (0.5, "#1e2026"), (1, "#0a0b0e")])
    cu = ("M140 64 L160 64 C163 130 168 200 174 262 C200 270 232 284 238 310 L238 410 C236 460 200 500 182 540 L172 584 L128 584 L118 540 "
          "C100 500 64 460 62 410 L62 310 C68 284 100 270 126 262 C132 200 137 130 140 64 Z")
    # sombra proyectada (abajo-derecha, suave)
    z(f'<g transform="translate(9 11)" opacity="0.45" filter="url(#blur8)"><path d="{cu}" fill="#000"/><rect x="20" y="24" width="260" height="36" fill="#000"/>'
      '<rect x="234" y="120" width="54" height="110" fill="#000"/><rect x="234" y="442" width="64" height="128" fill="#000"/><rect x="40" y="582" width="222" height="42" fill="#000"/></g>')
    # suelo
    z(f'<path d="M100 262 L200 262 L246 330 L248 548 L52 548 L54 330 Z" fill="{carb}"/>',
      '<path d="M100 264 L56 330 L54 546" stroke="#8a90a0" stroke-width="2" fill="none" opacity="0.6"/>')
    # neumáticos
    def neu(x, y, ww, hh):
        z(f'<rect x="{x}" y="{y}" width="{ww}" height="{hh}" rx="14" fill="{z.lin((x, 0), (x + ww, 0), [(0, "#55555e"), (0.3, "#24242a"), (1, "#08080a")])}"/>')
        for k in range(1, int(hh / 14)):
            z(f'<path d="M{x + 4} {y + k * 14} L{x + ww - 4} {y + k * 14}" stroke="#000" stroke-width="2" opacity="0.3"/>')
        z(f'<path d="M{x + 8} {y + 12} L{x + 8} {y + hh - 12}" stroke="#9a9aa6" stroke-width="3" opacity="0.5" stroke-linecap="round"/>')
    neu(12, 120, 54, 110); neu(234, 120, 54, 110); neu(2, 442, 64, 128); neu(234, 442, 64, 128)
    # brazos de suspensión
    for y in (150, 196):
        z(f'<path d="M66 {y} L144 {y + 22} M234 {y} L156 {y + 22}" stroke="#16181e" stroke-width="6" stroke-linecap="round"/>')
    for y in (470, 530):
        z(f'<path d="M66 {y} L100 {y + 6} M234 {y} L200 {y + 6}" stroke="#16181e" stroke-width="6" stroke-linecap="round"/>')
    # carrocería
    z(f'<path d="{cu}" fill="{z.lin((60, 0), (240, 0), [(0, claro), (0.3, col), (0.75, sombra), (0.93, hondo), (1, "#cfefff")])}"/>')
    cl = z.clip(cu)
    z(f'<g clip-path="{cl}"><path d="M150 64 L150 290" stroke="{col2}" stroke-width="14"/>',
      f'<path d="M150 410 L150 584" stroke="{col2}" stroke-width="12"/>',
      f'<path d="M66 420 C96 390 116 340 126 290 M234 420 C204 390 184 340 174 290" stroke="{col2}" stroke-width="10" fill="none"/>',
      f'<path d="M80 450 C110 470 190 470 220 450" stroke="{hondo}" stroke-width="3" fill="none" opacity="0.5"/></g>',
      '<path d="M143 70 C140 140 134 210 128 262" stroke="#ffffff" stroke-width="4" fill="none" opacity="0.7" stroke-linecap="round"/>',
      '<path d="M70 420 L68 316 C74 292 98 278 122 270" stroke="#ffffff" stroke-width="4" fill="none" opacity="0.6" stroke-linecap="round"/>')
    # tomas de los pontones y cabina
    z('<path d="M72 318 C84 300 100 290 116 288 L114 302 C100 304 88 312 78 326 Z M228 318 C216 300 200 290 184 288 L186 302 C200 304 212 312 222 326 Z" fill="#05070a"/>',
      '<path d="M120 300 C120 280 180 280 180 300 L176 372 C170 384 130 384 124 372 Z" fill="#0a0c12"/>')
    z(f'<circle cx="150" cy="330" r="24" fill="{z.rad((140, 320), 30, [(0, "#ffffff"), (0.6, "#e0e2ea"), (1, "#7a8090")])}"/>',
      f'<path d="M150 306 L150 354" stroke="{col2}" stroke-width="7"/>',
      '<path d="M138 314 A18 18 0 0 1 154 310" stroke="#ffffff" stroke-width="4" fill="none" stroke-linecap="round"/>')
    # halo
    z('<path d="M150 290 C120 296 116 330 124 360 M150 290 C180 296 184 330 176 360 M150 290 L150 300" stroke="#16181e" stroke-width="7" fill="none" stroke-linecap="round"/>',
      '<path d="M146 292 C122 300 118 330 124 354" stroke="#9aa2b0" stroke-width="2" fill="none" opacity="0.7"/>')
    # airbox
    z(f'<ellipse cx="150" cy="398" rx="16" ry="12" fill="{hondo}"/><ellipse cx="150" cy="396" rx="9" ry="6" fill="#05070a"/>')
    # alerón delantero y trasero
    pe = z.lin((0, 20), (0, 64), [(0, mix(col2, "#ffffff", 0.35)), (0.5, col2), (1, mix(col2, "#000", 0.5))])
    z(f'<path d="M20 30 C80 22 220 22 280 30 L280 58 C220 52 80 52 20 58 Z" fill="{carb}"/>',
      f'<path d="M20 26 L32 26 L32 62 L20 62 Z M268 26 L280 26 L280 62 L268 62 Z" fill="{pe}"/>',
      f'<path d="M34 40 C90 34 210 34 266 40" stroke="{col2}" stroke-width="6" fill="none"/>',
      '<path d="M24 30 C80 22 220 22 276 30" stroke="#ffffff" stroke-width="2.5" fill="none" opacity="0.7"/>')
    z(f'<rect x="38" y="582" width="224" height="42" rx="6" fill="{carb}"/>',
      f'<rect x="38" y="582" width="14" height="42" rx="3" fill="{pe}"/><rect x="248" y="582" width="14" height="42" rx="3" fill="{pe}"/>',
      f'<path d="M56 590 L244 590" stroke="{col2}" stroke-width="5"/>',
      '<path d="M54 598 L246 598" stroke="#000" stroke-width="3" opacity="0.5"/><path d="M54 586 L246 586" stroke="#ffffff" stroke-width="2" opacity="0.5"/>',
      '<path d="M140 560 L160 560 L158 584 L142 584 Z" fill="#16181e"/>')
    z.guardar()
    return _a(n)


# =========================================================================== PERFILES DE ALA / ALERÓN
def perfil_ala(n="perfil_ala", invertido=False):
    """Sección de un ala (curva arriba); invertido=True: la misma volteada (alerón de coche, curva abajo). Lienzo 900×360.
    Borde de ataque a la izquierda (x≈60), de salida a la derecha (x≈840). Metal con largueros y huecos de aligerado."""
    w, h = 900, 360
    z = Lz(n, w, h, **FRIO)

    def Y(y):
        return 360 - y if invertido else y

    def path(pts_d):
        out = []
        for tok in pts_d:
            if isinstance(tok, str):
                out.append(tok)
            else:
                out.append(f"{F(tok[0])} {F(Y(tok[1]))}")
        return " ".join(out)
    sup = [(60, 182), (90, 110), (200, 64), (330, 56), (520, 70), (700, 118), (840, 170)]
    inf = [(840, 170), (700, 196), (520, 212), (330, 214), (160, 206), (80, 198), (60, 190)]
    d = path(["M", sup[0], "C", (70, 120), (200, 56), (330, 56), "C", (480, 56), (680, 100), (840, 170),
              "C", (680, 200), (420, 220), (260, 212), "C", (160, 208), (80, 200), (60, 190), "Z"])
    # extrusión (la cara de atrás asoma arriba-izquierda → volumen)
    off = (-18, -14) if not invertido else (-18, 14)
    z(f'<path d="{d}" fill="{z.lin((0, Y(50)), (0, Y(220)), [(0, "#a8b6cc"), (1, "#4a5a78")])}" transform="translate({off[0]} {off[1]})"/>')
    for (x, y) in sup[1:-1]:
        z(f'<path d="M{x} {Y(y)} l{off[0]} {off[1]}" stroke="#8a9ab8" stroke-width="2" opacity="0.6"/>')
    top, bot = (Y(56), Y(214)) if not invertido else (Y(214), Y(56))
    g = z.lin((0, min(top, bot)), (0, max(top, bot)), [(0, "#f4f8ff"), (0.35, "#c4cee0"), (0.8, "#7a8aa8"), (1, "#4a5a78")])
    z(f'<path d="{d}" fill="{g}"/>')
    cl = z.clip(d)
    # costillas internas: largueros y huecos de aligerado, con luz de borde
    z(f'<g clip-path="{cl}">')
    for x in (230, 520):
        z(f'<rect x="{x - 9}" y="0" width="18" height="360" fill="#5a6a86" opacity="0.55"/>')
    for cx, ry in ((150, 38), (375, 52), (650, 36)):
        cy = Y(142 if cx != 650 else 158)
        rx = 58 if cx == 375 else 44
        z(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry * 0.85}" fill="{z.lin((0, cy - ry), (0, cy + ry), [(0, "#1a2438"), (1, "#3a4a68")])}"/>',
          f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry * 0.85}" fill="none" stroke="#ffffff" stroke-width="3" opacity="0.35"/>')
    z(f'<path d="{path(["M", (66, 176), "C", (80, 120), (200, 66), (330, 66), "C", (480, 66), (680, 108), (820, 168)])}" stroke="#ffffff" stroke-width="7" fill="none" opacity="0.75" stroke-linecap="round"/>',
      "</g>")
    z(f'<path d="{d}" fill="none" stroke="#e8f2ff" stroke-width="3" opacity="0.8"/>',
      f'<path d="{path(["M", (90, 202), "C", (200, 212), (420, 218), (690, 198)])}" stroke="#cfefff" stroke-width="4" fill="none" opacity="0.6" stroke-linecap="round"/>')
    for x in (200, 420, 640):
        z(f'<circle cx="{x}" cy="{Y(90 if x < 600 else 120)}" r="4" fill="#5a6a86"/>')
    z.guardar()
    return _a(n)


# =========================================================================== AVIÓN
def avion(n="avion"):
    """Avión de pasajeros genérico de perfil (morro a la derecha), sin aerolínea ni letras. Lienzo 1200×420:
    fuselaje x≈120–1175, y≈160–272; deriva arriba-izquierda hasta y≈40; ala y motor hacia abajo hasta y≈400."""
    w, h = 1200, 420
    z = Lz(n, w, h, **SOL)
    met = z.lin((0, 150), (0, 280), [(0, "#ffffff"), (0.35, "#eef2f8"), (0.7, "#b8c2d4"), (1, "#6a7890")])
    # ala lejana (detrás)
    z(f'<path d="M600 178 L760 178 L900 120 L870 118 Z" fill="#8a96ac"/>')
    # deriva y estabilizador lejano
    z(f'<path d="M150 168 L118 36 C120 30 130 28 138 30 L190 40 L330 166 Z" fill="{z.lin((120, 30), (320, 170), [(0, "#f4f6fa"), (1, "#9aa6bc")])}"/>',
      '<path d="M126 40 L180 44 L310 160" stroke="#ffffff" stroke-width="3" fill="none" opacity="0.8"/>',
      f'<path d="M122 36 L190 40 L210 60 L132 58 Z" fill="#2a5aa8"/>')
    # fuselaje
    fus = ("M120 224 C118 196 150 176 220 168 L300 162 L980 160 C1060 160 1120 176 1158 200 C1176 212 1180 226 1170 236 "
           "C1140 260 1080 272 1000 272 L300 272 C220 272 150 262 128 246 C122 240 120 232 120 224 Z")
    z(f'<path d="{fus}" fill="{met}"/>')
    cl = z.clip(fus)
    z(f'<g clip-path="{cl}">',
      '<rect x="100" y="236" width="1100" height="40" fill="#5a6a86" opacity="0.25"/>',
      '<path d="M140 246 L1160 238" stroke="#2a5aa8" stroke-width="9"/><path d="M140 256 L1150 250" stroke="#5aa0ff" stroke-width="4"/>',
      '<path d="M140 272 L1160 266" stroke="#cfefff" stroke-width="4" opacity="0.5"/>',
      "</g>")
    z('<path d="M220 172 L980 166 C1060 168 1110 180 1150 202" stroke="#ffffff" stroke-width="6" fill="none" opacity="0.9" stroke-linecap="round"/>')
    # ventanillas, puertas y cabina
    for i in range(30):
        x = 330 + i * 22
        if 555 < x < 600:
            continue
        z(f'<rect x="{x}" y="192" width="11" height="15" rx="5" fill="#1a2438"/><rect x="{x + 2}" y="193" width="4" height="5" rx="2" fill="#9ad0ff" opacity="0.7"/>')
    for x in (300, 570, 1010):
        z(f'<rect x="{x}" y="180" width="30" height="62" rx="8" fill="none" stroke="#8a96ac" stroke-width="2.5"/>')
    z('<path d="M1088 192 L1128 192 C1140 196 1150 202 1156 210 L1100 210 Z" fill="#1a2438"/>',
      '<path d="M1094 195 L1124 195 L1112 205 L1098 205 Z" fill="#7ab8e8" opacity="0.6"/>')
    # ala cercana y motor
    ala = "M540 236 L770 236 C780 240 780 246 772 250 L560 402 C552 408 540 408 534 402 L470 402 C464 398 466 392 470 388 Z"
    z(f'<path d="{ala}" fill="{z.lin((470, 236), (780, 400), [(0, "#e4eaf4"), (0.5, "#a8b4c8"), (1, "#6a7890")])}"/>',
      '<path d="M548 238 L766 238" stroke="#ffffff" stroke-width="4" opacity="0.8"/>',
      '<path d="M540 300 L700 300 M520 340 L640 340" stroke="#6a7890" stroke-width="2" opacity="0.6"/>',
      '<path d="M470 400 L540 400" stroke="#2a5aa8" stroke-width="6"/>')
    z('<path d="M610 268 L640 290 L700 290 L690 268 Z" fill="#8a96ac"/>')
    mot = z.lin((0, 280), (0, 350), [(0, "#f4f6fa"), (0.4, "#c8d0dc"), (1, "#5a6478")])
    z(f'<path d="M560 290 L700 284 C726 284 740 300 740 316 C740 334 726 350 700 350 L566 346 C550 340 546 296 560 290 Z" fill="{mot}"/>',
      '<ellipse cx="736" cy="317" rx="12" ry="32" fill="#1a1e28"/><ellipse cx="736" cy="317" rx="6" ry="20" fill="#3a404e"/>',
      '<path d="M570 292 L700 287" stroke="#ffffff" stroke-width="4" opacity="0.8"/>',
      '<path d="M540 300 L566 296 L566 344 L540 338 Z" fill="#4a5262"/>')
    # estabilizador cercano
    z(f'<path d="M140 220 L250 218 L230 232 L120 238 Z" fill="{z.lin((0, 216), (0, 240), [(0, "#e4eaf4"), (1, "#7a889e")])}"/>')
    z.guardar()
    return _a(n)


# =========================================================================== VELOCÍMETRO Y AGUJA
def velocimetro(n="velocimetro"):
    """Esfera semicircular sin números: centro (400, 460), radio exterior ≈350. La aguja (aguja_vel) gira sobre ese centro."""
    w, h = 800, 520
    z = Lz(n, w, h, **FRIO)
    cx, cy = 400, 460
    sombra_suelo(z, cx, 492, 360, 18, op=0.45)
    semi = lambda r: f"M{cx - r} {cy} A{r} {r} 0 0 1 {cx + r} {cy} Z"
    # bisel cromado
    z(f'<path d="M{cx - 360} {cy + 18} L{cx - 360} {cy} A360 360 0 0 1 {cx + 360} {cy} L{cx + 360} {cy + 18} Z" '
      f'fill="{z.lin((40, 100), (760, 480), [(0, "#f4f8ff"), (0.3, "#8a94a6"), (0.55, "#e0e6f0"), (0.8, "#4a5262"), (1, "#a8b2c4")])}"/>',
      f'<path d="{semi(336)}" fill="#05070c"/>')
    z(f'<path d="{semi(330)}" fill="{z.rad((cx, cy - 60), 380, [(0, "#2a3448"), (0.6, "#121826"), (1, "#05070c")])}"/>')
    # anillo luminoso interior y zona roja
    z(f'<path d="M{cx - 250} {cy} A250 250 0 0 1 {cx + 250} {cy}" stroke="#2ff3ff" stroke-width="22" fill="none" opacity="0.14"/>',
      f'<path d="M{cx - 250} {cy} A250 250 0 0 1 {cx + 250} {cy}" stroke="#2ff3ff" stroke-width="4" fill="none" opacity="0.7"/>')
    a0 = math.radians(180 + 140)
    x0, y0 = cx + 312 * math.cos(a0), cy + 312 * math.sin(a0)
    z(f'<path d="M{F(x0)} {F(y0)} A312 312 0 0 1 {cx + 312} {cy}" stroke="#ff3d3d" stroke-width="18" fill="none" opacity="0.9"/>',
      f'<path d="M{F(x0)} {F(y0)} A312 312 0 0 1 {cx + 312} {cy}" stroke="#ff3d3d" stroke-width="40" fill="none" opacity="0.15"/>')
    # marcas
    for k in range(49):
        a = math.pi + k * math.pi / 48
        mayor = k % 4 == 0
        r1 = 278 if mayor else 296
        x1, y1 = cx + r1 * math.cos(a), cy + r1 * math.sin(a)
        x2, y2 = cx + 322 * math.cos(a), cy + 322 * math.sin(a)
        colm = "#ff6a5a" if k >= 41 else "#e8f4ff"
        z(f'<path d="M{F(x1)} {F(y1)} L{F(x2)} {F(y2)}" stroke="{colm}" stroke-width="{9 if mayor else 3.5}" stroke-linecap="round"/>')
    # piezas de la esfera: tapa central (la aguja pone su propio eje encima)
    z(f'<circle cx="{cx}" cy="{cy}" r="56" fill="{z.rad((cx - 16, cy - 20), 60, [(0, "#4a5468"), (1, "#0a0e16")])}"/>',
      f'<circle cx="{cx}" cy="{cy}" r="56" fill="none" stroke="#8a94a6" stroke-width="3"/>')
    # cristal: reflejo diagonal
    cl = z.clip(semi(330))
    z(f'<g clip-path="{cl}"><path d="M{cx - 340} {cy - 120} L{cx - 60} {cy - 360} L{cx + 40} {cy - 360} L{cx - 280} {cy - 40} Z" fill="#ffffff" opacity="0.07"/>',
      f'<path d="M{cx - 300} {cy - 20} A300 300 0 0 1 {cx - 120} {cy - 276}" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.18" stroke-linecap="round"/></g>')
    z(f'<path d="M{cx - 352} {cy - 8} A352 352 0 0 1 {cx - 200} {cy - 290}" stroke="#ffffff" stroke-width="5" fill="none" opacity="0.8" stroke-linecap="round"/>',
      f'<path d="M{cx + 240} {cy - 260} A352 352 0 0 1 {cx + 352} {cy - 8}" stroke="#cfefff" stroke-width="4" fill="none" opacity="0.5" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def aguja_vel(n="aguja_vel"):
    """Aguja roja: eje en (300, 30), punta en x≈592 (apunta a la derecha a 0°)."""
    z = Lz(n, 600, 60, **FRIO)
    z('<path d="M300 30 L594 30" stroke="#ff3d3d" stroke-width="16" opacity="0.18" stroke-linecap="round"/>',
      f'<path d="M248 24 L300 20 L592 28.5 C596 29 596 31 592 31.5 L300 40 L248 36 Z" fill="{z.lin((0, 20), (0, 40), [(0, "#ffb0a0"), (0.4, "#ff3d3d"), (1, "#8a0a0a")])}"/>',
      '<path d="M300 22 L588 29" stroke="#ffe0d8" stroke-width="2" opacity="0.8"/>',
      f'<circle cx="300" cy="30" r="24" fill="{z.rad((292, 22), 28, [(0, "#ff8a7a"), (0.6, "#d82a2a"), (1, "#5a0a0a")])}"/>',
      f'<circle cx="300" cy="30" r="12" fill="{z.rad((296, 26), 14, [(0, "#f4f8ff"), (1, "#5a6478")])}"/>',
      '<path d="M284 20 A18 18 0 0 1 302 13" stroke="#ffffff" stroke-width="3" fill="none" opacity="0.8" stroke-linecap="round"/>')
    z.guardar(textura=False)
    return _a(n)


# =========================================================================== MOTOR
def motor_bloque(n="motor_bloque"):
    """Motor de carreras: bloque de aluminio, tapas de levas con aletas, seis trompetas de admisión arriba, escapes a un lado,
    cárter abajo y una gota de aceite que se escapa (y≈535–635). Lienzo 800×640."""
    w, h = 800, 640
    z = Lz(n, w, h, **SOL)
    alu = z.lin((120, 120), (680, 440), [(0, "#e8ecf2"), (0.35, "#9aa2ae"), (0.75, "#5a626e"), (1, "#3a404a")])
    osc = z.lin((0, 430), (0, 530), [(0, "#4a505a"), (1, "#16181e")])
    # trompetas de admisión
    for i in range(6):
        x = 190 + i * 84
        z(f'<path d="M{x - 26} 150 L{x - 20} 74 C{x - 32} 70 {x - 34} 58 {x - 22} 56 L{x + 22} 56 C{x + 34} 58 {x + 32} 70 {x + 20} 74 L{x + 26} 150 Z" '
          f'fill="{z.lin((x - 30, 0), (x + 30, 0), [(0, "#f4f8ff"), (0.3, "#b8c0cc"), (0.7, "#5a626e"), (1, "#2a2e36")])}"/>',
          f'<ellipse cx="{x}" cy="58" rx="24" ry="7" fill="#0a0c10"/>',
          f'<path d="M{x - 18} 70 L{x - 14} 146" stroke="#ffffff" stroke-width="4" opacity="0.7" stroke-linecap="round"/>')
    # bloque
    z(f'<rect x="120" y="140" width="560" height="300" rx="28" fill="{alu}"/>')
    # tapa de levas con aletas
    z(f'<rect x="140" y="150" width="520" height="80" rx="18" fill="{z.lin((0, 150), (0, 230), [(0, "#ff8a5a"), (0.5, "#d8452e"), (1, "#7a1a10")])}"/>')
    for k in range(13):
        x = 168 + k * 38
        z(f'<path d="M{x} 162 L{x} 220" stroke="#5a120a" stroke-width="8" stroke-linecap="round" opacity="0.7"/>',
          f'<path d="M{x - 4} 162 L{x - 4} 218" stroke="#ffb090" stroke-width="2.5" opacity="0.6"/>')
    # costillas del bloque y tornillos
    for y in (270, 330, 390):
        z(f'<path d="M150 {y} L650 {y}" stroke="#2a2e36" stroke-width="10" stroke-linecap="round" opacity="0.8"/>',
          f'<path d="M150 {y - 7} L650 {y - 7}" stroke="#ffffff" stroke-width="3" opacity="0.4"/>')
    for x in range(160, 660, 70):
        for y in (250, 420):
            z(f'<circle cx="{x}" cy="{y}" r="7" fill="{z.rad((x - 2, y - 2), 8, [(0, "#ffffff"), (1, "#4a505a")])}"/>')
    # polea a la izquierda y escapes a la derecha
    z(f'<circle cx="120" cy="330" r="62" fill="{z.rad((104, 312), 70, [(0, "#5a606a"), (1, "#0e1014")])}"/>',
      '<circle cx="120" cy="330" r="62" fill="none" stroke="#16181e" stroke-width="10"/>',
      f'<circle cx="120" cy="330" r="20" fill="{z.rad((114, 324), 22, [(0, "#e8ecf2"), (1, "#4a505a")])}"/>',
      '<path d="M72 296 A60 60 0 0 1 114 270" stroke="#ffffff" stroke-width="4" fill="none" opacity="0.5"/>')
    for i in range(3):
        y = 260 + i * 46
        z(f'<path d="M660 {y} C720 {y} 740 {y + 30} 744 {y + 90}" stroke="{z.lin((660, y), (744, y + 90), [(0, "#ffe08a"), (0.4, "#c87a3a"), (1, "#5a3aa0")])}" stroke-width="26" fill="none" stroke-linecap="round"/>',
          f'<path d="M662 {y - 7} C716 {y - 7} 736 {y + 22} 740 {y + 70}" stroke="#ffffff" stroke-width="4" fill="none" opacity="0.6" stroke-linecap="round"/>')
    # cárter
    z(f'<path d="M160 436 L640 436 L620 520 C616 528 608 532 598 532 L202 532 C192 532 184 528 180 520 Z" fill="{osc}"/>',
      '<path d="M170 440 L630 440" stroke="#9aa2ae" stroke-width="3" opacity="0.7"/>',
      '<path d="M200 530 L600 530" stroke="#cfefff" stroke-width="3" opacity="0.35"/>')
    # luz principal / rim sobre el bloque
    z('<path d="M136 160 L136 420" stroke="#ffffff" stroke-width="6" opacity="0.6" stroke-linecap="round"/>',
      '<path d="M664 180 L664 420" stroke="#ffe8c8" stroke-width="4" opacity="0.4" stroke-linecap="round"/>')
    # gota de aceite
    gota = "M400 536 C428 572 442 592 442 608 C442 626 424 636 400 636 C376 636 358 626 358 608 C358 592 372 572 400 536 Z"
    z(f'<path d="{gota}" fill="{z.rad((386, 596), 50, [(0, "#ffd070"), (0.45, "#c88a20"), (1, "#5a3008")])}"/>',
      '<path d="M380 588 C376 600 376 612 384 620" stroke="#ffffff" stroke-width="5" fill="none" opacity="0.8" stroke-linecap="round"/>',
      '<circle cx="416" cy="614" r="4" fill="#ffffff" opacity="0.6"/>')
    z.guardar()
    return _a(n)


# =========================================================================== FONDOS
def bg_tunel(L, sem=2011):
    """Túnel de carretera recto en perspectiva central: punto de fuga (540, 960), salida brillante ±85×135 alrededor.
    Techo con dos filas de lámparas, paredes con azulejo, aceras y calzada con líneas. El coche va abajo (y≈1450) o boca abajo arriba (y≈640)."""
    w, h = L.w, L.h
    VX, VY = 540, 960
    A, B = 780, 1200
    s0 = 0.112
    r = random.Random(sem)

    def S(x, y, s):
        return (VX + x * s, VY + y * s)

    def quad(p, q, s1, s2):
        return [S(*p, s1), S(*q, s1), S(*q, s2), S(*p, s2)]

    def poly(pts):
        return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
    sec = [(-0.78 * A, B), (-0.78 * A, 0.92 * B), (-A, 0.92 * B), (-A, -0.45 * B), (-0.62 * A, -B),
           (0.62 * A, -B), (A, -0.45 * B), (A, 0.92 * B), (0.78 * A, 0.92 * B), (0.78 * A, B)]
    tipos = ["bordillo", "acera", "pared", "chaflan", "techo", "chaflan", "pared", "acera", "bordillo", "suelo"]
    cols = {"suelo": ("#121316", "#6a5a48"), "bordillo": ("#3a3c42", "#a8946e"), "acera": ("#2a2c32", "#8a7a60"),
            "pared": ("#2e3440", "#b8a27a"), "chaflan": ("#1e232c", "#9a8664"), "techo": ("#181c24", "#8a7a5e")}
    L.add(L.rect("#0a0c10"))
    caras = []
    for i, t in enumerate(tipos):
        p, q = sec[i], sec[(i + 1) % len(sec)]
        pts = quad(p, q, 1.0, s0)
        caras.append(poly(pts))
        mn = ((pts[0][0] + pts[1][0]) / 2, (pts[0][1] + pts[1][1]) / 2)
        mf = ((pts[2][0] + pts[3][0]) / 2, (pts[2][1] + pts[3][1]) / 2)
        c1, c2 = cols[t]
        g = L.lg((0, c1), (0.55, mix(c1, c2, 0.35)), (0.85, mix(c1, c2, 0.7)), (1, c2), x1=f"{mn[0]:.0f}", y1=f"{mn[1]:.0f}", x2=f"{mf[0]:.0f}", y2=f"{mf[1]:.0f}", units=True)
        L.add(f'<path d="{caras[-1]}" fill="{g}"/>')
    # textura de hormigón y asfalto
    L.add(L.textura(caras, sem, oscuro="#05060a", freq=0.05, fuerza=0.45))
    # anillos de juntas cada cierta profundidad (profundidad d = 1/s)
    ds = [1.0 + 0.42 * k for k in range(40) if 1.0 + 0.42 * k < 1 / s0]
    for d in ds:
        s = 1 / d
        L.add(f'<path d="{poly([S(x, y, s) for x, y in sec])}" fill="none" stroke="#000" stroke-width="{max(1.2, 6 * s):.1f}" opacity="0.35"/>')
    # azulejos claros en la parte baja de las paredes (franja con junta horizontal) y banda de color
    for lado in (-1, 1):
        y_top, y_bot = -0.05 * B, 0.92 * B
        pts = [S(lado * A, y_bot, 1), S(lado * A, y_top, 1), S(lado * A, y_top, s0), S(lado * A, y_bot, s0)]
        g = L.lg((0, "#5a6472"), (0.6, "#8a8f96"), (1, "#d8c8a0"), x1=f"{pts[0][0]:.0f}", y1="960", x2=f"{VX + lado * A * s0:.0f}", y2="960", units=True)
        L.add(f'<path d="{poly(pts)}" fill="{g}"/>')
        for k in range(1, 9):
            yy = y_top + (y_bot - y_top) * k / 9
            a, b = S(lado * A, yy, 1), S(lado * A, yy, s0)
            L.add(f'<path d="M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}" stroke="#2a2e36" stroke-width="2" opacity="0.5"/>')
        for d in [1.0 + 0.21 * k for k in range(80) if 1.0 + 0.21 * k < 1 / s0]:
            s = 1 / d
            a, b = S(lado * A, y_bot, s), S(lado * A, y_top, s)
            L.add(f'<path d="M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f}" stroke="#2a2e36" stroke-width="{max(0.8, 3 * s):.1f}" opacity="0.5"/>')
        # banda naranja sobre el azulejo
        pts = [S(lado * A, y_top, 1), S(lado * A, y_top - 0.06 * B, 1), S(lado * A, y_top - 0.06 * B, s0), S(lado * A, y_top, s0)]
        L.add(f'<path d="{poly(pts)}" fill="#e07a2a" opacity="0.85"/>')
        a, b = S(lado * A, y_top - 0.06 * B, 1), S(lado * A, y_top - 0.06 * B, s0)
        L.add(f'<path d="M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}" stroke="#ffd0a0" stroke-width="3" opacity="0.6"/>')
        # luces de emergencia verdes (sin letras) en la pared
        for d in (1.6, 2.9, 4.2, 5.5, 6.8):
            s = 1 / d
            x0, y0 = S(lado * A, -0.22 * B, s)
            L.add(L.brillo(x0, y0, 90 * s, 70 * s, "#5aff9a", 0.5),
                  f'<rect x="{x0 - 14 * s:.1f}" y="{y0 - 10 * s:.1f}" width="{28 * s:.1f}" height="{20 * s:.1f}" fill="#c8ffd8"/>')
    # líneas de la calzada
    def banda(x0, x1, d1, d2, col, op=0.9):
        s1, s2 = 1 / d1, 1 / d2
        return f'<path d="{poly([S(x0, B, s1), S(x1, B, s1), S(x1, B, s2), S(x0, B, s2)])}" fill="{col}" opacity="{op}"/>'
    for lado in (-1, 1):
        L.add(banda(lado * 0.66 * A - 16, lado * 0.66 * A + 16, 1.0, 1 / s0, "#e8e4d8", 0.8))
    d = 1.0
    while d < 1 / s0:
        L.add(banda(-14, 14, d, d + 0.28, "#f0ead8", 0.9))
        d += 0.62
    # dos filas de lámparas en el techo + resplandor + reflejo en el asfalto
    brillos, lamps, refl = [], [], []
    for lado in (-0.3, 0.3):
        d = 1.05
        while d < 1 / s0 - 0.2:
            s1, s2 = 1 / d, 1 / (d + 0.16)
            x0, x1 = lado * A - 40, lado * A + 40
            pts = [S(x0, -B, s1), S(x1, -B, s1), S(x1, -B, s2), S(x0, -B, s2)]
            lamps.append(f'<path d="{poly(pts)}" fill="#fff6dc"/>')
            cx, cy = S(lado * A, -B, (s1 + s2) / 2)
            brillos.append(L.brillo(cx, cy + 20 * s1, 230 * s1, 150 * s1, "#ffd890", 0.55))
            fx, fy = S(lado * A, B, (s1 + s2) / 2)
            refl.append(f'<ellipse cx="{fx:.1f}" cy="{fy:.1f}" rx="{50 * s1:.1f}" ry="{14 * s1:.1f}" fill="#ffd890" opacity="0.35"/>')
            d += 0.36
    L.add('<g filter="url(#blur8)">' + "".join(refl) + "</g>")
    L.add(*brillos, *lamps)
    # salida al fondo: luz de día brillante
    ex = poly([S(x, y, s0) for x, y in sec])
    L.add(f'<path d="{ex}" fill="{L.rgu(VX, VY + 20, 110, 150, (0, "#ffffff", 1), (0.5, "#fff2c8", 1), (1, "#ffc878", 1))}"/>')
    L.add(f'<path d="M{VX - 87:.0f} {VY + 40:.0f} L{VX + 87:.0f} {VY + 40:.0f} L{VX + 87:.0f} {VY + 135:.0f} L{VX - 87:.0f} {VY + 135:.0f} Z" fill="#c8a878" opacity="0.35"/>')
    L.add(L.luz(VX, VY, 520, 620, "#ffe8b0", 0.75), L.luz(VX, VY, 180, 220, "#ffffff", 0.9))
    # bruma de luz en el eje y viñeta
    L.add(L.oscuridad(VX, VY, 820, 1250, color="#05060a", op=0.85, medio=0.25))
    L.add(L.polvo(70, 140, 300, 940, 1600, "#ffe8c0", 2.2, 0.35, sem=sem))
    return {}


def bg_pista_noche(L, sem=2012):
    """Circuito urbano de noche: cielo morado, tres capas de rascacielos con ventanas, muro y valla, piano rojo/blanco en y≈1180–1228,
    línea blanca en y≈1240 y asfalto mojado hasta abajo (el coche rueda hacia y≈1630)."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#04030c"), (0.3, "#120a2e"), (0.52, "#2e1650"), (0.6, "#5a2a6a"), (0.64, "#2a1a3a"), (1, "#0a0a10"))))
    L.add(L.polvo(70, 0, 0, w, 600, "#ffffff", 1.5, 0.6, sem=sem))
    L.add(L.brillo(w * 0.5, 1050, w * 0.9, 260, "#ff5ad0", 0.25))
    # capas de edificios (lejos → cerca)
    # nubes bajas iluminadas por la ciudad
    for _ in range(6):
        x, y = r.uniform(-100, 1100), r.uniform(180, 520)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(200, 380):.0f}" ry="{r.uniform(30, 60):.0f}" fill="#7a3a8a" opacity="0.18" filter="url(#blur20)"/>')
    # rascacielos lejanos con antena y luz roja de aviso
    for x, hh, ww in ((120, 760, 70), (420, 880, 90), (760, 700, 80), (980, 820, 60)):
        L.add(f'<rect x="{x}" y="{1100 - hh}" width="{ww}" height="{hh}" fill="#2c2252"/>',
              f'<path d="M{x + ww / 2:.0f} {1100 - hh} L{x + ww / 2:.0f} {1100 - hh - 90}" stroke="#2c2252" stroke-width="5"/>',
              f'<circle cx="{x + ww / 2:.0f}" cy="{1100 - hh - 90}" r="5" fill="#ff4a3a"/>', L.brillo(x + ww / 2, 1100 - hh - 90, 30, 30, "#ff4a3a", 0.6),
              f'<rect x="{x}" y="{1100 - hh}" width="{ww * 0.3:.0f}" height="{hh}" fill="#ffffff" opacity="0.05"/>')
        for k in range(0, hh - 30, 26):
            L.add(f'<rect x="{x + 8}" y="{1100 - hh + 16 + k}" width="{ww - 16}" height="3" fill="#bfe0ff" opacity="{r.uniform(0.1, 0.35):.2f}"/>')
    L.add(_edif(L, r, 1100, 60, 130, 220, 520, "#2a2050", ["#ffd9a0", "#bfe0ff"], "#221a40", 0.08, 1.0, top="#ff8ad8"))
    L.add(L.bruma(1000, 240, "#a04aa0", 0.4))
    L.add(_edif(L, r, 1110, 90, 180, 200, 460, "#16122c", ["#ffd38a", "#ffe8b0", "#9fd4ff", "#ff9ad8"], "#120e22", 0.16, 1.5, top="#2ff3ff"))
    L.add(L.bruma(1060, 120, "#6a2a7a", 0.35))
    L.add(_edif(L, r, 1120, 170, 300, 120, 300, "#0a0816", ["#ffd38a", "#ffcf8a", "#bfe8ff"], "#07060e", 0.2, 2.2, top="#ff3df2"))
    # neones sueltos en fachadas
    for _ in range(7):
        x, y = r.uniform(40, 1040), r.uniform(500, 1000)
        c = r.choice(["#2ff3ff", "#ff3df2", "#ffe93d"])
        L.add(f'<rect x="{x:.0f}" y="{y:.0f}" width="{r.uniform(40, 110):.0f}" height="6" fill="{c}" opacity="0.9"/>', L.brillo(x + 40, y, 120, 40, c, 0.35))
    # torres de focos
    for x in (150, 560, 950):
        L.add(f'<rect x="{x - 5}" y="760" width="10" height="360" fill="#06050c"/>',
              f'<rect x="{x - 46}" y="740" width="92" height="30" rx="4" fill="#0e0c18"/>')
        for i in range(4):
            L.add(f'<rect x="{x - 40 + i * 21}" y="745" width="16" height="12" rx="2" fill="#fffbe8"/>')
        L.add(L.luz(x, 752, 260, 150, "#e8f0ff", 0.45),
              f'<path d="M{x - 40} 760 L{x + 40} 760 L{x + 260} 1300 L{x - 260} 1300 Z" fill="{L.lg((0, "#e8f0ff", 0.12), (1, "#e8f0ff", 0))}" style="mix-blend-mode:screen"/>')
    # muro de hormigón con valla
    L.add(f'<rect x="0" y="1060" width="{w}" height="60" fill="none"/>')
    for x in range(0, w + 40, 36):
        L.add(f'<path d="M{x} 1020 L{x + 36} 1100 M{x + 36} 1020 L{x} 1100" stroke="#8a8aa8" stroke-width="1.4" opacity="0.35"/>')
    for x in range(0, w + 80, 180):
        L.add(f'<rect x="{x}" y="1000" width="6" height="110" fill="#2a2a3a"/>')
    L.add(f'<path d="M0 1018 L{w} 1018" stroke="#5a5a7a" stroke-width="3" opacity="0.7"/>')
    L.add(f'<rect x="0" y="1100" width="{w}" height="80" fill="{L.lg((0, "#8a8aa0"), (0.15, "#5a5a70"), (1, "#22222e"))}"/>')
    for x in range(0, w, 120):
        L.add(f'<path d="M{x} 1100 L{x} 1180" stroke="#16161e" stroke-width="3" opacity="0.6"/>')
    L.add(L.textura([f"M0 1100 L{w} 1100 L{w} 1180 L0 1180 Z"], sem + 1, oscuro="#05050a", freq=0.05, fuerza=0.7))
    # asfalto
    asf = f"M0 1180 L{w} 1180 L{w} {h} L0 {h} Z"
    L.add(f'<path d="{asf}" fill="{L.lg((0, "#24242e"), (0.4, "#1a1a22"), (1, "#0c0c10"))}"/>')
    L.add(L.textura([asf], sem + 2, oscuro="#000000", claro="#6a6a7a", freq=0.06, fuerza=0.8))
    # reflejos mojados de la ciudad (estelas verticales desenfocadas)
    refl = []
    for _ in range(40):
        x = r.uniform(0, w)
        c = r.choice(["#ffd38a", "#2ff3ff", "#ff3df2", "#ffcf8a", "#e8f0ff"])
        refl.append(f'<rect x="{x:.0f}" y="1250" width="{r.uniform(4, 16):.0f}" height="{r.uniform(150, 520):.0f}" fill="{c}" opacity="{r.uniform(0.08, 0.25):.2f}"/>')
    L.add('<g filter="url(#blur8)">' + "".join(refl) + "</g>")
    # charcos de luz de los focos en el asfalto
    for x in (150, 560, 950):
        L.add(f'<ellipse cx="{x}" cy="1330" rx="160" ry="40" fill="#e8f0ff" opacity="0.12" filter="url(#blur20)"/>',
              f'<rect x="{x - 8}" y="1260" width="16" height="300" fill="#e8f0ff" opacity="0.12" filter="url(#blur8)"/>')
    # goma de la trazada y piano
    L.add(f'<rect x="0" y="1560" width="{w}" height="120" fill="{L.lg((0, "#000", 0), (0.5, "#000", 0.35), (1, "#000", 0))}"/>')
    for i in range(16):
        x = i * 80 - 20
        L.add(f'<path d="M{x} 1182 L{x + 40} 1182 L{x + 34} 1228 L{x - 6} 1228 Z" fill="{L.lg((0, "#ff6a5a"), (1, "#a81a14"))}"/>',
              f'<path d="M{x + 40} 1182 L{x + 80} 1182 L{x + 74} 1228 L{x + 34} 1228 Z" fill="{L.lg((0, "#ffffff"), (1, "#a8a8b4"))}"/>')
    L.add(f'<path d="M0 1182 L{w} 1182" stroke="#ffffff" stroke-width="3" opacity="0.6"/>',
          f'<rect x="0" y="1228" width="{w}" height="6" fill="#000" opacity="0.5"/>',
          f'<rect x="0" y="1236" width="{w}" height="12" fill="#e8e8f0"/>',
          f'<rect x="0" y="1852" width="{w}" height="14" fill="#d8d8e0" opacity="0.9"/>')
    L.add(L.bruma(1180, 60, "#ff9ad8", 0.18))
    L.add(L.oscuridad(w / 2, 1150, w * 1.0, h * 0.75, color="#05030c", op=0.65, medio=0.15))
    return {}


def _edif(L, r, y_base, n_min, n_max, alto_min, alto_max, col, ven_on, ven_off, prob, escala, top=None):
    """Como IE._edificios, con borde de neón en la azotea y un leve degradado lateral (volumen)."""
    out = [IE._edificios(L, r, y_base, n_min, n_max, alto_min, alto_max, col, ven_on, ven_off, prob, escala, top_luz=top)]
    if top:
        out.append(L.brillo(r.uniform(100, 980), y_base - alto_max * 0.6, 220, 80, top, 0.12))
    return "".join(out)


def curva_arriba(L, sem=2013):
    """Circuito visto desde arriba: horquilla (eje M300 2000 L300 1000 C300 650 780 650 780 1000 L780 2000, ancho 300) sobre hierba,
    pianos rojo/blanco, grava y barrera de neumáticos por fuera, árboles con sombra. El coche sube por x≈278 y baja por x≈802."""
    w, h = L.w, L.h
    r = random.Random(sem)
    eje = "M300 2100 L300 1000 C300 650 780 650 780 1000 L780 2100"
    L.add(L.rect(L.lg((0, "#3a7a34"), (1, "#22522a"))))
    # franjas de corte en la hierba
    for k in range(-4, 14):
        L.add(f'<rect x="{k * 180}" y="-400" width="90" height="2800" fill="#ffffff" opacity="0.04" transform="rotate(-24 540 960)"/>')
    L.add(L.textura([f"M0 0 L{w} 0 L{w} {h} L0 {h} Z"], sem, oscuro="#0a2a0a", freq=0.025, fuerza=0.7))
    # grava y barrera de neumáticos por fuera de la horquilla
    gsh = "M-100 -100 L1180 -100 L1180 1080 C1060 1180 960 1300 930 1360 L930 1000 L150 1000 L150 1360 C120 1300 20 1180 -100 1080 Z"
    mg = L.id("mg")
    L.defs.append(f'<mask id="{mg}" maskUnits="userSpaceOnUse" x="-200" y="-200" width="1480" height="2320"><path d="{gsh}" fill="#fff"/><rect x="440" y="600" width="200" height="1400" fill="#000"/></mask>')
    cg = f"url(#{mg})"
    L.add(f'<g mask="{cg}"><path d="{eje}" stroke="#c8b48a" stroke-width="760" fill="none" stroke-linecap="round"/>'
          f'<path d="{eje}" stroke="#a8946a" stroke-width="760" fill="none" opacity="0.5" stroke-dasharray="3 9"/></g>')
    L.add(L.textura([f"M0 0 L{w} 0 L{w} 1120 L0 1120 Z"], sem + 3, oscuro="#5a4a30", freq=0.12, fuerza=0.35, oct=2).replace("<g ", f'<g mask="{cg}" ><g ', 1) + "</g>")
    # neumáticos: semielipse exterior
    neus = []
    for k in range(70):
        t = math.pi + k * math.pi / 69
        for fila, (rx, ry) in enumerate(((636, 650), (608, 622))):
            x, y = 540 + rx * math.cos(t), 1060 + ry * math.sin(t)
            if -30 < x < w + 30 and y < 1040:
                neus.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="15" fill="#1a1a1e"/><circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="#050506"/>'
                            f'<path d="M{x - 11:.0f} {y - 4:.0f} A12 12 0 0 1 {x - 2:.0f} {y - 12:.0f}" stroke="#7a7a86" stroke-width="2.5" fill="none"/>')
    L.add('<g transform="translate(6 7)" opacity="0.35">' + "".join(f'<circle cx="{540 + 640 * math.cos(math.pi + k * math.pi / 69):.0f}" cy="{1060 + 650 * math.sin(math.pi + k * math.pi / 69):.0f}" r="22" fill="#000"/>' for k in range(70)) + "</g>")
    L.add("".join(neus))
    # pianos, líneas blancas y asfalto (con textura por máscara)
    L.add(f'<path d="{eje}" stroke="#d8261e" stroke-width="350" fill="none"/>',
          f'<path d="{eje}" stroke="#f4f4f4" stroke-width="350" fill="none" stroke-dasharray="44 44"/>',
          f'<path d="{eje}" stroke="#000" stroke-width="350" fill="none" opacity="0.12"/>',
          f'<path d="{eje}" stroke="#f0f0f0" stroke-width="314" fill="none"/>',
          f'<path d="{eje}" stroke="#2a2a32" stroke-width="300" fill="none"/>')
    mid = L.id("m")
    L.defs.append(f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="-200" y="-200" width="1480" height="2320"><path d="{eje}" stroke="#fff" stroke-width="300" fill="none"/></mask>')
    f_ = L.ruido("#000000", sem + 5, freq=0.09, contraste=2.0, corte=0.7, oct=3)
    f2 = L.ruido("#9a9aa8", sem + 6, freq=0.4, contraste=3.0, corte=1.6, oct=1)
    L.add(f'<g mask="url(#{mid})"><rect width="{w}" height="{h}" filter="{f_}" opacity="0.6"/><rect width="{w}" height="{h}" filter="{f2}" opacity="0.5"/>'
          f'<path d="{eje}" stroke="#3a3a44" stroke-width="300" fill="none" opacity="0.0"/></g>')
    # goma de la trazada (por donde pasa el coche) y marcas de frenada
    tra = suave([(278, 2100), (278, 1500), (278, 1004), (400, 760), (540, 720), (680, 760), (802, 1004), (802, 1500), (802, 2100)], cerrado=False)
    L.add(f'<path d="{tra}" stroke="#08080c" stroke-width="110" fill="none" opacity="0.35" filter="url(#blur8)"/>')
    for dx in (-34, 34):
        L.add(f'<path d="M{278 + dx} 1240 L{278 + dx * 0.9} 1040" stroke="#050506" stroke-width="9" opacity="0.4" stroke-linecap="round"/>')
    # sombra suave del borde exterior (relieve del piano)
    L.add(f'<path d="{eje}" stroke="#000" stroke-width="356" fill="none" opacity="0.18" transform="translate(5 6)" style="mix-blend-mode:multiply"/>')
    # árboles (copas con luz arriba-izquierda y sombra abajo-derecha)
    arb = [(80, 300), (170, 150), (960, 220), (1010, 420), (40, 1460), (45, 1760), (1040, 1500), (1035, 1790), (900, 80), (300, 60), (620, 90)]
    for x, y in arb:
        R = r.uniform(55, 85)
        if x < 60 or x > 1020:
            R = 46
        L.add(f'<circle cx="{x + R * 0.35:.0f}" cy="{y + R * 0.45:.0f}" r="{R:.0f}" fill="#06200a" opacity="0.5"/>')
        for k in range(7):
            a = k / 7 * math.tau
            L.add(f'<circle cx="{x + math.cos(a) * R * 0.45:.0f}" cy="{y + math.sin(a) * R * 0.45:.0f}" r="{R * 0.55:.0f}" '
                  f'fill="{L.rgu(x - R * 0.4, y - R * 0.4, R * 1.4, R * 1.4, (0, "#9ad060", 1), (0.5, "#3a8a3a", 1), (1, "#164a1a", 1))}"/>')
    L.add(L.polvo(120, 0, 0, w, h, "#e8f0a0", 1.8, 0.35, sem=sem))
    L.add(L.oscuridad(w / 2, h * 0.5, w * 1.1, h * 0.75, color="#061206", op=0.5, medio=0.1))
    return {}


# =========================================================================== GENERAR
def generar(dirsvg):
    ilus.OUT = dirsvg
    f1("f1"); f1("f1_b", "#e8e8f0", "#7d3aff")
    perfil_ala("perfil_ala"); perfil_ala("perfil_aleron", invertido=True)
    avion(); velocimetro(); aguja_vel(); motor_bloque(); f1_arriba()
    for i, (fn, nombre) in enumerate(((bg_tunel, "bg_tunel"), (bg_pista_noche, "bg_pista_noche"), (curva_arriba, "curva_arriba"))):
        L = IE.Lienzo(nombre, 1080, 1920, 2020 + i * 7)
        fn(L)
        L.guardar(dirsvg, nombre)
        _a(nombre)
    ilus.OUT = dirsvg
    return list(NOMBRES)


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
