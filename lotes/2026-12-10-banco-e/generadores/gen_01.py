"""01 · Nada es tan redondo (el Sol, la esfera natural más redonda medida) — método denso, estilo del vídeo largo. Lote 2026-12-10-banco-e.
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210e as C  # noqa: E402
from comun_1210e import *  # noqa: E402,F401,F403
import ilus_1210e  # noqa: E402

SVG = ilus_1210e.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#02030a", "#0a1030"]
FUEGO = ["#2a0a02", "#6a2a08"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
CN = C.SUELO["bg_cumbre_noche"]


def gira_sol(x, y, ancho, d, keys=(), z=0.45, pieza="sol_grande", vueltas=14):
    """El Sol girando despacio (las manchas avanzan) con su halo que respira."""
    return [brillo(x, y, ancho * 0.62, "#ffb040", 0.45, z - 0.02, pulso=[0.12, 1.4]),
            OB(pieza, x, y, ancho, z=z, keys=list(keys) + [{"t": 0, "rot": 0}, {"t": d, "rot": vueltas, "ease": "lineal"}])]


def circulo(x, y, r, t0, dur=0.45, color=CIAN, grosor=8, z=0.7, ex=1.0, ey=1.0):
    """Circunferencia perfecta que se dibuja (crece desde el centro) y se queda."""
    return {"tipo": "forma", "forma": "elipse", "ancho": r * 2 * ex, "alto": r * 2 * ey, "relleno": "#ffffff", "op_relleno": 0, "grosor": grosor,
            "borde": color, "x": x, "y": y, "z": z,
            "keys": [{"t": 0, "escala": 0.2, "op": 0}, {"t": t0, "escala": 0.2, "op": 0}, {"t": t0 + dur, "escala": 1.0, "op": 1, "ease": "salida"}]}


def diametro(x, y, r, t0, t1, color, vertical=False, g=10):
    """Flecha doble de lado a lado (sale del centro hacia los dos bordes)."""
    if vertical:
        return [flecha([[x, y], [x, y - r]], t0, t1, color, g, z=0.7), flecha([[x, y], [x, y + r]], t0, t1, color, g, z=0.7)]
    return [flecha([[x, y], [x - r, y]], t0, t1, color, g, z=0.7), flecha([[x, y], [x + r, y]], t0, t1, color, g, z=0.7)]


@v.plano(0, "gancho: el Sol enorme sube girando y una circunferencia perfecta lo rodea y encaja justa")
def _(d):
    t = min(0.7, d * 0.4)
    return P(FUEGO, [BG("bg_nucleo_sol")] + gira_sol(540, 1080, 900, d, arranque(540, 1080, d, "abajo", 240, 30))
             + [circulo(540, 1080, 372, t, 0.5, CIAN, 10)],
             cam(1.15, 1.0, (540, 1080)), vineta=0.45, sfx=[(0.0, "whoosh", -14), (0.05, "rumor", -18), (t + 0.4, "ding", -14)])


@v.plano(4, "es el Sol: se aleja la cámara y el Sol brilla solo en el espacio")
def _(d):
    return P(NEGRO, [BG("bg_espacio_hondo")] + gira_sol(540, 1100, 700, d, [{"t": 0, "escala": 1.5}, {"t": 0.4, "escala": 1.0, "ease": "salida"}], pieza="sol_disco", vueltas=8),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "EL SOL", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.05, "whoosh", -16)])


@v.plano(7, "ninguna bola natural medida le gana: planetas en fila y el Sol en medio, con la medalla de oro")
def _(d):
    els = [BG("bg_espacio_hondo")]
    for i, (p, x, a) in enumerate((("tierra_azul", 170, 200), ("luna_llena", 360, 150), ("neptuno", 730, 170), ("jupiter", 920, 210))):
        els.append(OB(p, x, 1240, a, z=0.4, keys=aparece(0.05 + i * 0.1, 0.3) + [{"t": d, "rot": 6}]))
    els += gira_sol(545, 1000, 380, d, aparece(0.0, 0.35), z=0.45)
    els.append(OB("medalla_oro", 545, 760, 150, z=0.6, keys=cae(0.35, min(0.8, d * 0.5), 400, 760)))
    return P(NEGRO, els, cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.08, d - 0.05, "LA MÁS REDONDA", "#141414", "#ffd23fe6", 110, y=560)],
             sfx=[(0.1, "pop", -18), (0.6, "ding", -14)])


@v.plano(13, "mide un millón cuatrocientos mil km: una flecha cruza el Sol de lado a lado y la cifra cuenta")
def _(d):
    return P(NEGRO, [BG("bg_espacio_hondo")] + gira_sol(540, 1100, 800, d) + diametro(540, 1100, 400, 0.1, 0.6, CIAN, g=12),
             cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 1400000, max(0.8, d * 0.6), " KM", tam=110, color="#141414", capsula="#2ff3ffe6", y=600)], sfx=[(0.1, "whoosh", -18)])


@v.plano(23, "y gira: flechas curvas dan la vuelta alrededor del Sol")
def _(d):
    return P(FUEGO, [BG("bg_nucleo_sol")] + gira_sol(540, 1080, 820, d, vueltas=40)
             + [flecha([[160, 900], [300, 640], [560, 560], [820, 640]], 0.05, 0.6, ORO, 12, z=0.7),
                flecha([[920, 1260], [780, 1520], [520, 1600], [260, 1520]], 0.2, 0.75, ORO, 12, z=0.7)],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.03, d - 0.03, "GIRA", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.05, "whoosh", -16)])


@v.plano(25, "en el ecuador da una vuelta cada veinticinco días: línea del ecuador, una mancha que avanza y hojas de calendario")
def _(d):
    return P(NEGRO, [BG("bg_espacio_hondo")] + gira_sol(400, 1100, 640, d, vueltas=25)
             + [flecha([[80, 1100], [720, 1100]], 0.05, 0.5, LIMA, 6, punta=False, z=0.6),
                OB("calendario_hoja", 850, 1260, 240, z=0.6, keys=aparece(0.2, 0.3) + late(0.6, 3, 0.08, 0.35))],
             cam(1.0, 1.04, (560, 1100)), "corte",
             hud=[contador(0.2, d - 0.05, 0, 25, max(0.6, d * 0.55), " DÍAS", miles=False, tam=130, color="#141414", capsula="#5dff8ae6", y=600)], sfx=[(0.3, "tic", -18)])


@v.plano(34, "al girar, lo normal es ensancharse por la cintura: un balón gira y se ensancha por el centro")
def _(d):
    t = max(0.6, d * 0.5)
    return P(["#6fb6e8", "#d6eefa"], [BG("bg_playa_verano"),
                                     OB("balon_playa", 540, 1050, 560, z=0.5, keys=[{"t": 0, "rot": 0, "ex": 1.0, "ey": 1.0}, {"t": t, "ex": 1.22, "ey": 0.84, "ease": "salida"}, {"t": d, "rot": 720, "ease": "lineal"}]),
                                     flecha([[860, 1050], [1000, 1050]], t * 0.7, t + 0.2, MAG, 12, z=0.7), flecha([[220, 1050], [80, 1050]], t * 0.7, t + 0.2, MAG, 12, z=0.7)],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "SE ENSANCHA", "#ffffff", "#ff3df2e6", 110, y=600)], sfx=[(0.1, "whoosh", -18), (t, "pop", -16)])


@v.plano(43, "la Tierra, por ejemplo: la Tierra gira en el espacio")
def _(d):
    return P(NEGRO, [BG("bg_espacio_hondo"), brillo(540, 1080, 420, "#6ab8ff", 0.35, 0.4),
                     OB("tierra_azul", 540, 1080, 720, z=0.45, keys=arranque(540, 1080, d, "derecha", 200, 20) + [{"t": 0, "rot": -10}, {"t": d, "rot": 8}])],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "LA TIERRA", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.1, "whoosh", -16)])


@v.plano(47, "está achatada: la Tierra se aplasta un poco (exagerado) frente a una circunferencia perfecta")
def _(d):
    t = min(0.6, d * 0.45)
    return P(NEGRO, [BG("bg_espacio_hondo"), circulo(540, 1080, 340, 0.0, 0.3, "#ffffff", 6, z=0.6),
                     OB("tierra_azul", 540, 1080, 680, z=0.45, keys=[{"t": 0, "ex": 1.0, "ey": 1.0}, {"t": t, "ex": 1.07, "ey": 0.88, "ease": "rebote"}, {"t": d, "rot": 4}])],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.05, d - 0.05, "ACHATADA", "#141414", "#ffd23fe6", 120, y=600),
                                                        rotulo(0.02, d - 0.02, "(EXAGERADO)", tam=50, color="#ffffff", y=1235)], sfx=[(t * 0.8, "golpe", -16)])


@v.plano(49, "de polo a polo mide unos cuarenta km menos: flecha vertical corta y horizontal larga")
def _(d):
    els = [BG("bg_espacio_hondo"), OB("tierra_azul", 540, 1080, 680, z=0.45, keys=[{"t": 0, "ex": 1.07, "ey": 0.88}, {"t": d, "ex": 1.07, "ey": 0.88, "rot": 4}])]
    els += diametro(540, 1080, 298, 0.05, 0.45, MAG, vertical=True) + diametro(540, 1080, 362, 0.3, 0.7, CIAN)
    return P(NEGRO, els, cam(1.0, 1.04, (540, 1080)), "corte",
             hud=[contador(0.3, d - 0.05, 0, 40, max(0.6, d * 0.5), " KM", contar_prefijo="−", miles=False, tam=130, color="#ffffff", capsula="#ff3df2e6", y=600)],
             sfx=[(0.1, "whoosh", -18), (0.4, "tic", -18)])


@v.plano(56, "kilómetros menos que por el ecuador: el ecuador de la Tierra se enciende como un cinturón")
def _(d):
    return P(NEGRO, [BG("bg_espacio_hondo"), OB("tierra_azul", 540, 1080, 680, z=0.45, keys=[{"t": 0, "ex": 1.07, "ey": 0.88, "rot": 0}, {"t": d, "ex": 1.07, "ey": 0.88, "rot": 6}]),
                     {"tipo": "forma", "forma": "elipse", "ancho": 740, "alto": 90, "relleno": "#ffffff", "op_relleno": 0, "grosor": 10, "borde": CIAN, "x": 540, "y": 1080, "z": 0.6,
                      "keys": [{"t": 0, "op": 0, "ex": 0.3}, {"t": 0.3, "op": 1, "ex": 1.0, "ease": "salida"}]}],
             cam(1.05, 1.0, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "ECUADOR", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.1, "brillo", -18)])


@v.plano(62, "¿y el Sol?: vuelve el Sol enorme y gira")
def _(d):
    return P(FUEGO, [BG("bg_nucleo_sol")] + gira_sol(540, 1100, 960, d, [{"t": 0, "escala": 0.7}, {"t": 0.35, "escala": 1.0, "ease": "rebote"}]),
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.02, d - 0.03, "¿Y EL SOL?", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.05, "golpe", -14)])


@v.plano(65, "en dos mil doce lo midió un equipo: observatorio en la cumbre de noche y el año que corre")
def _(d):
    return P(NEGRO, [BG("bg_cumbre_noche"), PZ("observatorio", 540, CN + 20, 620, z=0.5, keys=aparece(0.05, 0.4)),
                     brillo(540, 1150, 60, "#ffd88a", 0.6, 0.51, pulso=[0.2, 0.8])],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 2000, 2012, max(0.5, d * 0.5), "", miles=False, tam=150, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.1, "brillo", -18)])


@v.plano(71, "un equipo de la Universidad de Hawái: tres investigadores junto al observatorio miran arriba")
def _(d):
    els = [BG("bg_cumbre_noche"), PZ("observatorio", 760, CN + 20, 560, z=0.45)]
    for i, (p, x) in enumerate((("investigadora", 200), ("voluntario_1", 360), ("voluntario_5", 520))):
        els.append(PZ(p, x, CN + 120, 520, z=0.5 + i * 0.01, keys=aparece(0.05 + i * 0.12, 0.3)))
    return P(NEGRO, els, cam(1.0, 1.05, (520, 1250)), "corte", hud=[cap(0.3, d - 0.05, "HAWÁI", "#141414", "#5dff8ae6", 120, y=600)],
             sfx=[(0.1, "pop", -18), (0.22, "pop", -18), (0.34, "pop", -18)])


@v.plano(78, "usó el satélite SDO de la NASA: el satélite entra y apunta al Sol")
def _(d):
    return P(NEGRO, [BG("bg_espacio_hondo")] + gira_sol(60, 900, 700, d, z=0.3)
             + [OB("sdo", 640, 1150, 760, z=0.5, keys=[{"t": 0, "x": 1300, "rot": 8}, {"t": min(0.7, d * 0.5), "x": 680, "rot": 0, "ease": "salida"}, {"t": d, "x": 640, "rot": -2}])],
             cam(1.0, 1.05, (560, 1100)), "corte", hud=[cap(0.3, d - 0.05, "SDO", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.05, "whoosh", -14)])


@v.plano(85, "que lo fotografía sin parar: destellos de cámara desde el satélite hacia el Sol")
def _(d):
    els = [BG("bg_espacio_hondo")] + gira_sol(120, 1000, 800, d, z=0.3) + [OB("sdo", 760, 1180, 620, z=0.5, keys=[{"t": 0, "rot": -2}, {"t": d, "rot": 1}])]
    t = 0.15
    while t < d - 0.15:
        els.append(brillo(560, 1120, 160, "#ffffff", 0.9, 0.6, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.04, "op": 1}, {"t": t + 0.2, "op": 0}]))
        t += 0.4
    els.append(flecha([[540, 1120], [420, 1060]], 0.1, 0.4, ORO, 8, disc=[16, 10], z=0.55))
    return P(NEGRO, els, cam(1.0, 1.05, (560, 1100)), "corte", hud=[cap(0.15, d - 0.05, "SIN PARAR", "#141414", "#ffd23fe6", 110, y=600)],
             sfx=[(0.15, "zap", -20), (0.55, "zap", -22), (0.95, "zap", -22)])


@v.plano(90, "la diferencia entre sus dos diámetros: una flecha horizontal y una vertical sobre el Sol")
def _(d):
    return P(FUEGO, [BG("bg_nucleo_sol")] + gira_sol(540, 1080, 800, d) + diametro(540, 1080, 400, 0.05, 0.4, CIAN) + diametro(540, 1080, 400, 0.35, 0.7, MAG, vertical=True),
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.25, d - 0.05, "DOS DIÁMETROS", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(0.1, "whoosh", -18), (0.45, "whoosh", -18)])


@v.plano(99, "es de unos diez kilómetros: las dos flechas casi iguales, la cifra en grande")
def _(d):
    return P(FUEGO, [BG("bg_nucleo_sol")] + gira_sol(540, 1080, 800, d, [{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}])
             + diametro(540, 1080, 400, 0.0, 0.01, CIAN) + diametro(540, 1080, 400, 0.0, 0.01, MAG, vertical=True) + [circulo(540, 1080, 400, 0.1, 0.4, "#ffffff", 6)],
             cam(1.0, 1.05, (540, 1080)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 10, max(0.5, d * 0.45), " KM", miles=False, tam=150, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.1, "ding", -14)])


@v.plano(101, "diez, en un millón cuatrocientos mil: una barra enorme y una rayita roja minúscula")
def _(d):
    return P(NEGRO, [BG("bg_espacio_hondo"),
                                     {"tipo": "barra", "ancho": 860, "alto": 110, "color": CIAN, "fondo": "#ffffff30", "x": 540, "y": 900, "z": 0.6,
                                      "keys": [{"t": 0, "progreso": 0.0}, {"t": min(0.6, d * 0.4), "progreso": 1.0, "ease": "salida"}]},
                                     {"tipo": "forma", "forma": "rect", "ancho": 6, "alto": 110, "relleno": ROJO, "x": 113, "y": 1060, "z": 0.6, "keys": aparece(0.5, 0.2)},
                                     senala(113, 1060, 0.6, d - 0.05, 70, ROJO)],
             cam(1.0, 1.04, (330, 1120)), "corte",
             hud=[rotulo(0.1, d - 0.05, "1.400.000 KM", tam=70, color="#141414", capsula="#2ff3ffe6", y=840),
                  rotulo(0.5, d - 0.05, "10 KM", tam=70, color="#ffffff", capsula="#ff3d3de6", y=1200, x=300)], sfx=[(0.1, "whoosh", -18), (0.55, "pop", -16)])


@v.plano(107, "si el Sol fuera una pelota de un metro: el Sol se convierte en un balón junto a una regla")
def _(d):
    s = C.SUELO["bg_oficina_gris"]
    t = min(0.5, d * 0.35)
    return P(["#141428", "#06060e"], [BG("bg_oficina_gris"),
                                     OB("sol_grande", 540, 1000, 520, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0}]),
                                     OB("balon_playa", 540, 1000, 540, z=0.49, keys=[{"t": 0, "op": 0, "rot": -20}, {"t": t, "op": 1}, {"t": d, "rot": 10}]),
                                     OB("regla_en", 540, 1330, 560, z=0.55, keys=aparece(t, 0.3))],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(t, d - 0.05, "1 METRO", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(t, "brillo", -16)])


@v.plano(116, "la diferencia sería más fina que un pelo: un pelo enorme al microscopio cruza la pantalla")
def _(d):
    return P(["#e8eef4", "#9aa6b4"], [brillo(540, 1080, 520, "#ffffff", 0.6, 0.1),
                                     OB("pelo_zoom", 540, 1080, 3200, z=0.5, keys=[{"t": 0, "x": 760, "rot": -14}, {"t": d, "x": 380, "rot": -11, "ease": "suave"}]),
                                     circulo(540, 1080, 470, 0.0, 0.25, "#2a3040", 40, z=0.6)],
             cam(1.0, 1.06, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "MÁS FINO QUE UN PELO", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(0.1, "whoosh", -18)])


@v.plano(124, "es incluso más redondo de lo que dicen los cálculos: en una pantalla, el óvalo calculado y el círculo real")
def _(d):
    s = C.SUELO["bg_oficina_gris"]
    return P(["#141428", "#06060e"], [BG("bg_oficina_gris"), OB("pantalla_ordenador", 540, 1080, 860, z=0.5),
                                     {"tipo": "forma", "forma": "rect", "ancho": 810, "alto": 460, "relleno": "#06121c", "x": 538, "y": 968, "z": 0.505},
                                     circulo(540, 968, 170, 0.05, 0.3, MAG, 8, z=0.6, ex=1.25, ey=0.85),
                                     circulo(540, 968, 170, 0.45, 0.35, LIMA, 10, z=0.61)],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.5, d - 0.05, "MÁS REDONDO", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.1, "senal", -18), (0.5, "ding", -16)])


@v.plano(134, "y nadie sabe bien por qué: una astrónoma mira el Sol al atardecer, pensativa")
def _(d):
    return P(NEGRO, [BG("bg_cumbre_noche"), OB("sol_disco", 860, 1010, 240, z=0.3, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 8}]), brillo(860, 1010, 200, "#ffb040", 0.5, 0.29),
                     OB("cara_chica_pensativa", 400, 1250, 760, z=0.55, keys=[{"t": 0, "x": 380}, {"t": d, "x": 410, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "¿POR QUÉ?", "#ffffff", "#ff3df2e6", 130, y=600)], sfx=[(0.2, "senal", -20)], energia=0.4)


@v.plano(140, "¿lo sabías? (bucle): el Sol enorme gira y la circunferencia perfecta vuelve a encajar")
def _(d):
    return P(FUEGO, [BG("bg_nucleo_sol")] + gira_sol(540, 1080, 900, d) + [circulo(540, 1080, 372, 0.15, 0.4, CIAN, 10)],
             cam(1.0, 1.1, (540, 1080)), "corte", sfx=[(0.4, "ding", -14)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1050), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(22, "micro: 1.400.000 km")(micro(FUEGO, lambda d: [BG("bg_nucleo_sol")] + gira_sol(540, 1080, 1200, d), sfx="golpe"))
v.plano(33, "micro: 25")(micro(NEGRO, lambda d: [BG("bg_espacio_hondo"), OB("calendario_hoja", 540, 1100, 620, z=0.5, keys=late(0.05, 1, 0.08))], "25", sfx="tic"))
v.plano(55, "micro: 40")(micro(NEGRO, lambda d: [BG("bg_espacio_hondo"), OB("tierra_azul", 540, 1080, 900, z=0.45, keys=[{"t": 0, "ex": 1.07, "ey": 0.88}])],
                                "40", "#ffffff", "#ff3df2e6", "golpe"))
v.plano(123, "micro: el pelo")(micro(["#e8eef4", "#9aa6b4"], lambda d: [OB("pelo_zoom", 540, 1080, 5200, z=0.5, keys=[{"t": 0, "rot": -12}, {"t": d, "rot": -11}])],
                                     sfx="pop"))

golpes(v, n=4, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-e-01-sol-redondo", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1301, "db": -13},
            claves=["redondo", "Sol", "bola", "natural", "millón", "kilómetros", "gira", "ecuador", "veinticinco", "días", "cintura", "Tierra",
                    "achatada", "polo", "cuarenta", "doce", "Hawái", "satélite", "NASA", "diámetros", "diez", "pelota", "metro", "pelo",
                    "cálculos", "nadie"],
            ep_extra={"sfx_bajo_voz": True})
