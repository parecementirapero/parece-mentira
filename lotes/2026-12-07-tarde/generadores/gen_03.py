"""03 · Antes del despertador te despertaba una persona (el «knocker-up» de la Revolución Industrial) — método denso,
estilo del vídeo largo. Lote 2026-12-07-tarde (Agente 20:00 (Jorge)). Personas inventadas con ropa de época; Mary Smith es
un dibujo propio sin parecido con la foto de 1931.
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import math, os, random, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1207t as C  # noqa: E402
from comun_1207t import *  # noqa: E402,F401,F403
import ilus_1207t  # noqa: E402

SVG = ilus_1207t.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NOCHE = ["#0a1030", "#14141c"]
ALBA = ["#2a2a4a", "#24201e"]
CASA = ["#2a1a10", "#0a0604"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SC = SUELO["bg_calle_victoriana"]
SF = SUELO["bg_fabrica"]


def golpea(x, y, ancho, d, t0=0.0, cada=0.32, ang0=-8, ang1=4, z=0.7, palo="palo"):
    """Palo largo (vertical, punta arriba en (x, y)) que da toques en el cristal: se echa atrás y golpea cada `cada` s."""
    h = ancho * 1400 / 80
    cx, cy = x, y + h / 2 - 20
    ks, t = [{"t": 0, "rot": ang0, "x": cx, "y": cy}], t0
    while t < d:
        ks += [{"t": round(t, 3), "rot": ang0, "ease": "suave"}, {"t": round(t + cada * 0.45, 3), "rot": ang1, "ease": "entrada"}]
        t += cada
    return OB(palo, cx, cy, ancho, z=z, keys=ks)


def toques(t0, d, cada=0.32, db=-14):
    return [(round(t0 + 0.45 * cada + k * cada, 3), "golpe" if k % 2 == 0 else "tic", db) for k in range(int((d - t0) / cada)) if t0 + k * cada < d - 0.1]


def calle(*els, alba=False):
    """Calle de madrugada con bruma que flota y vaho de la farola; `alba` = la misma calle con el cielo ya rosa (tramo de Mary Smith)."""
    return [BG("bg_calle_victoriana_alba" if alba else "bg_calle_victoriana"), polvo("#c8d0f0" if not alba else "#ffe0c0", 26, (0, 300, 1080, 1500), sem=7),
            brillo(540, 1500, 700, "#6a78b0" if not alba else "#ffb080", 0.18, 0.08), *els]


def farola(x=930, z=0.4):
    return [PZ("farola", x, SC + 30, 900, z=z), brillo(x + 50, SC - 840, 140, "#ffd890", 0.55, z + 0.01, pulso=[0.08, 1.4])]


@v.plano(0, "gancho: un palo largo golpea una ventana enorme de noche y dentro se enciende la luz")
def _(d):
    t_luz = min(1.6, d * 0.75)
    return P(NOCHE, [*calle(), OB("ventana_vic", 540, 1050, 1250, z=0.4, keys=arranque(540, 1050, d, "abajo", 120, 10)),
                     OB("ventana_vic_luz", 540, 1050, 1250, z=0.41, keys=arranque(540, 1050, d, "abajo", 120, 10) + [{"t": 0, "op": 0}, {"t": t_luz, "op": 0}, {"t": t_luz + 0.15, "op": 1}]),
                     golpea(560, 760, 80, d, 0.0, 0.3, ang0=16, ang1=20), brillo(470, 700, 90, "#ffffff", 0.8, 0.72, keys=[{"t": 0, "op": 0}] + [k for i in range(int(t_luz / 0.3) + 1) for k in ({"t": round(0.135 + i * 0.3, 3), "op": 0.9}, {"t": round(0.235 + i * 0.3, 3), "op": 0})])],
             cam(1.0, 1.05, (540, 1000)), vineta=0.4, sfx=[(0.0, "whoosh", -16)] + toques(0.0, t_luz, 0.3, -12) + [(t_luz, "brillo", -16)])


@v.plano(4, "te despertaba una persona: en la calle, un hombre con gorra levanta el palo hacia la ventana de arriba")
def _(d):
    return P(NOCHE, calle(*flip(["llamador_a", "llamador_b"], d, 3.3, base=lambda n: PZ(n, 380, SC + 20, 1250, z=0.55, keys=[{"t": 0, "x": 360}, {"t": d, "x": 390, "ease": "suave"}])),
                          *farola(960)),
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "UNA PERSONA", "#141414", "#ffd23fe6", 110, y=560)], sfx=toques(0.1, d, 0.3, -18))


@v.plano(8, "Gran Bretaña e Irlanda, Revolución Industrial: chimeneas de fábrica humeando al amanecer")
def _(d):
    return P(ALBA, [BG("bg_fabrica", ancho=1200), polvo("#d0c0c8", 30, (0, 200, 1080, 900), sem=9), brillo(540, 1150, 600, "#ffd27a", 0.25, 0.1, pulso=[0.1, 1.6])],
             cam(1.0, 1.06, (540, 900)), "corte", hud=[contexto(0.1, d - 0.05, "GRAN BRETAÑA · IRLANDA"), cap(0.6, d - 0.05, "REVOLUCIÓN INDUSTRIAL", "#141414", "#ffd23fe6", 80, y=620)],
             sfx=[(0.1, "rumor", -18)])


@v.plano(17, "los obreros tenían que llegar a la fábrica a su hora: obreros andando hacia la puerta de la fábrica")
def _(d):
    els = [BG("bg_fabrica"), polvo("#d0c0c8", 30, (0, 200, 1080, 900), sem=9)]
    for i, (x0, s) in enumerate(((-80, 1.0), (-260, 0.9), (1160, 0.95))):
        x1 = 540 + (x0 - 540) * 0.25
        els.append(PZ("obrero_pie", x0, SF + 40, 560 * s, z=0.5 + i * 0.01, keys=[{"t": 0, "x": x0}, {"t": d, "x": x1, "ease": "lineal"}] + [{"t": round(k * 0.25, 3), "rot": 2 if k % 2 else -2} for k in range(int(d / 0.25) + 2)]))
    return P(ALBA, els, cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "A SU HORA", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.2, "golpe", -24), (0.6, "golpe", -24)])


@v.plano(28, "pero los despertadores eran caros: un despertador antiguo con una etiqueta de precio que se balancea")
def _(d):
    return P(CASA, [BG("bg_dormitorio"), polvo("#ffe6c0", 22, (0, 400, 1080, 1500), sem=5), brillo(820, 700, 400, "#ffb070", 0.2, 0.08), OB("despertador_a", 480, 1100, 480, z=0.5, keys=aparece(0.05, 0.35)),
                    OB("etiqueta", 760, 900, 300, z=0.55, keys=aparece(0.3, 0.3) + [{"t": 0.3, "rot": -12}, {"t": 0.8, "rot": 8, "ease": "suave"}, {"t": d, "rot": -4, "ease": "suave"}]),
                    OB("monedas_oro", 760, 1280, 300, z=0.55, keys=aparece(0.6, 0.35))],
             cam(1.0, 1.05, (560, 1050)), "corte", hud=[cap(0.3, d - 0.05, "CAROS", "#ffffff", "#ff3d3de6", 130, y=560)], sfx=[(0.3, "pop", -18), (0.6, "ding", -18)])


@v.plano(33, "y poco fiables: el despertador tiembla, suena un instante y se para; la aguja se queda quieta")
def _(d):
    t1 = min(0.6, d * 0.4)
    return P(CASA, [BG("bg_dormitorio"), polvo("#ffe6c0", 22, (0, 400, 1080, 1500), sem=5), brillo(820, 700, 400, "#ffb070", 0.2, 0.08), *suena(540, 1100, 520, d, t1=t1)],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "POCO FIABLES", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.05, "tictac", -20, {"dur": 0.5}), (t1, "zap", -16)])


@v.plano(36, "así que se pagaba a alguien: unas monedas pasan de una mano a otra (caen sobre la mesa)")
def _(d):
    return P(CASA, [BG("bg_dormitorio"), polvo("#ffe6c0", 22, (0, 400, 1080, 1500), sem=5), brillo(820, 700, 400, "#ffb070", 0.2, 0.08), OB("penique", 400, 1150, 240, z=0.5, keys=cae(0.0, min(0.5, d * 0.35), 600, 1150)),
                    OB("penique", 640, 1180, 240, z=0.51, keys=cae(0.2, min(0.7, d * 0.5), 600, 1180)), OB("penique", 520, 1250, 240, z=0.52, keys=cae(0.35, min(0.85, d * 0.6), 600, 1250))],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "SE PAGABA", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.3, "ding", -18), (0.5, "ding", -20), (0.65, "ding", -20)])


@v.plano(42, "para que te despertara: el obrero dormido con su gorro de dormir")
def _(d):
    return P(CASA, [BG("bg_dormitorio"), polvo("#ffe6c0", 22, (0, 400, 1080, 1500), sem=5), brillo(820, 700, 400, "#ffb070", 0.2, 0.08), OB("obr_duerme", 540, 1250, 1000, z=0.5, keys=[{"t": 0, "y": 1270}, {"t": d, "y": 1240, "ease": "suave"}]),
                    OB("zzz", 820, 760, 260, z=0.6, keys=[{"t": 0, "y": 800, "op": 0}, {"t": 0.3, "op": 1}, {"t": d, "y": 700, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1100)), "corte", sfx=[(0.2, "roce", -22)])


@v.plano(46, "un despertador humano: el hombre del palo, de cuerpo entero, se planta con el palo al hombro")
def _(d):
    return P(NOCHE, calle(*farola(160), PZ("llamador_camina_b", 600, SC + 20, 800, z=0.55, keys=aparece(0.05, 0.4) + [{"t": 0.45, "x": 600}, {"t": d, "x": 640, "ease": "suave"}])),
             cam(1.0, 1.05, (560, 1100)), "corte", hud=[cap(0.1, d - 0.05, "DESPERTADOR HUMANO", "#141414", "#ffd23fe6", 84, y=560)], sfx=[(0.1, "golpe", -16)])


@v.plano(49, "¿y cómo lo hacía?: la ventana oscura, quieta, con una interrogación")
def _(d):
    return P(NOCHE, [*calle(), OB("ventana_vic", 540, 1050, 860, z=0.45, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "¿CÓMO?", "#ffffff", "#ff3df2e6", 130, y=560)], sfx=[(0.1, "senal", -18)])


@v.plano(53, "iba de casa en casa de madrugada: anda por la calle con el palo al hombro, bajo la farola")
def _(d):
    paso = flip(["llamador_camina_a", "llamador_camina_b"], d, 3.0, base=lambda n: PZ(n, 200, SC + 20, 600, z=0.55, keys=[{"t": 0, "x": 80}, {"t": d, "x": 720, "ease": "lineal"}]))
    return P(NOCHE, calle(*farola(900, 0.45), *paso), cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[cap(0.05, d - 0.05, "DE MADRUGADA", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(0.2, "golpe", -26), (0.55, "golpe", -26), (0.9, "golpe", -26)])


@v.plano(60, "y golpeaba las ventanas: el palo da toques en el cristal de cerca")
def _(d):
    return P(NOCHE, [*calle(), OB("ventana_vic", 600, 1000, 1100, z=0.45), golpea(420, 620, 70, d, 0.0, 0.28)],
             cam(1.1, 1.15, (500, 900)), "corte", hud=[cap(0.15, d - 0.05, "TOC TOC", "#141414", "#ffd23fe6", 130, y=560)], sfx=toques(0.0, d, 0.28, -12))


@v.plano(64, "con un palo largo, a veces de bambú: el palo de madera y el de bambú, uno al lado del otro")
def _(d):
    t = min(1.0, d * 0.5)
    return P(NOCHE, calle(OB("palo", 400, 1000, 60, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0, "rot": -6}]),
                          OB("bambu", 680, 1000, 60, z=0.5, keys=aparece(t, 0.35) + [{"t": 0, "rot": 6}])),
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "PALO LARGO", "#141414", "#ffd23fe6", 110, y=560),
                                                       cap(t, d - 0.05, "BAMBÚ", "#141414", "#5dff8ae6", 100, y=1150)], sfx=[(0.05, "whoosh", -18), (t, "pop", -18)])


@v.plano(72, "algunos no se iban hasta ver que te habías levantado: la luz se enciende y el obrero se asoma despierto")
def _(d):
    t = min(1.0, d * 0.4)
    return P(NOCHE, [*calle(), OB("ventana_vic", 540, 1000, 900, z=0.4),
                     OB("ventana_vic_luz", 540, 1000, 900, z=0.41, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.15, "op": 1}]),
                     OB("obr_despierto", 540, 1120, 560, z=0.45, keys=[{"t": 0, "op": 0, "y": 1300}, {"t": t + 0.1, "op": 0}, {"t": t + 0.2, "op": 1}, {"t": t + 0.6, "y": 1120, "ease": "salida"}]),
                     OB("ventana_vic", 540, 1000, 900, z=0.46, keys=[{"t": 0, "op": 0}]),
                     golpea(220, 520, 50, d, 0.0, 0.3, z=0.6)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(t + 0.3, d - 0.05, "¡LEVANTADO!", "#141414", "#5dff8ae6", 110, y=560)],
             sfx=toques(0.0, t, 0.3, -16) + [(t, "brillo", -16)])


@v.plano(82, "cobraban unos pocos peniques a la semana: unas monedas de cobre caen y se apilan")
def _(d):
    els = calle()
    for i in range(4):
        t0 = 0.05 + i * 0.18
        els.append(OB("penique", 540 + (i % 2) * 20 - 10, 1250 - i * 40, 300, z=0.5 + i * 0.01, keys=cae(t0, t0 + 0.4, 700, 1250 - i * 40) + [{"t": 0, "ey": 0.45}]))
    return P(NOCHE, els, cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "PENIQUES", "#141414", "#ffd23fe6", 90, y=600)],
             sfx=[(0.3 + i * 0.18, "ding", -20) for i in range(4)])


@v.plano(89, "¿la más famosa?: un foco ilumina a una mujer mayor con sombrero")
def _(d):
    return P(["#1a1a2a", "#06060e"], [*calle(alba=True), brillo(540, 1150, 480, "#ffe8b0", 0.5, 0.3), OB("mary_cara", 540, 1250, 900, z=0.5, keys=aparece(0.1, 0.4))],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.05, d - 0.05, "LA MÁS FAMOSA", "#ffffff", "#ff3df2e6", 100, y=560)], sfx=[(0.1, "brillo", -18)])


@v.plano(92, "fue Mary Smith, en el este de Londres: su retrato (dibujo propio) y la etiqueta del lugar")
def _(d):
    return P(["#1a1a2a", "#06060e"], [*calle(alba=True), OB("mary_cara", 540, 1250, 900, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "MARY SMITH", "#141414", "#ffd23fe6", 120, y=560), contexto(0.7, d - 0.05, "ESTE DE LONDRES")],
             sfx=[(0.15, "pop", -18)])


@v.plano(100, "ella no usaba palo: el palo cae y se tacha")
def _(d):
    return P(NOCHE, calle(OB("palo", 540, 1000, 60, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": min(0.6, d * 0.5), "rot": 60, "ease": "entrada"}])) + tacha(540, 1000, min(0.5, d * 0.4), 160),
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "SIN PALO", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(0.5, "zap", -16)])


def disparo(d, t0, x0, y0, x1, y1, n=3, cada=0.35):
    """Guisantes que salen del tubo y vuelan hasta el cristal (rebotan un poco)."""
    out = []
    for k in range(n):
        t = t0 + k * cada
        if t > d - 0.2:
            break
        out.append(OB("guisante", x0, y0, 90, z=0.62, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1, "x": x0, "y": y0}, {"t": t + 0.28, "x": x1, "y": y1, "ease": "lineal"},
                                                          {"t": t + 0.5, "x": x1 - 60, "y": y1 + 120, "op": 0, "ease": "salida"}]))
    return out


@v.plano(104, "disparaba guisantes secos a las ventanas con un tubo: Mary sopla y los guisantes salen volando")
def _(d):
    return P(["#1a1a2a", "#06060e"], [*calle(alba=True), OB("mary_sopla", 420, 1250, 900, z=0.5, keys=[{"t": 0, "y": 1270}, {"t": d, "y": 1250, "ease": "suave"}]),
                                      *disparo(d, 0.2, 820, 1000, 1100, 700, 5, 0.32)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "GUISANTES", "#141414", "#5dff8ae6", 100, y=560)],
             sfx=[(0.2 + k * 0.32, "pop", -18) for k in range(5)])


@v.plano(108, "a las ventanas: los guisantes rebotan en el cristal oscuro, tic tic")
def _(d):
    return P(NOCHE, [*calle(), OB("ventana_vic", 540, 1000, 1000, z=0.45), *disparo(d, 0.0, -40, 1500, 560, 880, 4, 0.3)],
             cam(1.0, 1.05, (540, 1000)), "corte", sfx=[(0.28 + k * 0.3, "tic", -14) for k in range(4)])


@v.plano(110, "con un tubo: primer plano del tubo largo de Mary")
def _(d):
    return P(["#1a1a2a", "#06060e"], [*calle(alba=True), OB("mary_sopla", 300, 1350, 1300, z=0.5, keys=[{"t": 0, "x": 320}, {"t": d, "x": 290, "ease": "suave"}]),
                                      *disparo(d, 0.1, 900, 940, 1200, 700, 2, 0.4)],
             cam(1.0, 1.05, (600, 1100)), "corte", hud=[cap(0.05, d - 0.05, "UN TUBO", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(113, "por seis peniques a la semana: seis monedas en fila que se encienden una a una")
def _(d):
    els = calle(alba=True)
    for i in range(6):
        x = 190 + (i % 3) * 350
        y = 980 + (i // 3) * 260
        t = 0.1 + i * 0.12
        els.append(OB("penique", x, y, 220, z=0.5 + i * 0.01, keys=aparece(t, 0.3)))
    return P(NOCHE, els, cam(1.0, 1.04, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 6, max(0.6, 0.1 + 6 * 0.12), " PENIQUES", miles=False, tam=110, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1 + i * 0.12, "ding", -22) for i in range(6)])


@v.plano(119, "con los despertadores baratos: una estantería se llena de despertadores")
def _(d):
    els = [BG("bg_dormitorio"), polvo("#ffe6c0", 22, (0, 400, 1080, 1500), sem=5), brillo(820, 700, 400, "#ffb070", 0.2, 0.08), OB("estante", 540, 1100, 1000, z=0.4)]
    w, h = dim("despertador_a")
    for i in range(6):
        x = 230 + (i % 3) * 310
        balda = 1100 - 380 + (330 if i < 3 else 700)
        t = 0.05 + i * 0.12
        els.append(OB("despertador_a", x, balda - 240 * h / w / 2 + 6, 240, z=0.5 + i * 0.01, keys=aparece(t, 0.3)))
    return P(CASA, els, cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.1, d - 0.05, "BARATOS", "#141414", "#5dff8ae6", 130, y=560)],
             sfx=[(0.05 + i * 0.12, "pop", -22) for i in range(6)])


@v.plano(123, "el oficio fue desapareciendo: el hombre del palo se aleja por la calle y se desvanece")
def _(d):
    paso = [PZ("llamador_camina_a", 560, SC + 20, 560, z=0.55, keys=[{"t": 0, "x": 560, "op": 1, "escala": 1.0}, {"t": d * 0.7, "op": 1},
                                                                    {"t": d, "x": 860, "op": 0.0, "escala": 0.8, "ease": "suave"}] + [{"t": round(k * 0.3, 3), "rot": 1.5 if k % 2 else -1.5} for k in range(int(d / 0.3) + 2)])]
    return P(NOCHE, calle(*farola(200, 0.45), *paso), cam(1.0, 1.04, (600, 1100)), "corte",
             hud=[cap(0.3, d - 0.05, "DESAPARECE", "#ffffff", "#ff3df2e6", 120, y=560)], sfx=[(0.3, "whoosh", -22)])


@v.plano(127, "aunque en algunos rincones de Inglaterra: la calle de ladrillo de cerca, con humo de las chimeneas")
def _(d):
    return P(NOCHE, calle(*farola(860, 0.45), brillo(180, 790, 170, "#ffc870", 0.7, 0.3, keys=[{"t": 0, "op": 0}, {"t": 0.4, "op": 0}, {"t": 0.55, "op": 0.8}]),
                          PZ("llamador_camina_a", 120, SC + 20, 520, z=0.5, keys=[{"t": 0, "x": 60}, {"t": d, "x": 420, "ease": "lineal"}])), cam(1.15, 1.25, (300, 1000)), "corte", hud=[contexto(0.1, d - 0.05, "INGLATERRA")], sfx=[(0.1, "rumor", -22)])


@v.plano(133, "duró hasta los años setenta: los años corren hasta 1970 sobre la ventana con luz")
def _(d):
    return P(NOCHE, [*calle(), OB("ventana_vic_luz", 540, 1050, 860, z=0.45, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05, "ease": "suave"}]),
                     golpea(380, 700, 50, d, 0.2, 0.4, z=0.55)],
             cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 1850, 1970, max(0.6, d * 0.6), "", miles=False, tam=150, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.1, "subida", -18)] + toques(0.2, d, 0.4, -20))


@v.plano(138, "¿tú habrías pagado por esto? (bucle): el palo vuelve a golpear la ventana enorme de noche")
def _(d):
    return P(NOCHE, [*calle(), OB("ventana_vic", 540, 1000, 1000, z=0.4, keys=[{"t": 0, "escala": 0.95}, {"t": d, "escala": 1.02, "ease": "suave"}]),
                     golpea(400, 640, 60, d, 0.1, 0.3), OB("penique", 820, 1350, 200, z=0.6, keys=aparece(0.3, 0.3) + [{"t": 0.3, "rot": 0}, {"t": d, "rot": 40}])],
             cam(1.0, 1.08, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "¿PAGARÍAS?", "#141414", "#ff3df2e6", 120, y=560)], sfx=toques(0.1, d, 0.3, -14))


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.2, 1.35, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(85, "micro: peniques")(micro(NOCHE, lambda d: [*calle(), OB("penique", 540, 1100, 700, z=0.5, keys=[{"t": 0, "rot": -10}, {"t": d, "rot": 20}])], None, sfx="ding", foco=(540, 1100)))

golpes(v, n=9, deja=1.0, maximo=0.7)
partir(v)
v.construir("2026-12-07-tarde-03-despertador-humano", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1703, "db": -13},
            claves=["despertador", "persona", "Bretaña", "Irlanda", "Revolución", "Industrial", "obreros", "fábrica", "hora", "caros", "fiables",
                    "pagaba", "humano", "casa", "madrugada", "golpeaba", "ventanas", "palo", "bambú", "levantado", "peniques", "semana",
                    "famosa", "Mary", "Smith", "Londres", "guisantes", "tubo", "seis", "baratos", "oficio", "Inglaterra", "setenta", "pagado"],
            ep_extra={"sfx_bajo_voz": True})
