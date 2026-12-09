"""02 · Respira por la cola (la tortuga del río Fitzroy) — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-h.
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209h as C  # noqa: E402
from comun_1209h import *  # noqa: E402,F401,F403
import ilus_1209h  # noqa: E402

SVG = ilus_1209h.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
RIO = ["#2e8a8a", "#0a2e32"]
CIELO = ["#3a8ad8", "#123a32"]
CARNE = ["#6a1e1a", "#2a0806"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"


def fondo():
    return BG("bg_rio_fondo")


def nada(x, y, ancho, d, keys=None, gris=False, fps=3.5, z=0.5):
    """La tortuga nadando: las dos poses de las patas alternadas, con las `keys` de movimiento comunes."""
    b = "tortuga_gris" if gris else "tortuga"
    return flip([f"{b}_a", f"{b}_b"], d, fps, base=lambda n: OB(n, x, y, ancho, z=z, keys=list(keys or [])))


def burbujas(area, n=24, sem=1, z=0.8, vel=(0, -60)):
    return {"tipo": "particulas", "clase": "burbujas", "color": "#dffcff", "area": list(area), "n": n, "tam": [4, 12], "vel": list(vel), "z": z, "semilla": sem}


def corriente(x0, y0, x1, y1, t0, d, color=CIAN, cada=0.35):
    """Flechas finas que entran una y otra vez (el agua que bombea)."""
    out, t = [], t0
    while t < d - 0.3:
        out.append(flecha([[x0, y0], [(x0 + x1) / 2, (y0 + y1) / 2 - 20], [x1, y1]], t, t + 0.3, color, 7, z=0.7))
        t += cada
    return out


def plancton(sem=2):
    return {"tipo": "particulas", "clase": "polvo", "color": "#c8f0e0", "area": [0, 300, 1080, 1600], "n": 40, "tam": [2, 5], "vel": [12, -6], "z": 0.85, "semilla": sem}


@v.plano(0, "gancho: una tortuga enorme cruza nadando y el agua le entra por la cola")
def _(d):
    return P(RIO, [fondo(), plancton(1)] + nada(600, 1100, 1500, d, keys=arranque(600, 1100, d, "izquierda", 300, 40))
             + [brillo(250, 1180, 120, CIAN, 0.6, 0.6, pulso=[0.25, 0.5])] + corriente(10, 1260, 200, 1185, 0.1, d),
             cam(1.1, 1.0, (520, 1100)), vineta=0.5, sfx=[(0.0, "agua", -14), (0.3, "whoosh", -18)])


@v.plano(4, "bueno, casi: la cola de cerca con un anillo")
def _(d):
    return P(RIO, [fondo(), plancton(2)] + nada(700, 1100, 1500, d, keys=[{"t": 0, "x": 700}, {"t": d, "x": 740}])
             + [senala(305, 1190, 0.1, d - 0.05, 90, ORO)],
             cam(1.35, 1.45, (360, 1150)), "corte", hud=[cap(0.1, d - 0.05, "CASI", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(6, "esta tortuga solo vive en un río de Australia: el mapa aparece y el río se enciende")
def _(d):
    return P(["#0a2a4a", "#04101e"], [BG("bg_via_lactea"), OB("mapa_australia", 540, 1080, 900, z=0.45, keys=aparece(0.0, 0.4) + [{"t": 0.4, "rot": 0}, {"t": d, "rot": 2}]),
                                    brillo(812, 1063, 70, CIAN, 0.9, 0.5, pulso=[0.2, 0.5], keys=[{"t": 0, "op": 0}, {"t": 0.5, "op": 1}]),
                                    senala(812, 1063, 0.5, d - 0.05, 90, CIAN)],
             cam(1.0, 1.08, (640, 1060)), "corte", hud=[cap(0.2, d - 0.05, "AUSTRALIA", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.5, "ding", -18)])


@v.plano(15, "el Fitzroy: el río visto desde la orilla y una cabeza que se asoma")
def _(d):
    return P(CIELO, [BG("bg_rio_orilla")] + lineas_vel(700, 1500, 2, "#c8f0e0aa")
             + [OB("tortuga_a", 600, 1330, 760, z=0.5, keys=[{"t": 0, "y": 1420}, {"t": min(0.6, d * 0.5), "y": 1310, "ease": "salida"}, {"t": d, "x": 640}])],
             cam(1.0, 1.05, (560, 1200)), "corte", hud=[cap(0.03, d - 0.05, "RÍO FITZROY", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.1, "agua", -18)])


@v.plano(17, "¿su truco?: la tortuga quieta en el fondo y una interrogación")
def _(d):
    return P(RIO, [fondo(), plancton(3), OB("tortuga_a", 560, 1420, 900, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": -2, "escala": 1.03}])],
             cam(1.0, 1.06, (540, 1300)), "corte", hud=[cap(0.03, d - 0.05, "¿SU TRUCO?", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(19, "bajo el agua bombea agua por la cloaca: la tortuga en sección, el agua entra y sale por detrás")
def _(d):
    return P(RIO, [fondo(), OB("tortuga_corte", 600, 1100, 1150, z=0.5, keys=[{"t": 0, "escala": 0.96}, {"t": d, "escala": 1.02}])]
             + corriente(-20, 1260, 220, 1170, 0.15, d) + [burbujas((0, 1050, 300, 1300), 12, 4)],
             cam(1.0, 1.08, (460, 1120)), "corte", hud=[cap(0.15, d - 0.05, "BOMBEA AGUA", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.1, "agua", -16)])


@v.plano(27, "la abertura que tiene bajo la cola: primer plano de la cloaca señalada")
def _(d):
    return P(RIO, [fondo(), OB("tortuga_corte", 760, 1100, 1700, z=0.5), senala(330, 1190, 0.1, d - 0.05, 70, ORO),
                   flecha([[200, 900], [300, 1130]], 0.15, 0.5, ORO, 8, z=0.7)],
             cam(1.3, 1.4, (380, 1120)), "corte", hud=[cap(0.15, d - 0.05, "CLOACA", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.15, "tic", -18)])


@v.plano(34, "dentro tiene dos bolsas: las dos bursas laten dentro del caparazón")
def _(d):
    return P(RIO, [fondo(), OB("tortuga_corte", 760, 1100, 1700, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.03}]),
                   senala(454, 1049, 0.1, d - 0.05, 140, CIAN), senala(505, 1137, 0.3, d - 0.05, 115, CIAN)],
             cam(1.25, 1.35, (520, 1080)), "corte", hud=[cap(0.15, d - 0.05, "2 BOLSAS", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.1, "pop", -18), (0.3, "pop", -18)])


@v.plano(40, "forradas de diminutas papilas, como branquias: el interior de la bolsa lleno de papilas que se mecen")
def _(d):
    return P(CARNE, [OB("papilas", 540, 1100, 1250, z=0.4, keys=[{"t": 0, "escala": 1.1, "ex": 1.0}, {"t": d * 0.5, "ex": 1.03, "ease": "suave"}, {"t": d, "escala": 1.0, "ex": 1.0, "ease": "suave"}]),
                     burbujas((100, 700, 980, 1500), 18, 5, vel=(20, -30))],
             cam(1.0, 1.06, (540, 1100)), "desenfoque", hud=[cap(0.15, d - 0.05, "PAPILAS", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.05, "whoosh", -18), (0.2, "agua", -22)])


@v.plano(44, "el oxígeno del agua pasa a la sangre: burbujas azules que entran en las papilas y se vuelven rojas")
def _(d):
    els = [OB("papilas", 540, 1150, 1400, z=0.4, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.06}])]
    for i, x in enumerate((260, 440, 620, 800)):
        t0 = 0.1 + i * 0.2
        els += [{"tipo": "forma", "forma": "circulo", "radio": 22, "relleno": "#7ad8ff", "x": x, "y": 700, "z": 0.7,
                 "keys": [{"t": 0, "op": 0}, {"t": t0, "op": 1, "y": 700}, {"t": t0 + 0.8, "y": 1080, "op": 1, "ease": "suave"}, {"t": t0 + 1.0, "op": 0}]},
                {"tipo": "forma", "forma": "circulo", "radio": 18, "relleno": "#ff4a4a", "x": x, "y": 1080, "z": 0.7,
                 "keys": [{"t": 0, "op": 0}, {"t": t0 + 0.85, "op": 0}, {"t": t0 + 0.95, "op": 1}, {"t": d, "y": 1300}]}]
    els.append(flecha([[150, 640], [150, 1100]], 0.1, 0.6, CIAN, 9, z=0.8))
    return P(CARNE, els, cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "OXÍGENO", "#141414", "#2ff3ffe6", 120, y=560)],
             sfx=[(0.3 + i * 0.2, "pop", -24) for i in range(4)])


@v.plano(53, "hasta el setenta por ciento del oxígeno: una barra que se llena junto a la tortuga")
def _(d):
    return P(RIO, [fondo(), plancton(4)] + nada(560, 1250, 900, d, keys=[{"t": 0, "x": 520}, {"t": d, "x": 600}])
             + [{"tipo": "barra", "ancho": 800, "alto": 70, "x": 540, "y": 860, "z": 0.7, "color": CIAN, "fondo": "#00000088",
                 "keys": [{"t": 0, "progreso": 0.0}, {"t": max(0.7, d * 0.6), "progreso": 0.7, "ease": "salida"}]}],
             cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 70, max(0.7, d * 0.6), " %", tam=140, color="#141414", capsula="#2ff3ffe6", y=600)],
             sfx=[(0.1, "subida", -18)])


@v.plano(64, "¿y para qué le sirve?: la tortuga se posa en la grava del fondo")
def _(d):
    return P(RIO, [fondo(), plancton(5), OB("tortuga_b", 560, 1300, 820, z=0.5, keys=cae(0.0, min(0.8, d * 0.6), 1150, 1420, 0.06))],
             cam(1.0, 1.05, (540, 1300)), "corte", hud=[cap(0.1, d - 0.05, "¿PARA QUÉ?", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.3, "golpe", -22)])


@v.plano(69, "para no tener que subir a respirar: flecha hacia la superficie que se tacha")
def _(d):
    return P(RIO, [fondo(), plancton(6), OB("tortuga_a", 560, 1420, 760, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.02}]),
                   flecha([[560, 1260], [560, 520]], 0.05, 0.45, "#ffffffcc", 10, z=0.7)] + tacha(560, 880, 0.5, 120),
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.4, d - 0.05, "SIN SUBIR", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.5, "zap", -18)])


@v.plano(76, "en un estudio en el río, más de diez horas: un reloj que corre mientras la tortuga sigue abajo")
def _(d):
    return P(RIO, [fondo(), plancton(7), OB("tortuga_a", 760, 1430, 560, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 2}])]
             + reloj(380, 1080, 440, 9, 0, 19, 0, 0.1, d - 0.1, z=0.6),
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 10, max(0.7, d * 0.6), " HORAS", contar_prefijo="+", tam=120, color="#141414", capsula="#5dff8ae6", y=600)],
             sfx=[(0.1, "tictac", -20, {"dur": 1.4})])


@v.plano(93, "otra tortuga del mismo río apenas aguantaba una hora: una tortuga gris sube a la superficie")
def _(d):
    return P(RIO, [fondo(), plancton(8)] + nada(560, 1200, 700, d, gris=True, fps=6, keys=[{"t": 0, "x": 560, "y": 1300, "rot": -30}, {"t": d, "x": 660, "y": 880, "rot": -40, "ease": "suave"}])
             + [burbujas((440, 500, 760, 1200), 16, 9)],
             cam(1.0, 1.04, (560, 1000)), "corte", hud=[cap(0.15, d - 0.05, "1 HORA", "#ffffff", "#ff3d3de6", 130, y=560)], sfx=[(0.1, "agua", -18)])


@v.plano(102, "pero tiene un problema: el agua se enturbia")
def _(d):
    return P(RIO, [fondo(), OB("tortuga_a", 560, 1420, 760, z=0.5),
                   {"tipo": "forma", "forma": "rect", "ancho": 1200, "alto": 2000, "relleno": "#6a5030", "x": 540, "y": 960, "z": 0.8,
                    "keys": [{"t": 0, "op": 0}, {"t": d, "op": 0.45}]}],
             cam(1.0, 1.05, (540, 1250)), "corte", hud=[cap(0.1, d - 0.05, "PERO…", "#ffffff", "#ff3d3de6", 130, y=600)], sfx=[(0.1, "impacto", -16)], energia=0.4)


@v.plano(106, "solo funciona en agua limpia y que corra: el río corre rápido y transparente")
def _(d):
    return P(RIO, [fondo(), {"tipo": "particulas", "clase": "polvo", "color": "#e8fff8", "area": [0, 400, 1080, 1500], "n": 60, "tam": [2, 6], "vel": [220, 0], "z": 0.85, "semilla": 9}]
             + nada(560, 1250, 820, d, keys=[{"t": 0, "x": 540}, {"t": d, "x": 520}]) + lineas_vel(300, 800, 4, "#e8fff8aa") + lineas_vel(500, 1000, 6, "#e8fff8aa"),
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "AGUA QUE CORRE", "#141414", "#5dff8ae6", 100, y=600)], sfx=[(0.1, "agua", -15)])


@v.plano(114, "las presas: un muro de hormigón corta el río")
def _(d):
    return P(CIELO, [BG("bg_rio_orilla"), OB("presa", 540, 1180, 1180, z=0.5, keys=[{"t": 0, "y": 1600}, {"t": min(0.6, d * 0.5), "y": 1180, "ease": "salida"}])],
             cam(1.0, 1.05, (540, 1250)), "corte", hud=[cap(0.15, d - 0.05, "PRESAS", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(0.3, "golpe", -14)])


@v.plano(118, "y el barro le quitan ese oxígeno: nube marrón que tapa las papilas")
def _(d):
    return P(RIO, [fondo(), OB("tortuga_a", 560, 1380, 820, z=0.5, keys=[{"t": 0, "op": 1}, {"t": d, "op": 0.6}]),
                   {"tipo": "particulas", "clase": "polvo", "color": "#8a6a3a", "area": [0, 900, 1080, 1700], "n": 120, "tam": [8, 22], "vel": [30, -25], "z": 0.8, "semilla": 3},
                   {"tipo": "forma", "forma": "rect", "ancho": 1200, "alto": 2000, "relleno": "#5a4020", "x": 540, "y": 960, "z": 0.75, "keys": [{"t": 0, "op": 0.3}, {"t": d, "op": 0.6}]}],
             cam(1.0, 1.05, (540, 1250)), "corte", hud=[cap(0.15, d - 0.05, "BARRO", "#ffffff", "#8a5a2ae6", 130, y=600)], sfx=[(0.1, "rumor", -18)])


@v.plano(123, "y hoy es una especie vulnerable: la tortuga sola en el río oscuro")
def _(d):
    return P(["#0a2e32", "#02080a"], [fondo(), OB("tortuga_a", 540, 1200, 700, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 0.9}]),
                                      brillo(540, 1200, 400, "#3a9a92", 0.4, 0.3)],
             cam(1.05, 1.0, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "VULNERABLE", "#ffffff", "#ff3d3de6", 110, y=600)], sfx=[(0.15, "senal", -20)], energia=0.35)


@v.plano(129, "¿tú cuánto aguantas sin respirar?: una cara aguanta la respiración bajo el agua")
def _(d):
    return P(RIO, [fondo(), OB("cara_aguanta", 540, 1150, 820, z=0.5, keys=[{"t": 0, "escala": 0.97}, {"t": d, "escala": 1.03}]),
                   burbujas((440, 700, 640, 1000), 14, 11)],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "¿Y TÚ?", "#141414", "#5dff8ae6", 130, y=560)], sfx=[(0.1, "agua", -20)])


@v.plano(132, "(bucle) la tortuga vuelve a cruzar enorme y el agua le entra por la cola")
def _(d):
    return P(RIO, [fondo(), plancton(1)] + nada(560, 1080, 1250, d, keys=[{"t": 0, "x": 400}, {"t": d, "x": 560, "ease": "suave"}])
             + corriente(-80, 1220, 90, 1150, 0.1, d),
             cam(1.0, 1.1, (520, 1100)), "corte", sfx=[(0.1, "agua", -18)])


def micro(fondo_c, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo_c, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(57, "micro: 70 %")(micro(RIO, lambda d: [fondo()] + nada(540, 1150, 1300, d), "70 %", cap_f="#2ff3ffe6", sfx="golpe", foco=(700, 1100)))
v.plano(86, "micro: 10 horas")(micro(RIO, lambda d: [fondo(), OB("tortuga_b", 540, 1300, 1100, z=0.5)], "10 HORAS", cap_f="#5dff8ae6", sfx="tic", foco=(540, 1250)))
v.plano(100, "micro: la tortuga gris sale a respirar")(micro(CIELO, lambda d: [BG("bg_rio_orilla"), OB("tortuga_gris_a", 540, 1260, 900, z=0.5, keys=[{"t": 0, "y": 1330}, {"t": d, "y": 1250}])],
                                                              sfx="agua", foco=(560, 1240)))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-09-banco-h-02-tortuga-cola", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1229, "db": -13},
            claves=["Respira", "cola", "casi", "tortuga", "Australia", "Fitzroy", "truco", "bombea", "cloaca", "dos", "bolsas", "papilas", "branquias",
                    "oxígeno", "sangre", "setenta", "subir", "diez", "horas", "una", "hora", "problema", "limpia", "corra", "presas", "barro",
                    "vulnerable", "aguantas"],
            ep_extra={"sfx_bajo_voz": True})
