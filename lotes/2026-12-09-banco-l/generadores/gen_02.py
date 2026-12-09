"""02 · Los elefantes no pueden saltar — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-l.
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209l as C  # noqa: E402
from comun_1209l import *  # noqa: E402,F401,F403
import ilus_1209l  # noqa: E402

SVG = ilus_1209l.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
SAB = ["#7ab4e0", "#c8803a"]
LAB = ["#0e1426", "#0a0e1a"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
S = C.SUELO["bg_sabana"]


def ypz(n, suelo, alto, pie):
    """La y del centro de una pieza posada con PZ (para animar caídas con `cae`)."""
    w, h = C.dim(n)
    return suelo - alto / 2 + pie / h * alto


def sabana():
    return BG("bg_sabana")


def elefante(x, alto, d, keys=None, fps=3.0, z=0.5, suelo=S, rayos=False):
    """Elefante que camina: los dos fotogramas de las patas alternados, posado en el suelo."""
    if rayos or fps < 1:   # quieto: un solo fotograma
        return [PZ("elefante_rayos" if rayos else "elefante_a", x, suelo, alto, z=z, pie=20, keys=list(keys or []))]
    return flip(["elefante_a", "elefante_b"], d, fps, base=lambda n: PZ(n, x, suelo, alto, z=z, pie=20, keys=list(keys or [])))


def polvo_pies(xs, y, t0, d, z=0.55):
    out = []
    for i, x in enumerate(xs):
        ti = t0 + i * 0.25
        while ti < d:
            out.append(brillo(x, y, 90, "#e8c890", 0.45, z, keys=[{"t": 0, "op": 0}, {"t": ti, "op": 0, "escala": 0.4}, {"t": ti + 0.1, "op": 1}, {"t": ti + 0.6, "op": 0, "escala": 1.4}]))
            ti += 0.6
    return out


@v.plano(0, "gancho: un elefante enorme avanza pisando fuerte, levanta polvo y no despega ni una pata")
def _(d):
    return P(SAB, [sabana()] + elefante(540, 980, d, keys=[{"t": 0, "x": 760, "escala": 1.0}, {"t": d, "x": 470, "escala": 1.04, "ease": "suave"}], fps=4)
             + polvo_pies((320, 720), S - 10, 0.1, d)
             + [flecha([[60, S + 6], [1020, S + 6]], 0.0, 0.5, ROJO, 10, punta=False, z=0.6)],
             cam(1.1, 1.0, (540, 1050)), vineta=0.4, sfx=[(0.0, "golpe", -12), (0.5, "golpe", -14), (1.0, "golpe", -14), (0.2, "rumor", -18)], energia=0.7)


@v.plano(5, "ni siquiera un poquito: las patas de cerca; una flecha hacia arriba se tacha")
def _(d):
    return P(SAB, [sabana()] + elefante(540, 1500, d, keys=[{"t": 0, "x": 600}, {"t": d, "x": 500}], fps=5)
             + [flecha([[860, 1300], [860, 980]], 0.05, 0.35, LIMA, 14, z=0.7)] + tacha(860, 1130, 0.4, 120),
             cam(1.0, 1.05, (540, 1250)), "corte", hud=[cap(0.15, d - 0.05, "NI UN POCO", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(0.4, "zap", -18)])


@v.plano(9, "un elefante africano puede pesar seis toneladas: el elefante cae sobre la sabana y la tierra tiembla")
def _(d):
    return P(SAB, [sabana()] + elefante(540, 820, d, keys=cae(0.0, 0.55, ypz("elefante_a", S, 820, 20) - 500, ypz("elefante_a", S, 820, 20)) + [{"t": 0, "x": 540}], fps=0.5)
             + polvo_pies((300, 780), S, 0.2, min(d, 1.0)),
             cam(1.0, 1.04, (540, 1050), temblor=4), "corte",
             hud=[contador(0.1, d - 0.05, 0, 6, max(0.6, d * 0.5), " TONELADAS", tam=110, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.2, "golpe", -9), (0.25, "rumor", -14)], energia=0.8)


@v.plano(16, "como ochenta personas juntas: personas que se encienden una tras otra")
def _(d):
    return P(["#0a1030", "#141428"], [BG("bg_estadio_noche")] + gente(10, 10, 0.1, y=1180, ancho=130),
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "= 80 PERSONAS", "#141414", "#2ff3ffe6", 104, y=560)], sfx=[(0.1, "pop", -18), (0.4, "pop", -20)])


@v.plano(20, "y cuando corre a unos veinticuatro kilómetros por hora: el elefante cruza deprisa con líneas de velocidad")
def _(d):
    return P(SAB, [sabana()] + elefante(540, 760, d, keys=[{"t": 0, "x": 1100}, {"t": d, "x": 260, "ease": "lineal"}], fps=8)
             + lineas_vel(300, 1000, 2, "#fff2e0cc") + lineas_vel(280, 1200, 4, "#fff2e0cc") + polvo_pies((900, 600, 300), S, 0.0, d),
             cam(1.0, 1.04, (540, 1100), temblor=3), "corte",
             hud=[contador(0.1, d - 0.05, 0, 24, max(0.6, d * 0.5), " KM/H", tam=120, color="#141414", capsula="#5dff8ae6", y=600)], sfx=[(0.05, "whoosh", -14), (0.3, "golpe", -16)], energia=0.85)


@v.plano(29, "siempre deja al menos una pata en el suelo: las patas de cerca y un anillo en la pata que pisa")
def _(d):
    return P(SAB, [sabana()] + elefante(560, 1700, d, keys=[{"t": 0, "x": 640}, {"t": d, "x": 480}], fps=4, suelo=S + 120)
             + [senala(330, S + 90, 0.3, d - 0.05, 130, LIMA), flecha([[40, S + 126], [1040, S + 126]], 0.1, 0.5, LIMA, 8, punta=False, z=0.6)],
             cam(1.0, 1.04, (540, 1300)), "corte", hud=[cap(0.2, d - 0.05, "SIEMPRE 1 PATA", "#141414", "#5dff8ae6", 104, y=600)], sfx=[(0.3, "golpe", -16), (0.9, "golpe", -18)])


@v.plano(38, "nunca vuela, ni un instante: el elefante corre y una flecha de despegue se tacha")
def _(d):
    return P(SAB, [sabana()] + elefante(540, 760, d, keys=[{"t": 0, "x": 760}, {"t": d, "x": 360, "ease": "lineal"}], fps=7)
             + [flecha([[540, 1380], [540, 980]], 0.05, 0.35, ORO, 14, z=0.7)] + tacha(540, 1180, 0.45, 130),
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "NUNCA VUELA", "#ffffff", "#ff3d3de6", 110, y=600)], sfx=[(0.45, "zap", -18)])


def hipo(x0, x1, d, alto=520, y_suelo=S, z=0.5, fps=6.0, sube=150):
    """Hipopótamo que corre y despega: sube y baja en cada zancada; su sombra se queda en el suelo."""
    ks, t, k = [], 0.0, 0
    paso = 1.0 / fps
    while t <= d + paso:
        u = min(t / d, 1)
        ks.append({"t": round(t, 3), "x": x0 + (x1 - x0) * u, "y": y_suelo - alto * 0.42 - (sube if k % 2 == 0 else 20), "ease": "suave"})
        t += paso
        k += 1
    sombra = {"tipo": "forma", "forma": "elipse", "ancho": alto * 1.3, "alto": 50, "relleno": "#3a2410", "op_relleno": 0.4, "x": x0, "y": y_suelo, "z": z - 0.02,
              "keys": [{"t": 0, "x": x0}, {"t": d, "x": x1, "ease": "lineal"}]}
    return [sombra] + flip(["hipo_a", "hipo_b"], d, fps, base=lambda n: OB(n, x0, y_suelo, alto * 1100 / 640, z=z, keys=list(ks)))


@v.plano(43, "el hipopótamo, que también pesa mucho: un hipopótamo entra corriendo por la sabana")
def _(d):
    return P(SAB, [BG("bg_amanecer")] + hipo(-150, 700, d, 460, y_suelo=C.SUELO["bg_amanecer"] + 60, fps=5, sube=110),
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "HIPOPÓTAMO", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.2, "golpe", -18), (0.6, "golpe", -18)])


@v.plano(49, "sí despega las cuatro patas al correr: el hipopótamo vuela un instante, con su sombra separada del suelo")
def _(d):
    sn = C.SUELO["bg_amanecer"] + 60
    return P(SAB, [BG("bg_amanecer")] + hipo(300, 760, d, 620, y_suelo=sn, fps=3.5, sube=200)
             + [flecha([[160, sn + 10], [160, sn - 220]], 0.2, 0.5, LIMA, 10, z=0.6)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "¡DESPEGA!", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.3, "whoosh", -16)])


@v.plano(56, "¿entonces qué le pasa al elefante?: su cabeza de cerca y una interrogación")
def _(d):
    return P(SAB, [sabana()] + elefante(400, 1300, d, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.03}], fps=0.4),
             cam(1.1, 1.2, (700, 900)), "corte", hud=[cap(0.15, d - 0.05, "¿QUÉ LE PASA?", "#141414", "#ff3df2e6", 104, y=600)], sfx=[(0.15, "pop", -18)])


@v.plano(62, "mira sus patas: son columnas: aparecen columnas de piedra junto a cada pata")
def _(d):
    els = [sabana()] + elefante(540, 1100, d, fps=0.4)
    for i, x in enumerate((180, 900)):
        els.append(PZ("pilar", x, S + 10, 560, z=0.6, pie=10, keys=cae(0.25 + i * 0.15, 0.7 + i * 0.15, ypz("pilar", S + 10, 560, 10) - 900, ypz("pilar", S + 10, 560, 10)) + [{"t": 0, "x": x}]))
    return P(SAB, els, cam(1.0, 1.04, (540, 1200)), "corte", hud=[cap(0.3, d - 0.05, "COLUMNAS", "#141414", "#ffd23fe6", 120, y=600)],
             sfx=[(0.45, "golpe", -14), (0.6, "golpe", -14)])


@v.plano(67, "los huesos bajan rectos, uno encima de otro: el elefante se vuelve radiografía y se ven los huesos en columna")
def _(d):
    t = min(0.5, d * 0.3)
    return P(LAB, [BG("bg_laboratorio"), PZ("elefante_a", 540, 1500, 980, z=0.5, pie=20, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0}]),
                   PZ("elefante_rayos", 540, 1500, 980, z=0.51, pie=20, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}]),
                   flecha([[330, 1080], [330, 1440]], t + 0.1, t + 0.6, CIAN, 8, z=0.6), flecha([[770, 1080], [770, 1440]], t + 0.2, t + 0.7, CIAN, 8, z=0.6)],
             cam(1.0, 1.06, (540, 1250)), "corte", hud=[cap(t, d - 0.05, "HUESOS RECTOS", "#141414", "#2ff3ffe6", 104, y=600)], sfx=[(t, "zap", -16)])


@v.plano(75, "para aguantar el peso, no para impulsarse: la pata abierta; el peso empuja hacia abajo")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), OB("pata_corte", 540, 1150, 520, z=0.5, keys=aparece(0.0, 0.3)),
                   flecha([[540, 640], [540, 770]], 0.2, 0.6, ROJO, 18, z=0.6), flecha([[850, 1300], [850, 900]], 0.6, 0.9, LIMA, 12, z=0.6)] + tacha(850, 1100, 1.0, 110),
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "PESO", "#ffffff", "#ff3d3de6", 130, y=560)], sfx=[(0.3, "golpe", -16), (1.0, "zap", -18)])


@v.plano(82, "los tobillos casi no se doblan: el tobillo de cerca y una flecha curva que se tacha")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), OB("pata_corte", 540, 1000, 720, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": 0.4, "rot": -3}, {"t": 0.7, "rot": 0, "ease": "rebote"}]),
                   flecha([[780, 1150], [860, 1300], [800, 1450]], 0.1, 0.5, MAG, 10, z=0.6)] + tacha(820, 1300, 0.6, 90),
             cam(1.1, 1.18, (560, 1250)), "corte", hud=[cap(0.1, d - 0.05, "TOBILLOS", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.6, "zap", -18)])


@v.plano(88, "los músculos de la parte baja de la pata son débiles: una barra de fuerza que apenas sube")
def _(d):
    return P(SAB, [sabana()] + elefante(380, 1300, d, fps=0.4)
             + [{"tipo": "barra", "ancho": 120, "alto": 560, "vertical": True, "color": "#ff3d3d", "fondo": "#ffffff66", "x": 900, "y": 1120, "z": 0.7,
                 "keys": [{"t": 0, "progreso": 0}, {"t": 0.6, "progreso": 0.15, "ease": "salida"}, {"t": d, "progreso": 0.12}]},
                senala(300, 1250, 0.3, d - 0.05, 120, ROJO)],
             cam(1.0, 1.05, (560, 1200)), "corte", hud=[cap(0.15, d - 0.05, "MÚSCULOS DÉBILES", "#ffffff", "#ff3d3de6", 92, y=600)], sfx=[(0.2, "subida", -20)])


@v.plano(100, "además camina de puntillas: la pata abierta y un anillo en las puntas de los dedos")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), OB("pata_corte", 540, 1150, 620, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                   senala(470, 1580, 0.25, d - 0.05, 120, LIMA)],
             cam(1.0, 1.08, (520, 1350)), "corte", hud=[cap(0.15, d - 0.05, "DE PUNTILLAS", "#141414", "#5dff8ae6", 104, y=600)], sfx=[(0.25, "ding", -18)])


@v.plano(104, "sobre un cojín blando que le hace de tacón: el cojín amarillo se aprieta y vuelve")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), OB("pata_corte", 540, 1050, 760, z=0.5, keys=[{"t": 0, "ey": 1.0}, {"t": 0.35, "ey": 0.96, "ease": "salida"}, {"t": 0.7, "ey": 1.0, "ease": "elastico"}]),
                   senala(570, 1600, 0.2, d - 0.05, 150, ORO)],
             cam(1.15, 1.25, (560, 1450)), "corte", hud=[cap(0.15, d - 0.05, "COJÍN = TACÓN", "#141414", "#ffd23fe6", 104, y=600)], sfx=[(0.35, "pop", -18)])


@v.plano(113, "para saltar hacen falta resortes: un muelle se comprime y rebota")
def _(d):
    ks = [{"t": 0, "ey": 1.0, "y": 1100}]
    t, k = 0.0, 0
    while t < d:
        ks.append({"t": round(t + 0.2, 3), "ey": 0.6 if k % 2 == 0 else 1.1, "y": 1240 if k % 2 == 0 else 1040, "ease": "suave"})
        t += 0.3
        k += 1
    return P(LAB, [BG("bg_laboratorio"), OB("resorte", 540, 1100, 300, z=0.5, keys=ks), brillo(540, 1100, 300, CIAN, 0.3, 0.4, pulso=[0.1, 0.6])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "RESORTES", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.2, "pop", -20), (0.5, "pop", -22)])


@v.plano(118, "y sus cuatro patas son pilares: cuatro columnas caen en fila y se quedan clavadas")
def _(d):
    els = [sabana()]
    for i, x in enumerate((180, 420, 660, 900)):
        ti = 0.05 + i * min(0.15, d / 8)
        els.append(PZ("pilar", x, S + 20, 620, z=0.5, pie=10, keys=cae(ti, ti + 0.4, ypz("pilar", S + 20, 620, 10) - 1000, ypz("pilar", S + 20, 620, 10)) + [{"t": 0, "x": x}]))
    return P(SAB, els, cam(1.0, 1.04, (540, 1150), temblor=2), "corte", hud=[cap(0.35, d - 0.05, "4 PILARES", "#141414", "#ffd23fe6", 120, y=600)],
             sfx=[(0.2, "golpe", -14), (0.35, "golpe", -14), (0.5, "golpe", -14), (0.65, "golpe", -14)])


@v.plano(124, "¿y para qué arriesgarse?: el elefante tranquilo pasa sin prisa")
def _(d):
    return P(SAB, [sabana()] + elefante(540, 840, d, keys=[{"t": 0, "x": 640}, {"t": d, "x": 440, "ease": "lineal"}], fps=2.5),
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "¿PARA QUÉ?", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.2, "golpe", -20)])


@v.plano(128, "si saltara, al caer con seis toneladas podría romperse una pata: la pata abierta tiembla y le sale una grieta roja")
def _(d):
    t = max(0.5, d * 0.5)
    return P(LAB, [BG("bg_laboratorio"), OB("pata_corte", 540, 1100, 640, z=0.5, keys=cae(0.0, 0.4, 700, 1100) + tiembla(540, 1100, t, t + 0.4, 10, 0.04)),
                   flecha([[520, 700], [570, 780], [500, 860], [580, 940], [520, 1020]], t, t + 0.25, ROJO, 12, punta=False, z=0.6)],
             cam(1.0, 1.06, (540, 1050), temblor=3), "corte",
             hud=[cap(0.1, t - 0.05, "6 TONELADAS", "#141414", "#ffd23fe6", 104, y=560), cap(t, d - 0.05, "¡CRAC!", "#ffffff", "#ff3d3de6", 130, y=560)],
             sfx=[(0.15, "golpe", -10), (t, "zap", -14)], energia=0.8)


@v.plano(139, "tú sí puedes saltar: una persona salta alegre en la sabana")
def _(d):
    ks, SA = [], 1560
    t, k = 0.0, 0
    while t <= d:
        ks.append({"t": round(t, 3), "y": SA - 300 if k % 2 == 0 else SA - 520, "ease": "suave"})
        t += 0.35
        k += 1
    return P(SAB, [BG("bg_playa_verano"), OB("voluntario_2", 540, SA - 300, 260, z=0.5, keys=ks),
                   {"tipo": "forma", "forma": "elipse", "ancho": 200, "alto": 40, "relleno": "#1a1010", "op_relleno": 0.35, "x": 540, "y": SA + 10, "z": 0.45}],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "TÚ SÍ", "#141414", "#5dff8ae6", 130, y=560)], sfx=[(0.35, "pop", -18), (0.7, "pop", -20)])


@v.plano(143, "¿lo sabías? (bucle): el elefante enorme sigue avanzando, pisando fuerte")
def _(d):
    return P(SAB, [sabana()] + elefante(540, 980, d, keys=[{"t": 0, "x": 620}, {"t": d, "x": 520}], fps=4) + polvo_pies((320, 720), S - 10, 0.1, d),
             cam(1.0, 1.12, (540, 1050)), "corte", sfx=[(0.1, "golpe", -16)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(14, "micro: 6 toneladas, la pata pisa")(micro(SAB, lambda d: [sabana()] + elefante(540, 1700, d, fps=0.4, suelo=S + 150), "6 T", sfx="golpe", foco=(500, 1350)))
v.plano(25, "micro: 24 km/h")(micro(SAB, lambda d: [sabana()] + elefante(540, 1200, d, keys=[{"t": 0, "x": 700}, {"t": d, "x": 500}], fps=10), "24 KM/H", cap_f="#5dff8ae6", sfx="whoosh"))
v.plano(54, "micro: el hipopótamo en el aire")(micro(SAB, lambda d: [BG("bg_amanecer")] + hipo(500, 600, d, 700, y_suelo=C.SUELO["bg_amanecer"] + 60, fps=3, sube=220), "4 PATAS", cap_f="#5dff8ae6", sfx="whoosh"))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-09-banco-l-02-elefantes-no-saltan", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1292, "db": -13},
            claves=["elefante", "saltar", "poquito", "africano", "seis", "toneladas", "ochenta", "personas", "veinticuatro", "kilómetros", "pata",
                    "suelo", "vuela", "hipopótamo", "cuatro", "patas", "columnas", "huesos", "rectos", "peso", "tobillos", "músculos", "débiles",
                    "puntillas", "cojín", "tacón", "resortes", "pilares", "arriesgarse", "romperse", "Tú"],
            ep_extra={"sfx_bajo_voz": True})
