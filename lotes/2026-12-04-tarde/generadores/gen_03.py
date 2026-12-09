"""03 · Nadie miraba este cuadro: la Gioconda se hizo famosa cuando la robaron (1911) — método denso, estilo del vídeo largo.
Lote 2026-12-04-tarde (Agente 20:00 (Jorge)). El cuadro es una versión propia, dibujada (`cuadro_dama`), no una copia.
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]   (sin voz: tiempos provisionales, 2,85 palabras/s)"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1204t as C  # noqa: E402
from comun_1204t import *  # noqa: E402,F401,F403
import ilus_1204t  # noqa: E402

SVG = ilus_1204t.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
SALA = ["#5a1a18", "#3a2410"]
NOCHE = ["#0a1430", "#060814"]
CALLE = ["#5a9ad8", "#5a4e3c"]
CUARTO = ["#3a2e24", "#0a0604"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SL = SUELO["bg_louvre"]
SB = SUELO["bg_buhardilla"]
SF = SUELO["bg_florencia"]
CX, CY = 540, 950          # el hueco del cuadro en la pared de la sala


def sala(*els, noche=False):
    return [BG("bg_louvre_noche" if noche else "bg_louvre"), *els, polvo("#fff4d0", 20, sem=5)]


def paso(x0, x1, d, y=0, amp=8, periodo=0.5):
    """Andar: avanza de x0 a x1 con un pequeño bote (en escala vertical, para no tocar la y de `PZ`)."""
    ks = [{"t": 0, "x": x0}, {"t": d, "x": x1, "ease": "lineal"}]
    if amp:
        t, s_ = 0.0, 1
        while t <= d:
            ks.append({"t": round(t, 3), "ey": 1.0 + (0.015 if s_ > 0 else 0), "ease": "suave"})
            t += periodo / 2
            s_ = -s_
    return ks


def visitantes(d, quietos=False, y=None):
    """Tres visitantes de 1911 que pasan de largo por delante de la pared (o se quedan quietos mirando)."""
    y = y or SL
    gente = [("visit_1", 160, 420), ("visit_3", 880, 440), ("visit_2", 600, 400)]
    out = []
    for i, (n, x, alto) in enumerate(gente):
        dx = 0 if quietos else (160 if i % 2 == 0 else -160)
        hh = alto * dim(n)[1] / dim(n)[0] if False else alto
        out.append(PZ(n, x, y + 40, hh * 1.0, z=0.6 + i * 0.01, keys=paso(x, x + dx, d, y=0) if not quietos else []))
    return out


# ------------------------------------------------------------------ gancho
@v.plano(0, "gancho: el cuadro se suelta de la pared y viene hacia la cámara, girando un poco")
def _(d):
    return P(SALA, sala(OB("cuadro_dama", CX, CY, 420, z=0.5, keys=[{"t": 0, "escala": 0.9, "rot": 0, "y": CY}, {"t": 0.15, "escala": 1.0, "rot": -3},
                                                                       {"t": d, "escala": 1.75, "rot": 5, "y": CY + 40, "ease": "entrada"}]),
                        brillo(CX, CY, 360, "#fff0c0", 0.25, 0.45)),
             cam(1.05, 1.0, (CX, CY)), vineta=0.45, sfx=[(0.0, "whoosh", -14), (0.1, "roce", -16)])


@v.plano(4, "hasta que lo robaron: la pared vacía con los cuatro ganchos y el hombre de la bata que se va")
def _(d):
    return P(SALA, sala(OB("pared_ganchos", CX, CY, 440, z=0.4), *flip(["peru_camina_a", "peru_camina_b"], d, 4, base=lambda n: PZ(n, 300, SL + 30, 600, z=0.6, keys=paso(300, 620, d, amp=0)))),
             cam(1.0, 1.05, (CX, 1100)), "corte", hud=[cap(0.2, d - 0.05, "ROBADO", "#ffffff", "#ff3d3de6", 130, y=560)], sfx=[(0.1, "golpe", -16)])


@v.plano(8, "antes de mil novecientos once: la sala del museo y el cuadro pequeño en la pared; los años bajan")
def _(d):
    return P(SALA, sala(OB("cuadro_dama", CX, CY, 300, z=0.4, keys=late(0.6, 1, 0.05))), cam(1.0, 1.05, (CX, 1000)), "corte",
             hud=[contador(0.05, d - 0.05, 2026, 1911, max(0.6, d * 0.5), "", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.05, "subida", -20)])


@v.plano(13, "la Gioconda: los visitantes pasan de largo por delante del cuadro sin mirarlo")
def _(d):
    return P(SALA, sala(OB("cuadro_dama", CX, CY, 300, z=0.4), *visitantes(d)), cam(1.0, 1.04, (CX, 1050)), "corte",
             hud=[cap(0.3, d - 0.05, "GIOCONDA", "#141414", "#ffffffe6", 120, y=560)], sfx=[(0.2, "roce", -22)])


@v.plano(18, "ni el cuadro más famoso de su sala: otro cuadro de la pared se lleva el anillo y el nuestro se apaga")
def _(d):
    return P(SALA, sala(OB("cuadro_dama", CX, CY, 300, z=0.4, keys=[{"t": 0, "op": 1}, {"t": 0.5, "op": 0.45}]),
                        senala(915, 830, 0.3, d - 0.05, 170, ORO), brillo(915, 830, 200, "#fff0b0", 0.4, 0.45, pulso=[0.1, 0.8])),
             cam(1.0, 1.05, (700, 950)), "corte", hud=[cap(0.2, d - 0.03, "NI EL MÁS FAMOSO", "#141414", "#ffd23fe6", 96, y=560)], sfx=[(0.3, "ding", -18)])


@v.plano(25, "¿qué pasó?: primer plano de la cara del cuadro")
def _(d):
    return P(SALA, sala(OB("cuadro_dama", CX, CY, 420, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.06}])),
             cam(2.0, 2.2, (CX, CY - 60)), "corte", hud=[cap(0.05, d - 0.05, "¿QUÉ PASÓ?", "#ffffff", "#ff3df2e6", 110, y=560)], sfx=[(0.05, "tic", -18)])


# ------------------------------------------------------------------ el robo
@v.plano(27, "un lunes de agosto: la hoja del calendario cae y se ve la etiqueta de fecha")
def _(d):
    return P(SALA, sala(OB("calendario_hoja", CX, 1000, 520, z=0.55, keys=cae(0.0, min(0.6, d * 0.5), 600, 1000))), cam(1.0, 1.05, (CX, 1000)), "corte",
             hud=[cap(0.15, d - 0.05, "LUNES", "#141414", "#ffffffe6", 130, y=560), contexto(0.1, d - 0.03, "AGOSTO · 1911")], sfx=[(0.3, "golpe", -18)])


@v.plano(31, "un hombre que había pasado la noche: la sala a oscuras, con la luz de la luna, y un armario de servicio al fondo")
def _(d):
    return P(NOCHE, sala(PZ("armario", 760, SL + 10, 720, z=0.5, keys=[{"t": 0, "x": 780}, {"t": d, "x": 740}]), brillo(540, 400, 400, "#9ab8ff", 0.3, 0.3, pulso=[0.08, 2.0]), noche=True),
             cam(1.0, 1.06, (700, 1050)), "corte", hud=[cap(0.3, d - 0.05, "DE NOCHE", "#ffffff", "#2a3a8ae6", 110, y=560)], sfx=[(0.1, "tictac", -24)])


@v.plano(38, "escondido en un armario del Louvre: la puerta del armario se abre y dentro está él, asustado")
def _(d):
    return P(NOCHE, sala(PZ("armario", 540, SL + 10, 980, z=0.5, keys=[{"t": 0, "op": 1}, {"t": 0.3, "op": 0}]),
                         PZ("armario_abierto", 540, SL + 10, 980, z=0.51, keys=[{"t": 0, "op": 0}, {"t": 0.3, "op": 1}]), noche=True),
             cam(1.05, 1.15, (540, 1000)), "corte", hud=[cap(0.4, d - 0.05, "ESCONDIDO", "#ffffff", "#2a3a8ae6", 110, y=560)], sfx=[(0.3, "roce", -16)])


@v.plano(44, "salió vestido de trabajador: sale del armario con la bata blanca")
def _(d):
    return P(SALA, sala(PZ("armario_abierto0", 260, SL + 10, 700, z=0.45),
                        *flip(["peru_camina_a", "peru_camina_b"], d, 4, base=lambda n: PZ(n, 320, SL + 30, 640, z=0.6, keys=paso(320, 680, d, amp=0)))),
             cam(1.0, 1.05, (460, 1050)), "corte", hud=[cap(0.3, d - 0.05, "TRABAJADOR", "#141414", "#ffffffe6", 110, y=560)], sfx=[(0.2, "roce", -20)])


@v.plano(48, "la descolgó: estira el brazo y el cuadro se separa de la pared")
def _(d):
    return P(SALA, sala(OB("cuadro_dama", CX + 60, CY, 300, z=0.45, keys=[{"t": 0, "y": CY, "rot": 0}, {"t": min(0.6, d * 0.6), "y": CY - 40, "rot": -6, "ease": "salida"}]),
                        PZ("peru_pie", 330, SL + 30, 720, z=0.6)),
             cam(1.05, 1.12, (480, 1000)), "corte", sfx=[(0.2, "roce", -16)])


@v.plano(50, "y se la llevó debajo de la bata: se va andando con el bulto escondido")
def _(d):
    return P(SALA, sala(OB("pared_ganchos", CX, CY, 440, z=0.4), *flip(["peru_camina_a", "peru_camina_b"], d, 4, base=lambda n: PZ(n, 200, SL + 30, 700, z=0.6, keys=paso(200, 760, d, amp=0)))),
             cam(1.0, 1.05, (CX, 1100)), "corte", hud=[cap(0.15, d - 0.05, "BAJO LA BATA", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.1, "roce", -20)])


@v.plano(58, "pasó más de un día: el reloj corre y la luz de la sala cambia")
def _(d):
    return P(SALA, sala(*reloj(CX, 1000, 560, 7, 0, 11, 0, 0.0, d), brillo(CX, 600, 600, "#fff4d8", 0.25, 0.3, pulso=[0.15, 0.6])), cam(1.0, 1.05, (CX, 1000)), "corte",
             hud=[cap(0.1, d - 0.05, "+ DE 1 DÍA", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.05, "tictac", -18)])


@v.plano(63, "hasta que alguien preguntó dónde estaba: un guardia delante de la pared vacía")
def _(d):
    return P(SALA, sala(OB("pared_ganchos", CX, CY, 440, z=0.4), PZ("policia_pie", 260, SL + 40, 640, z=0.6, keys=late(0.3, 1, 0.03)),
                        flecha([[350, 900], [400, 930]], 0.3, 0.5, ORO, 10, z=0.62)),
             cam(1.0, 1.06, (500, 1050)), "corte", hud=[cap(0.4, d - 0.05, "¿DÓNDE ESTÁ?", "#ffffff", "#ff3d3de6", 110, y=560)], sfx=[(0.4, "senal", -18)])


@v.plano(69, "el museo cerró una semana: las puertas cerradas con cadena y candado")
def _(d):
    return P(CALLE, [BG("bg_paris"), PZ("puerta_cadena", 540, SUELO["bg_paris"] + 20, 1100, z=0.5, keys=aparece(0.0, 0.3)),
                     OB("calendario_hoja", 880, 760, 200, z=0.6, keys=late(0.6, 3, 0.08, 0.3))],
             cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 7, max(0.5, d * 0.4), " DÍAS CERRADO", miles=False, tam=96, color="#ffffff", capsula="#ff3d3de6", y=560)],
             sfx=[(0.1, "golpe", -14)])


@v.plano(74, "¿y al reabrir?: la cadena cae y las puertas se abren")
def _(d):
    return P(CALLE, [BG("bg_paris"), PZ("puerta_cadena", 540, SUELO["bg_paris"] + 20, 1100, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.08}]),
                     brillo(540, 1000, 300, "#fff4d0", 0.5, 0.55, keys=[{"t": 0, "op": 0}, {"t": d * 0.6, "op": 1}])],
             cam(1.1, 1.25, (540, 1000)), "corte", hud=[cap(0.05, d - 0.05, "REABRE", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(0.05, "ding", -16)])


@v.plano(77, "miles de personas: una cola de visitantes delante de la pared")
def _(d):
    els = [BG("bg_louvre")]
    gente = ["visit_1", "visit_2", "visit_3", "baron", "sep_pie", "galle_pie", "frances_0", "frances_1", "osb_pie"]
    for i in range(14):
        n = gente[i % len(gente)]
        fila = i // 7
        x = 80 + (i % 7) * 155 + fila * 70
        els.append(PZ(n, x, SL + 60 + fila * 160, 420 + fila * 140, z=0.55 + fila * 0.05, keys=[{"t": 0, "x": x + 60}, {"t": d, "x": x, "ease": "suave"}]))
    return P(SALA, els, cam(1.0, 1.04, (CX, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 1000, max(0.5, d * 0.45), " PERSONAS", tam=96, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "rumor", -20)])


@v.plano(83, "fueron a ver la pared vacía: el hueco con los ganchos, que late")
def _(d):
    return P(SALA, sala(OB("pared_ganchos", CX, CY, 500, z=0.45), senala(CX, CY, 0.1, d - 0.05, 300, ROJO), *visitantes(d, True)),
             cam(1.05, 1.12, (CX, 1000)), "corte", hud=[cap(0.15, d - 0.05, "PARED VACÍA", "#ffffff", "#ff3d3de6", 110, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(86, "hasta interrogaron a Picasso: una silueta bajo la lámpara del interrogatorio")
def _(d):
    return P(["#141410", "#050504"], [{"tipo": "forma", "forma": "rect", "ancho": 1200, "alto": 2000, "relleno": ["#1a1a14", "#050504"], "x": 540, "y": 960, "z": 0.02},
                                      OB("silueta_interrogado", 540, 1000, 900, z=0.5, keys=[{"t": 0, "rot": -1}, {"t": d, "rot": 1}]),
                                      brillo(540, 560, 120, "#fff4c0", 0.6, 0.6, pulso=[0.1, 0.5])],
             cam(1.0, 1.06, (540, 1000)), "corte", vineta=0.7,
             hud=[cap(0.3, d - 0.05, "PICASSO", "#ffffff", "#ff3d3de6", 120, y=1170)], sfx=[(0.1, "golpe", -18)])


# ------------------------------------------------------------------ el ladrón
@v.plano(90, "el ladrón era Vincenzo Peruggia: su cara, de frente, con la bata")
def _(d):
    return P(SALA, sala(OB("peru_cara", CX, 1150, 900, z=0.5, keys=[{"t": 0, "escala": 1.05}, {"t": d, "escala": 1.0, "ease": "suave"}])),
             cam(1.0, 1.04, (CX, 1100)), "corte", hud=[cap(0.3, d - 0.05, "VINCENZO PERUGGIA", "#141414", "#ffd23fe6", 84, y=560)], sfx=[(0.2, "pop", -18)])


@v.plano(95, "un italiano que había trabajado en el museo: de pie en la sala, con el brazo levantado como colgando cuadros")
def _(d):
    return P(SALA, sala(OB("cuadro_dama", 760, CY, 240, z=0.4), PZ("peru_pie", 380, SL + 30, 760, z=0.6, keys=late(0.5, 1, 0.03))),
             cam(1.0, 1.05, (CX, 1050)), "corte",
             hud=[cap(0.1, 0.85, "ITALIANO", "#141414", "#5dff8ae6", 110, y=560), cap(1.05, d - 0.05, "TRABAJÓ AQUÍ", "#141414", "#ffffffe6", 100, y=560)],
             sfx=[(0.1, "pop", -18), (0.9, "pop", -18)])


@v.plano(103, "la tuvo dos años en un baúl: el cuarto de la buhardilla y el baúl cerrado bajo la cama")
def _(d):
    return P(CUARTO, [BG("bg_buhardilla"), PZ("baul", 640, SB + 20, 440, z=0.5, keys=[{"t": 0, "x": 680}, {"t": d, "x": 630, "ease": "suave"}]),
                      brillo(860, 500, 120, "#c8d8ff", 0.4, 0.3, pulso=[0.1, 1.5])],
             cam(1.0, 1.06, (600, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 2, max(0.4, d * 0.35), " AÑOS", miles=False, tam=120, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "tictac", -22)])


@v.plano(108, "con doble fondo: el baúl se abre, el fondo falso se levanta y aparece el cuadro")
def _(d):
    return P(CUARTO, [BG("bg_buhardilla"), PZ("baul", 540, SB + 20, 760, z=0.5, keys=[{"t": 0, "op": 1}, {"t": 0.3, "op": 0}]),
                      PZ("baul_abierto", 540, SB + 20, 760, z=0.51, keys=[{"t": 0, "op": 0}, {"t": 0.3, "op": 1}]),
                      brillo(540, 1080, 200, "#ffe0a0", 0.5, 0.52, keys=[{"t": 0.3, "op": 0}, {"t": 0.6, "op": 1}]),
                      flecha([[300, 860], [440, 980]], 0.5, 0.8, ORO, 10, z=0.6)],
             cam(1.05, 1.15, (540, 1150)), "corte", hud=[cap(0.05, d - 0.02, "DOBLE FONDO", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.3, "roce", -16), (0.5, "brillo", -18)])


@v.plano(113, "en su cuarto de París: la ventana con los tejados de noche")
def _(d):
    return P(CUARTO, [BG("bg_buhardilla"), PZ("baul", 520, SB + 20, 360, z=0.5), brillo(860, 500, 150, "#c8d8ff", 0.5, 0.3, pulso=[0.1, 1.0])],
             cam(1.25, 1.4, (800, 650)), "corte", hud=[cap(0.15, d - 0.05, "PARÍS", "#ffffff", "#2a3a8ae6", 130, y=560)], sfx=[(0.1, "tic", -20)])


@v.plano(118, "le pillaron: su cara de sorpresa y la mano de un policía que le para")
def _(d):
    return P(CALLE, [BG("bg_florencia"), OB("peru_pillado", 600, 1150, 900, z=0.5, keys=[{"t": 0, "x": 640}, {"t": 0.3, "x": 600, "ease": "salida"}] + late(0.3, 1, 0.04)),
                     PZ("policia_para", 180, SF + 60, 820, z=0.6)],
             cam(1.0, 1.06, (CX, 1100), temblor=2), "corte", hud=[cap(0.03, d - 0.03, "¡PILLADO!", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(0.2, "golpe", -14)])


@v.plano(121, "al intentar venderla en Florencia: el tren llega a la ciudad de tejados rojos")
def _(d):
    return P(CALLE, [BG("bg_florencia"), PZ("tren", 540, SF + 120, 520, z=0.55, keys=[{"t": 0, "x": -500}, {"t": d * 0.8, "x": 520, "ease": "salida"}]),
                     brillo(1000, 1250, 90, "#ffffff", 0.4, 0.5)],
             cam(1.0, 1.05, (CX, 1050)), "corte", hud=[cap(0.3, d - 0.05, "FLORENCIA", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(0.1, "rumor", -16)])


# ------------------------------------------------------------------ vuelta al museo
def flashes(d, n=5, sem=2):
    import random
    r = random.Random(sem)
    out = []
    for i in range(n):
        t = r.uniform(0.1, max(0.2, d - 0.2))
        x, y = r.uniform(200, 880), r.uniform(1100, 1350)
        out.append(OB("destello", x, y, 180, z=0.7, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0, "escala": 0.5}, {"t": t + 0.06, "op": 1, "escala": 1.0}, {"t": t + 0.25, "op": 0}]))
    return out


@v.plano(125, "y volvió al Louvre: el cuadro vuelve a su sitio en la pared y la gente se arremolina")
def _(d):
    return P(SALA, sala(OB("cuadro_dama", CX, CY, 320, z=0.45, keys=[{"t": 0, "y": CY - 80, "op": 0}, {"t": 0.1, "op": 1}, {"t": 0.5, "y": CY, "ease": "rebote"}]),
                        *visitantes(d, True), *flashes(d)),
             cam(1.0, 1.05, (CX, 1050)), "corte", hud=[cap(0.3, d - 0.05, "VUELVE", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(0.5, "golpe", -18), (0.8, "brillo", -18)])


@v.plano(131, "el cuadro más famoso del mundo: el cuadro brilla entre flashes de cámaras")
def _(d):
    return P(SALA, sala(OB("cuadro_dama", CX, CY, 420, z=0.45, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.1, "ease": "suave"}]),
                        brillo(CX, CY, 420, "#fff0b0", 0.4, 0.4, pulso=[0.12, 0.6]), PZ("camara_fuelle", 200, SL + 60, 520, z=0.65),
                        PZ("camara_fuelle", 900, SL + 60, 480, z=0.65, keys=[{"t": 0, "ex": -1}]), *flashes(d, 7, 5)),
             cam(1.0, 1.06, (CX, 1000)), "corte", hud=[cap(0.3, d - 0.05, "EL MÁS FAMOSO", "#141414", "#ffd23fe6", 110, y=560)],
             sfx=[(0.3, "brillo", -16), (0.7, "zap", -20), (1.2, "zap", -20)], energia=0.9)


@v.plano(137, "¿la has visto en persona? (bucle): el cuadro vuelve a venir hacia la cámara como al principio")
def _(d):
    return P(SALA, sala(OB("cuadro_dama", CX, CY, 420, z=0.5, keys=[{"t": 0, "escala": 0.8, "rot": 2}, {"t": d, "escala": 1.3, "rot": -3, "ease": "suave"}])),
             cam(1.0, 1.06, (CX, CY)), "corte", hud=[cap(0.2, d - 0.05, "¿LA HAS VISTO?", "#141414", "#ff3df2e6", 100, y=560)], sfx=[(0.1, "whoosh", -16)])


golpes(v, n=7, deja=1.0, maximo=0.7)
v.construir("2026-12-04-tarde-03-gioconda-robada", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1403, "db": -13},
            claves=["Nadie", "cuadro", "robaron", "mil", "novecientos", "once", "Gioconda", "famoso", "pasó", "lunes", "agosto", "noche",
                    "escondido", "armario", "Louvre", "trabajador", "descolgó", "bata", "día", "museo", "semana", "reabrir", "Miles",
                    "vacía", "Picasso", "Vincenzo", "Peruggia", "italiano", "dos", "años", "baúl", "doble", "fondo", "París",
                    "pillaron", "Florencia", "mundo", "persona"],
            ep_extra={"sfx_bajo_voz": True})
