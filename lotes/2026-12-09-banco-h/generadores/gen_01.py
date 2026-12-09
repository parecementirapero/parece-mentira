"""01 · En la Luna hay basura (lo que dejaron los astronautas del Apolo) — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-h.
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209h as C  # noqa: E402
from comun_1209h import *  # noqa: E402,F401,F403
import ilus_1209h  # noqa: E402

SVG = ilus_1209h.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#02030a", "#0a1030"]
GRIS = ["#020306", "#2a2926"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
S = C.SUELO["bg_luna_tierra"]


def luna_bg():
    return BG("bg_luna_tierra")


def polvo_suelo(x, y, t0, n=26, sem=1):
    """Polvo lunar que salta al caer algo (partículas que suben y vuelven despacio)."""
    return {"tipo": "particulas", "clase": "polvo", "color": "#d8d6d0", "area": [x - 220, y - 60, x + 220, y + 20], "n": n, "tam": [3, 8],
            "vel": [0, -40], "dispersion": 60, "z": 0.7, "semilla": sem, "keys": [{"t": 0, "op": 0}, {"t": t0, "op": 0}, {"t": t0 + 0.05, "op": 0.9}, {"t": t0 + 1.6, "op": 0}]}


def foto(x, y, ancho, keys=None, blanqueo=None, z=0.6):
    """La foto familiar en su funda: fondo de jardín, cuatro personas genéricas y el marco con reflejo (grupo que se mueve junto)."""
    hijos = [IMG("foto_fondo", ancho=500, x=0, y=-50)]
    for n, dx, alto in (("padre_foto", -150, 470), ("madre_foto", -50, 450), ("nino_foto", 60, 330), ("nino2_foto", 160, 320)):
        w, h = C.dim(n)
        hijos.append(IMG(n, ancho=alto * w / h, x=dx, y=220 - alto / 2 + 10))
    if blanqueo:
        hijos.append({"tipo": "forma", "forma": "rect", "ancho": 500, "alto": 540, "relleno": "#fbf8ee", "x": 0, "y": -50, "keys": blanqueo})
    hijos.append(IMG("foto_marco", ancho=620, x=0, y=0))
    return {"tipo": "grupo", "ancho": 620, "alto": 760, "hijos": hijos, "x": x, "y": y, "escala": ancho / 620, "z": z, "keys": keys or []}


@v.plano(0, "gancho: una bolsa blanca enorme cae sobre la Luna, rebota y levanta polvo")
def _(d):
    t = min(0.55, d * 0.35)
    return P(GRIS, [luna_bg(),
                    OB("bolsa_residuos", 540, 1050, 640, z=0.55, keys=cae(0.0, t + 0.35, 420, 1020) + [{"t": 0, "rot": -18}, {"t": t, "rot": 4, "ease": "salida"}, {"t": d, "rot": -2, "escala": 1.04}]),
                    polvo_suelo(540, 1290, t * 0.5, 40, 2), brillo(540, 1300, 300, "#e8e6e0", 0.35, 0.5, keys=[{"t": 0, "op": 0}, {"t": t * 0.5, "op": 0.8}, {"t": t + 0.8, "op": 0}])],
             cam(1.15, 1.0, (540, 1080)), vineta=0.5, sfx=[(0.0, "whoosh", -14), (t * 0.5, "golpe", -11), (t * 0.5 + 0.05, "rumor", -20)])


@v.plano(5, "y la dejamos nosotros: un astronauta suelta la bolsa junto a sus huellas")
def _(d):
    t = min(0.6, d * 0.4)
    return P(GRIS, [luna_bg(), OB("huellas", 300, 1420, 380, z=0.3, keys=aparece(0.0, 0.3)),
                    PZ("astronauta", 420, 1460, 720, z=0.5, keys=[{"t": 0, "x": 380}, {"t": d, "x": 440, "ease": "suave"}]),
                    OB("bolsa_residuos_b", 680, 1150, 260, z=0.55, keys=cae(0.1, 0.1 + t, 1050, 1370) + [{"t": 0, "rot": 0}, {"t": d, "rot": 10}]),
                    polvo_suelo(680, 1450, 0.1 + t * 0.36, 18, 3)],
             cam(1.0, 1.06, (540, 1200)), "corte", hud=[cap(0.3, d - 0.05, "NOSOTROS", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.1 + t * 0.36, "golpe", -16)])


@v.plano(9, "entre 1969 y 1972: la nave de descenso en la Luna y los años que corren")
def _(d):
    return P(GRIS, [luna_bg(), PZ("aterrizador", 540, S + 160, 620, z=0.45, keys=[{"t": 0, "y": 900, "op": 1}, {"t": min(0.6, d * 0.4), "y": 1100, "ease": "salida"}, {"t": d, "escala": 1.03}]),
                    brillo(540, 1250, 260, "#ffd8a0", 0.4, 0.4, keys=[{"t": 0, "op": 1}, {"t": 0.6, "op": 0}])],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 1969, 1972, max(0.8, d * 0.6), "", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.05, "rumor", -18)])


@v.plano(21, "doce astronautas del Apolo caminaron por allí: doce figuras que se encienden una tras otra")
def _(d):
    return P(GRIS, [luna_bg()] + gente(12, 12, 0.1, y=1150, ancho=130, color=CIAN, piezas=("astronauta", "astronauta_camara")),
             cam(1.0, 1.04, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 12, max(0.6, d * 0.5), "", tam=140, color="#141414", capsula="#2ff3ffe6", y=600)],
             sfx=[(0.1 + i * 0.07, "tic", -24) for i in range(0, 12, 3)])


@v.plano(28, "para volver, cada kilo contaba: la etapa de ascenso tiembla lista para despegar")
def _(d):
    return P(GRIS, [luna_bg(), PZ("aterrizador", 540, S + 260, 900, z=0.4),
                    OB("modulo_ascenso", 540, 960, 560, z=0.5, keys=tiembla(540, 960, 0.1, d, 5)),
                    brillo(540, 1200, 160, "#ffb070", 0.5, 0.45, pulso=[0.2, 0.3])],
             cam(1.0, 1.08, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "CADA KILO", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.1, "rumor", -15)], energia=0.6)


@v.plano(33, "lo que dejaban era sitio para rocas: la bolsa sale de la nave y una roca lunar entra")
def _(d):
    t = max(0.5, d * 0.45)
    return P(GRIS, [luna_bg(), OB("modulo_ascenso", 540, 900, 520, z=0.4),
                    OB("bolsa_residuos", 400, 1000, 220, z=0.55, keys=lanza(0.05, t, (470, 1000), (300, 1330)) + [{"t": 0, "rot": 0}, {"t": t, "rot": -40}]),
                    OB("roca_lunar", 820, 1350, 220, z=0.55, keys=lanza(t * 0.7, d * 0.9, (850, 1380), (600, 1010)) + [{"t": 0, "op": 1}, {"t": d * 0.9, "escala": 0.8}]),
                    flecha([[470, 1050], [300, 1260]], 0.05, t, ROJO, 9, z=0.6), flecha([[860, 1300], [660, 1080]], t * 0.7, d * 0.85, LIMA, 9, z=0.6)],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(t * 0.7, d - 0.05, "ROCAS", "#141414", "#5dff8ae6", 120, y=600)],
             sfx=[(0.1, "whoosh", -18), (t * 0.7, "whoosh", -18), (d * 0.85, "pop", -16)])


@v.plano(47, "así que se quedaron noventa y seis bolsas: el montón crece y cuenta")
def _(d):
    return P(GRIS, [luna_bg(), PZ("aterrizador", 820, S + 80, 380, z=0.3),
                    PZ("bolsas_pila", 500, 1400, 440, z=0.5, keys=[{"t": 0, "escala": 0.35, "op": 1}, {"t": max(0.6, d * 0.6), "escala": 1.0, "ease": "salida"}, {"t": d, "escala": 1.04}])]
             + [OB("bolsa_residuos", 300 + i * 120, 900, 120, z=0.55, keys=cae(0.1 + i * 0.12, 0.45 + i * 0.12, 700, 1250) + [{"t": 0, "op": 0}, {"t": 0.1 + i * 0.12, "op": 1}, {"t": 0.5 + i * 0.12, "op": 0}]) for i in range(4)],
             cam(1.0, 1.05, (540, 1250)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 96, max(0.7, d * 0.6), " BOLSAS", tam=120, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.3 + i * 0.12, "pop", -22) for i in range(4)])


@v.plano(55, "con los residuos de los astronautas: una bolsa de cerca, cerrada con su cordón, que se balancea")
def _(d):
    return P(GRIS, [luna_bg(), OB("bolsa_residuos_b", 540, 1080, 700, z=0.5, keys=[{"t": 0, "rot": -6, "escala": 0.95}, {"t": d * 0.5, "rot": 5, "ease": "suave"}, {"t": d, "rot": -3, "escala": 1.0, "ease": "suave"}])],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "RESIDUOS", "#141414", "#ffffffe6", 110, y=560)], sfx=[(0.1, "whoosh", -22)])


@v.plano(62, "pero no solo eso: plano general del lugar de aterrizaje con todo tirado alrededor")
def _(d):
    return P(GRIS, [luna_bg(), PZ("aterrizador", 380, S + 120, 520, z=0.35), PZ("bolsas_pila", 760, S + 220, 260, z=0.45),
                    PZ("bandera_blanca", 900, S + 150, 360, z=0.4, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 2}]), OB("huellas", 600, 1430, 300, z=0.3),
                    senala(760, S + 140, 0.2, d - 0.05, 160, ORO)],
             cam(1.08, 1.0, (560, 1250)), "corte", hud=[cap(0.15, d - 0.05, "PERO…", "#ffffff", "#ff3d3de6", 130, y=600)], sfx=[(0.2, "impacto", -16)], energia=0.4)


@v.plano(66, "¿qué más hay tirado allí arriba?: la Luna entera gira con puntos que se encienden")
def _(d):
    pts = [(-120, -60), (60, -120), (140, 40), (-40, 110), (-160, 60), (90, 150)]
    return P(NEGRO, [BG("bg_via_lactea"), OB("luna_llena", 540, 1080, 760, z=0.45, keys=aparece(0.0, 0.35) + [{"t": 0.4, "rot": 0}, {"t": d, "rot": 10}])]
             + [brillo(540 + dx, 1080 + dy, 40, ROJO, 0.9, 0.5, keys=[{"t": 0, "op": 0}, {"t": 0.3 + i * 0.12, "op": 0}, {"t": 0.35 + i * 0.12, "op": 1}], pulso=[0.2, 0.5]) for i, (dx, dy) in enumerate(pts)],
             cam(1.0, 1.06, (540, 1080)), "corte", hud=[cap(0.1, d - 0.05, "¿QUÉ MÁS?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.3, "senal", -20)])


@v.plano(72, "tres coches lunares: un coche lunar cruza la pantalla levantando polvo")
def _(d):
    return P(GRIS, [BG("bg_luna_superficie_estrellas"), PZ("rover", 540, S + 300, 420, z=0.5, keys=[{"t": 0, "x": 1300}, {"t": max(0.6, d * 0.6), "x": 540, "ease": "salida"}, {"t": d, "x": 500}]),
                    {"tipo": "particulas", "clase": "polvo", "color": "#d8d6d0", "area": [560, 1300, 1080, 1460], "n": 40, "tam": [3, 9], "vel": [60, -30], "z": 0.6, "semilla": 5}]
             + lineas_vel(900, 1250, 3, "#e8e6e0aa"),
             cam(1.0, 1.05, (540, 1250)), "corte",
             hud=[cap(0.3, d - 0.05, "3 COCHES", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.05, "whoosh", -16), (0.2, "rumor", -18)])


@v.plano(75, "que siguen donde los dejaron: el coche aparcado, quieto, con la Tierra que se mueve en el cielo")
def _(d):
    return P(GRIS, [BG("bg_luna_superficie_estrellas"), PZ("rover", 540, S + 260, 760, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                    OB("tierra_azul", 820, 460, 200, z=0.12, keys=[{"t": 0, "x": 880}, {"t": d, "x": 760}]),
                    polvo("#e8e6e0", 20, (0, 1200, 1080, 1700), 7)],
             cam(1.0, 1.05, (540, 1300)), "corte", hud=[cap(0.15, d - 0.05, "SIGUEN AHÍ", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.15, "brillo", -20)])


@v.plano(80, "seis banderas: una bandera clavada, descolorida, y el contador de seis")
def _(d):
    return P(GRIS, [luna_bg(), PZ("bandera_blanca", 520, S + 280, 760, z=0.5, keys=cae(0.0, min(0.5, d * 0.5), 600, 1100) + [{"t": 0, "rot": -6}, {"t": 0.5, "rot": 0, "ease": "elastico"}]),
                    polvo_suelo(450, 1420, min(0.5, d * 0.5) * 0.36, 20, 6)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "6 BANDERAS", "#141414", "#ffffffe6", 110, y=600)], sfx=[(0.15, "golpe", -16)])


@v.plano(82, "dos pelotas de golf: dos pelotas caen y botan despacio en la Luna")
def _(d):
    return P(GRIS, [BG("bg_luna_superficie")] + [OB("pelota_golf", x, 900, 200, z=0.55, keys=cae(0.05 + i * 0.25, 0.75 + i * 0.25, 500, 1320) + [{"t": 0, "rot": 0}, {"t": d, "rot": 200}])
                                  for i, x in enumerate((380, 700))] + [polvo_suelo(540, 1420, 0.35, 16, 8)],
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.2, d - 0.05, "2 PELOTAS", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.3, "pop", -18), (0.55, "pop", -18)])


@v.plano(86, "golpeadas con un palo escondido en la nave: el palo golpea y la pelota sale volando con estela")
def _(d):
    t = min(0.5, d * 0.3)
    return P(GRIS, [luna_bg(), PZ("astronauta", 430, 1480, 700, z=0.45),
                    OB("palo_golf", 560, 1290, 150, z=0.55, keys=[{"t": 0, "rot": 45}, {"t": t, "rot": -25, "ease": "entrada"}, {"t": t + 0.3, "rot": -45, "ease": "salida"}]),
                    OB("pelota_golf", 640, 1440, 60, z=0.6, keys=[{"t": 0, "x": 640, "y": 1440}, {"t": t, "x": 640, "y": 1440}, {"t": d, "x": 1050, "y": 560, "ease": "salida"}]),
                    flecha([[640, 1440], [820, 1000], [1000, 640]], t, d * 0.9, CIAN, 7, z=0.5)],
             cam(1.0, 1.05, (560, 1200)), "corte", hud=[cap(t, d - 0.05, "PALO ESCONDIDO", "#141414", "#ffd23fe6", 96, y=600)], sfx=[(t, "golpe", -14), (t + 0.05, "whoosh", -18)])


@v.plano(94, "y una foto familiar: la foto cae girando y se posa en el polvo")
def _(d):
    t = min(0.6, d * 0.45)
    return P(GRIS, [luna_bg(), foto(540, 1100, 560, keys=[{"t": 0, "y": 500, "rot": -30, "escala": 0.6}, {"t": t, "y": 1080, "rot": 4, "escala": 560 / 620, "ease": "salida"}, {"t": d, "rot": 2, "escala": 590 / 620}])],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(t, d - 0.05, "UNA FOTO", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.05, "whoosh", -20), (t, "pop", -18)])


@v.plano(100, "la de Charlie Duke: la foto de cerca, con las cuatro personas sonriendo")
def _(d):
    return P(GRIS, [luna_bg(), foto(540, 1060, 820, keys=[{"t": 0, "escala": 800 / 620}, {"t": d, "escala": 840 / 620}])],
             cam(1.0, 1.04, (540, 1060)), "corte", hud=[cap(0.05, d - 0.05, "DUKE", "#141414", "#ffffffe6", 120, y=520)], sfx=[(0.15, "brillo", -20)])


@v.plano(102, "con un mensaje detrás: la foto gira y enseña el dorso escrito a mano")
def _(d):
    t = min(0.35, d * 0.3)
    return P(GRIS, [luna_bg(), foto(540, 1080, 700, keys=[{"t": 0, "ex": 1.0}, {"t": t, "ex": 0.02, "ease": "entrada"}, {"t": t + 0.01, "op": 0}]),
                    OB("mensaje_dorso", 540, 1130, 660, z=0.6, keys=[{"t": 0, "ex": 0.02, "op": 0}, {"t": t, "ex": 0.02, "op": 0}, {"t": t + 0.01, "op": 1}, {"t": t * 2, "ex": 1.0, "ease": "salida"}])],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.1, d - 0.05, "UN MENSAJE", "#141414", "#ffd23fe6", 110, y=520)], sfx=[(0.05, "whoosh", -18)])


@v.plano(106, "«la familia del astronauta Duke, del planeta Tierra»: el dorso y la Tierra que se asoma detrás")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("tierra_azul", 820, 1350, 560, z=0.3, keys=[{"t": 0, "y": 1600}, {"t": min(0.8, d * 0.5), "y": 1350, "ease": "salida"}, {"t": d, "rot": 8}]),
                     OB("mensaje_dorso", 460, 1020, 620, z=0.55, keys=[{"t": 0, "rot": -4}, {"t": d, "rot": 2}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "PLANETA TIERRA", "#141414", "#2ff3ffe6", 100, y=560)], sfx=[(0.3, "brillo", -18)])


@v.plano(116, "con tanto sol, seguramente ya está blanca: el sol pega y la foto se va borrando")
def _(d):
    t = max(0.8, d * 0.8)
    return P(GRIS, [BG("bg_luna_superficie_quemada"), brillo(160, 380, 360, "#fff6d8", 0.9, 0.1, pulso=[0.08, 1.0]), OB("roca_lunar", 200, 1500, 200, z=0.5),
                    polvo("#fffbe8", 24, (0, 300, 1080, 1500), 11), OB("huellas", 860, 1520, 240, z=0.3),
                    {**IMG("rayo_sol", ancho=600, x=330, y=700, z=0.2), "keys": [{"t": 0, "op": 0.7}, {"t": d, "op": 1}]},
                    foto(600, 1150, 640, keys=[{"t": 0, "rot": 3}, {"t": d, "rot": 3, "escala": 660 / 620}], blanqueo=[{"t": 0, "op": 0.0}, {"t": t, "op": 0.93, "ease": "suave"}])],
             cam(1.0, 1.05, (560, 1100)), "corte", hud=[cap(0.2, d - 0.05, "¿BLANCA?", "#141414", "#ffffffe6", 120, y=560)], sfx=[(0.2, "subida", -20)])


@v.plano(123, "en total las misiones Apolo dejaron allí: todo junto en el lugar de aterrizaje")
def _(d):
    return P(GRIS, [luna_bg(), PZ("aterrizador", 300, S + 110, 460, z=0.35), PZ("rover", 760, S + 190, 340, z=0.4),
                    PZ("bandera_blanca", 520, S + 120, 300, z=0.38), PZ("bolsas_pila", 520, S + 330, 380, z=0.5),
                    OB("pelota_golf", 880, 1500, 50, z=0.55), foto(200, 1470, 150, keys=[{"t": 0, "rot": -12}], z=0.55)],
             cam(1.1, 1.0, (540, 1250)), "corte", hud=[cap(0.2, d - 0.05, "MISIONES APOLO", "#141414", "#ffd23fe6", 100, y=560)], sfx=[(0.1, "whoosh", -20)])


@v.plano(130, "unas ciento ochenta toneladas de cosas: el contador sube sobre el montón")
def _(d):
    return P(GRIS, [luna_bg(), PZ("bolsas_pila", 540, 1450, 640, z=0.5, keys=late(0.2, 2, 0.08, 0.35)), PZ("rover", 860, 1300, 300, z=0.4)],
             cam(1.0, 1.06, (540, 1300)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 180, max(0.6, d * 0.6), " T", tam=130, color="#141414", capsula="#ff3df2e6", y=600)],
             sfx=[(0.1, "subida", -18), (max(0.6, d * 0.6), "impacto", -14)], energia=0.85)


@v.plano(136, "¿qué dejarías tú en la Luna? (bucle): la bolsa blanca vuelve a caer en primer plano")
def _(d):
    return P(GRIS, [luna_bg(), OB("bolsa_residuos", 540, 1020, 640, z=0.55, keys=cae(0.1, min(0.8, d * 0.5), 420, 1020) + [{"t": 0, "rot": -18}, {"t": d, "rot": 2}]),
                    polvo_suelo(540, 1290, 0.1 + min(0.8, d * 0.5) * 0.36, 30, 9)],
             cam(1.0, 1.12, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "¿Y TÚ?", "#141414", "#5dff8ae6", 130, y=560)], sfx=[(0.3, "golpe", -14)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(24, "micro: el cohete del Apolo")(micro(NEGRO, lambda d: [BG("bg_via_lactea"), OB("capsula_apolo", 540, 1080, 820, z=0.5, keys=[{"t": 0, "x": 620}, {"t": d, "x": 460}])],
                                                "APOLO", sfx="whoosh"))
v.plano(52, "micro: 96")(micro(GRIS, lambda d: [luna_bg(), PZ("bolsas_pila", 540, 1450, 760, z=0.5)], "96", sfx="golpe", foco=(540, 1300)))
v.plano(114, "micro: la Tierra")(micro(NEGRO, lambda d: [BG("bg_via_lactea"), brillo(540, 1080, 450, "#5aa0ff", 0.5, 0.3), OB("tierra_azul", 540, 1080, 700, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 10}]), polvo("#ffffff", 30, (0, 300, 1080, 1700), 12, "estrellas")], sfx="brillo"))
v.plano(134, "micro: 180 toneladas")(micro(GRIS, lambda d: [luna_bg(), PZ("aterrizador", 540, 1500, 700, z=0.5)], "DE COSAS", cap_f="#ff3df2e6", sfx="golpe", foco=(540, 1250)))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-09-banco-h-01-basura-luna", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1219, "db": -13},
            claves=["Luna", "basura", "nosotros", "sesenta", "setenta", "doce", "astronautas", "Apolo", "kilo", "rocas", "noventa", "seis",
                    "bolsas", "residuos", "Tres", "coches", "Seis", "banderas", "Dos", "golf", "palo", "escondido", "foto", "familiar", "Duke",
                    "mensaje", "Tierra", "blanca", "ciento", "ochenta", "toneladas", "dejarías"],
            ep_extra={"sfx_bajo_voz": True})
