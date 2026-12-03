"""01 · Aquí llueve vidrio de lado (HD 189733 b) — método denso, estilo del vídeo largo. Lote 2026-12-03-tarde (Agente 20:00 (Jorge)).
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import math, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1203t as C  # noqa: E402
from comun_1203t import *  # noqa: E402,F401,F403
import ilus_1203t  # noqa: E402

SVG = ilus_1203t.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#02030a", "#0a1030"]
AZ = ["#020616", "#1f5ad0"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"


def orbita(cx, cy, rx, ry, color=CIAN, op=0.7, z=0.3):
    return {"tipo": "forma", "forma": "elipse", "ancho": rx * 2, "alto": ry * 2, "relleno": "#ffffff", "op_relleno": 0, "grosor": 5, "borde": color,
            "x": cx, "y": cy, "z": z, "keys": [{"t": 0, "op": op}]}


def en_orbita(cx, cy, rx, ry, a0, a1, d, n=16):
    return [{"t": round(d * i / n, 3), "x": cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             "y": cy - ry * math.sin(math.radians(a0 + (a1 - a0) * i / n)), "ease": "lineal"} for i in range(n + 1)]


def chorro(d, n=9, y0=700, y1=1700, z=0.6, sem=1, rapido=0.55, larga=False, t0=0.0):
    """Gotas de vidrio que cruzan la pantalla de derecha a izquierda (lluvia de lado); se repiten durante el plano."""
    import random
    r = random.Random(sem)
    els = []
    for i in range(n):
        y = r.uniform(y0, y1)
        ancho = r.uniform(170, 300) * (1.5 if larga else 1.0)
        dur = rapido * r.uniform(0.8, 1.3)
        t = t0 + r.uniform(-dur, dur * 0.6)
        ks = []
        while t < d + 0.1:
            ks += [{"t": round(max(t, 0), 3), "x": 1080 + ancho, "y": y, "op": 1}, {"t": round(t + dur, 3), "x": -ancho, "y": y + r.uniform(-30, 30), "ease": "lineal"}]
            t += dur + r.uniform(0.05, 0.4)
        els.append(OB("gota_vidrio_larga" if larga else "gota_vidrio", 1080 + ancho, y, ancho, z=z + i * 0.001, keys=ks))
    return els


@v.plano(0, "gancho: el planeta azul enorme entra girando y las gotas de vidrio le cruzan por delante, de lado")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("hd189", 540, 1150, 1000, z=0.4, keys=arranque(540, 1150, d, "derecha", 320, 60) + [{"t": 0, "rot": -10}, {"t": d, "rot": 8}]),
                     brillo(540, 1150, 620, "#2a7ad0", 0.4, 0.3)] + chorro(d, 10, 600, 1750, sem=3),
             cam(1.12, 1.0, (540, 1150)), vineta=0.35, sfx=[(0.0, "whoosh", -14), (0.25, "zap", -20)])


@v.plano(5, "y es azul, como la Tierra: la Tierra y el planeta, uno junto al otro, azules los dos")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("tierra_azul", 290, 1150, 420, z=0.5, keys=aparece(0.05, 0.35)),
                     OB("hd189", 790, 1150, 420, z=0.5, keys=aparece(0.25, 0.35) + [{"t": 0.3, "rot": 0}, {"t": d, "rot": 10}])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "AZUL", "#141414", "#2ff3ffe6", 130, y=600)], sfx=[(0.05, "pop", -18), (0.25, "pop", -18)])


@v.plano(11, "está a sesenta y tres años luz: un rayo sale de la Tierra pequeña y cruza hasta el planeta lejano")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("tierra_azul", 300, 1450, 220, z=0.5), OB("hd189", 780, 880, 180, z=0.5, keys=late(0.9, 2, 0.12)),
                     flecha([[390, 1380], [700, 950]], 0.1, max(0.7, d * 0.7), ORO, 10, disc=[24, 14], z=0.45)],
             cam(1.0, 1.04, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 63, max(0.6, d * 0.6), " AÑOS LUZ", miles=False, tam=110, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "zap", -18)])


@v.plano(18, "pero no te fíes: el planeta se acerca de golpe y un anillo rojo lo marca")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("hd189", 540, 1150, 900, z=0.5, keys=[{"t": 0, "escala": 0.7}, {"t": 0.35, "escala": 1.0, "ease": "golpe"}, {"t": d, "escala": 1.05}]),
                     senala(540, 1150, 0.3, d - 0.05, 470, ROJO)],
             cam(1.0, 1.06, (540, 1150), temblor=2), "corte", hud=[cap(0.25, d - 0.05, "¡OJO!", "#ffffff", "#ff3d3de6", 130, y=560)], sfx=[(0.3, "golpe", -14)])


@v.plano(22, "un gigante de gas del tamaño de Júpiter: el planeta y Júpiter juntos, del mismo tamaño")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("hd189", 300, 1150, 440, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 8}]),
                     OB("jupiter", 800, 1150, 440, z=0.5, keys=aparece(0.4, 0.4) + [{"t": 0.4, "rot": 0}, {"t": d, "rot": -6}]),
                     flecha([[300, 900], [300, 1400]], 0.6, 0.9, "#ffffff99", 6, punta=False, z=0.6), flecha([[800, 900], [800, 1400]], 0.7, 1.0, "#ffffff99", 6, punta=False, z=0.6)],
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.5, d - 0.05, "= JÚPITER", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.4, "pop", -18)])


@v.plano(31, "da la vuelta a su estrella en poco más de dos días: el planeta corre por una órbita pequeñísima")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), *sol(540, 1150, 150, z=0.4), orbita(540, 1150, 330, 150, LIMA, 0.6),
                     OB("hd189", 870, 1150, 120, z=0.5, keys=en_orbita(540, 1150, 330, 150, 0, 540, d, 24))],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.2, d - 0.05, 0, 2, max(0.6, d * 0.6), " DÍAS", miles=False, tam=130, color="#141414", capsula="#5dff8ae6", y=600)], sfx=[(0.1, "whoosh", -18)])


@v.plano(44, "tan cerca que siempre le enseña la misma cara: la estrella a la izquierda, el planeta con su cara de día siempre hacia ella")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), *sol(60, 1150, 260, z=0.4), OB("hd189_dianoche", 720, 1150, 640, z=0.5, keys=[{"t": 0, "y": 1180}, {"t": d, "y": 1120, "ease": "suave"}]),
                     flecha([[330, 1150], [400, 1150]], 0.2, 0.6, ORO, 10, z=0.55)],
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "MISMA CARA", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.2, "brillo", -18)])


@v.plano(54, "un lado de día eterno: se marca la mitad iluminada")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), *sol(-80, 1150, 260, z=0.4), OB("hd189_dianoche", 600, 1150, 900, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                     senala(450, 1150, 0.15, d - 0.05, 170, ORO)],
             cam(1.0, 1.05, (480, 1150)), "corte", hud=[cap(0.15, d - 0.05, "DÍA", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.15, "ding", -18)])


@v.plano(59, "y otro de noche eterna: se marca la mitad oscura")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), *sol(-80, 1150, 260, z=0.4), OB("hd189_dianoche", 600, 1150, 900, z=0.5, keys=[{"t": 0, "escala": 1.04}, {"t": d, "escala": 1.08}]),
                     senala(790, 1150, 0.15, d - 0.05, 170, MAG)],
             cam(1.0, 1.05, (700, 1150)), "corte", hud=[cap(0.15, d - 0.05, "NOCHE", "#ffffff", "#ff3df2e6", 130, y=600)], sfx=[(0.15, "senal", -18)])


@v.plano(64, "en el lado de día pasa de mil grados: el termómetro sube al rojo bajo la estrella enorme")
def _(d):
    return P(AZ, [BG("bg_hd189"), OB("termometro", 760, 1150, 230, z=0.6, keys=aparece(0.05, 0.35) + late(0.9, 3, 0.08, 0.25)),
                  brillo(760, 1450, 200, "#ff5a2a", 0.6, 0.55, pulso=[0.15, 0.5])],
             cam(1.0, 1.05, (600, 1250)), "corte",
             hud=[contador(0.15, d - 0.05, 0, 1000, max(0.6, d * 0.6), " °C", tam=130, color="#ffffff", capsula="#ff3d3de6", y=600)], sfx=[(0.15, "subida", -18)])


@v.plano(73, "¿y ese azul?: una lupa recorre el planeta")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("hd189", 540, 1150, 900, z=0.4, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 6}]),
                     OB("lupa", 540, 1100, 440, z=0.6, keys=[{"t": 0, "x": 300, "y": 1300}, {"t": d, "x": 760, "y": 980, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "¿AZUL?", "#141414", "#2ff3ffe6", 130, y=560)], sfx=[(0.1, "roce", -18)])


@v.plano(76, "no es agua: una gota de agua cae y se tacha")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("gota", 540, 1150, 360, z=0.5, keys=cae(0.0, min(0.6, d * 0.5), 800, 1150))] + tacha(540, 1150, min(0.55, d * 0.45), 200),
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "AGUA", "#141414", "#ffffffe6", 120, y=560)], sfx=[(0.3, "agua", -16), (0.55, "zap", -16)])


@v.plano(79, "son nubes con granitos de silicato: la nube alta brilla y un granito sale grande")
def _(d):
    return P(AZ, [BG("bg_hd189"), OB("nube_silicato", 540, 1050, 1000, z=0.45, keys=[{"t": 0, "x": 560}, {"t": d, "x": 510, "ease": "suave"}]),
                  OB("grano_silicato", 760, 1350, 300, z=0.6, keys=aparece(0.5, 0.4) + [{"t": 0.5, "rot": 0}, {"t": d, "rot": 40}]),
                  flecha([[620, 1140], [720, 1230]], 0.45, 0.75, CIAN, 8, z=0.55)],
             cam(1.0, 1.05, (560, 1150)), "corte", hud=[cap(0.6, d - 0.05, "SILICATO", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.5, "brillo", -16)])


@v.plano(85, "lo mismo de lo que está hecho el vidrio: el granito se convierte en un vaso de cristal")
def _(d):
    t = min(0.7, d * 0.4)
    return P(EST if False else ["#1a1c2a", "#06060e"], [BG("bg_cocina"), OB("grano_silicato", 300, 1150, 260, z=0.55, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 60}]),
                                                         flecha([[460, 1150], [600, 1150]], 0.1, t, CIAN, 12, z=0.6),
                                                         PZ("vaso", 800, SUELO["bg_cocina"], 520, z=0.55, keys=aparece(t, 0.4))],
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(t, d - 0.05, "VIDRIO", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(t, "ding", -16)])


@v.plano(94, "con ese calor se forman gotitas de vidrio: en el cielo azul aparecen gotas que brillan")
def _(d):
    import random
    r = random.Random(7)
    els = [BG("bg_hd189")]
    for i in range(7):
        x, y = r.uniform(200, 900), r.uniform(800, 1600)
        ti = 0.1 + i * 0.12
        els.append(OB("gota_vidrio", x, y, r.uniform(180, 260), z=0.5 + i * 0.001, keys=aparece(ti, 0.35) + [{"t": ti, "x": x}, {"t": d, "x": x - 60, "ease": "suave"}]))
        els.append(brillo(x + 60, y, 60, CIAN, 0.5, 0.49, keys=[{"t": ti, "op": 0}, {"t": ti + 0.15, "op": 0.8}]))
    return P(AZ, els, cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.2, d - 0.05, "GOTAS DE VIDRIO", "#141414", "#2ff3ffe6", 100, y=560)], sfx=[(0.1, "brillo", -18), (0.5, "brillo", -20)])


@v.plano(102, "que desvían sobre todo la luz azul: un rayo blanco entra en una gota y salen rayos azules hacia todos lados")
def _(d):
    t = min(0.6, d * 0.35)
    rayos = [flecha([[560, 1150], [560 + 420 * math.cos(math.radians(a)), 1150 + 420 * math.sin(math.radians(a))]], t, t + 0.4, CIAN, 10, z=0.55) for a in (-80, -30, 20, 70, 140, 200)]
    return P(NEGRO, [BG("bg_via_lactea"), *sol(-60, 1150, 200, z=0.4), flecha([[160, 1150], [480, 1150]], 0.05, t, "#ffffff", 14, z=0.55),
                     OB("gota_vidrio", 560, 1150, 360, z=0.6, keys=late(t, 2, 0.1))] + rayos,
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(t + 0.1, d - 0.05, "LUZ AZUL", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(t, "zap", -16)])


@v.plano(109, "el viento sopla a más de siete mil kilómetros por hora: rachas y gotas que cruzan a toda velocidad")
def _(d):
    return P(AZ, [BG("bg_hd189")] + lineas_vel(700, 900, 3, "#cfefffaa") + lineas_vel(600, 1300, 5, "#cfefffaa") + lineas_vel(800, 1600, 7, "#cfefffaa")
             + chorro(d, 8, 700, 1700, sem=9, rapido=0.45),
             cam(1.0, 1.05, (540, 1150), temblor=3), "corte",
             hud=[contador(0.1, d - 0.05, 0, 7000, max(0.6, d * 0.6), " KM/H", tam=120, color="#141414", capsula="#2ff3ffe6", y=560)], sfx=[(0.1, "rumor", -14)])


@v.plano(121, "así que esa lluvia no cae: una gota que cae en vertical se para y se tacha")
def _(d):
    return P(AZ, [BG("bg_hd189"), OB("gota_vidrio", 540, 1100, 340, z=0.5, keys=[{"t": 0, "rot": -90, "y": 800}, {"t": min(0.6, d * 0.5), "y": 1100, "ease": "salida"}]),
                  flecha([[540, 1300], [540, 1600]], 0.1, 0.4, "#ffffff", 12, z=0.55)] + tacha(540, 1450, min(0.6, d * 0.5), 140),
             cam(1.0, 1.04, (540, 1250)), "corte", sfx=[(0.5, "zap", -16)])


@v.plano(127, "sale disparada de lado: la lluvia de vidrio cruza la pantalla en horizontal a toda velocidad")
def _(d):
    return P(AZ, [BG("bg_hd189")] + chorro(d, 14, 500, 1800, sem=12, rapido=0.32, larga=True),
             cam(1.08, 1.0, (540, 1150), temblor=4), "corte", hud=[cap(0.1, d - 0.05, "DE LADO", "#141414", "#ffd23fe6", 130, y=560)],
             sfx=[(0.0, "whoosh", -12), (0.05, "impacto", -16)], energia=0.9)


@v.plano(131, "su color se descubrió en dos mil trece: el telescopio espacial gira despacio en el espacio")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("hubble_esp", 540, 1150, 760, z=0.5, keys=arranque(540, 1150, d, "abajo", 220, 40) + [{"t": 0, "rot": -12}, {"t": d, "rot": 6}])],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 1990, 2013, max(0.5, d * 0.5), "", miles=False, tam=150, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "senal", -18)])


@v.plano(141, "con el telescopio Hubble: del telescopio sale una línea hasta un puntito azul lejano")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("hubble_esp", 300, 1350, 420, z=0.5, keys=[{"t": 0, "rot": 20}, {"t": d, "rot": 24}]),
                     flecha([[400, 1200], [800, 820]], 0.1, min(0.6, d * 0.5), CIAN, 8, disc=[20, 14], z=0.55),
                     OB("hd189", 850, 780, 110, z=0.5, keys=late(0.5, 2, 0.2)), brillo(850, 780, 90, CIAN, 0.6, 0.49, pulso=[0.1, 1.0])],
             cam(1.0, 1.04, (560, 1100)), "corte", hud=[cap(0.15, d - 0.05, "HUBBLE", "#141414", "#ffffffe6", 120, y=560)], sfx=[(0.1, "senal", -18)])


@v.plano(143, "¿te irías de vacaciones allí? (bucle): una maleta vuela hacia el planeta enorme y la lluvia de vidrio la cruza")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("hd189", 540, 1150, 1000, z=0.4, keys=[{"t": 0, "x": 600, "rot": 8}, {"t": d, "x": 540, "rot": -10, "ease": "suave"}]),
                     OB("maleta", 540, 1400, 320, z=0.6, keys=[{"t": 0, "x": 200, "y": 1600, "rot": -20}, {"t": d, "x": 700, "y": 1250, "rot": 15, "ease": "suave"}])]
             + chorro(d, 9, 600, 1750, sem=3),
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "¿TE IRÍAS?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "whoosh", -16)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.2, 1.35, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(71, "micro: mil grados")(micro(AZ, lambda d: [BG("bg_hd189"), *sol(300, 1300, 260, z=0.4)], "1.000 °C", "#ffffff", "#ff3d3de6", "golpe", foco=(400, 1250)))
v.plano(118, "micro: km/h")(micro(AZ, lambda d: [BG("bg_hd189")] + chorro(d, 6, 900, 1500, sem=4, rapido=0.3, larga=True), "7.000 KM/H", cap_f="#2ff3ffe6", sfx="whoosh", foco=(540, 1150)))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v)
v.construir("2026-12-03-tarde-01-llueve-vidrio", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1301, "db": -13},
            claves=["llueve", "vidrio", "lado", "azul", "Tierra", "sesenta", "tres", "luz", "gigante", "gas", "Júpiter", "estrella", "dos", "días",
                    "cara", "día", "noche", "eterna", "mil", "grados", "agua", "nubes", "silicato", "gotitas", "viento", "siete", "kilómetros",
                    "lluvia", "disparada", "trece", "Hubble", "vacaciones"],
            ep_extra={"sfx_bajo_voz": True})
