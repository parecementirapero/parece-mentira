"""03 · Nadie sabe leerlo (el manuscrito Voynich) — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-d.
Todo es dibujo propio: la letra, las plantas, las estrellas y las piscinas son inventadas (no se reproduce ninguna página real).
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209d as C  # noqa: E402
from comun_1209d import *  # noqa: E402,F401,F403
import ilus_1209d  # noqa: E402

SVG = ilus_1209d.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
BIB = ["#2a1a10", "#4a3020"]
LAB = ["#cfe2e0", "#5a6a78"]
VILLA = ["#7ab0d8", "#8a6a3a"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
_P = P


def P(fondo, els, *a, **k):
    """Como `P`, con ambiente detrás de los sujetos: motas de polvo que flotan a la luz y un resplandor cálido."""
    amb = [polvo("#ffe6b0", 26, (0, 300, 1080, 1600), 11), brillo(540, 420, 420, "#ffd08a", 0.22, 0.08)]
    return _P(fondo, els[:1] + amb + els[1:], *a, **k)


def mesa():
    """Tablero de madera bajo el libro (forma con degradado) para los planos de la biblioteca."""
    return {"tipo": "forma", "forma": "rect", "ancho": 1300, "alto": 700, "relleno": ["#6a4228", "#2a1a0e"], "x": 540, "y": 1600, "z": 0.3}


def lupa_pasa(x0, x1, y, d, z=0.6, ancho=420):
    return OB("lupa", x0, y, ancho, z=z, keys=[{"t": 0, "x": x0, "rot": -10}, {"t": d, "x": x1, "rot": 6, "ease": "suave"}])


@v.plano(0, "gancho: el libro antiguo se abre de golpe y una lupa recorre su letra extraña")
def _(d):
    return P(BIB, [BG("bg_biblioteca"), mesa(), brillo(540, 1080, 600, "#ffd08a", 0.35, 0.2),
                   OB("voynich_planta", 540, 1120, 1200, z=0.45, keys=arranque(540, 1120, d, "abajo", 200, 20) + [{"t": 0, "ey": 0.4}, {"t": 0.35, "ey": 1.0, "ease": "elastico"}]),
                   lupa_pasa(260, 700, 1000, d, ancho=460)],
             cam(1.15, 1.0, (540, 1100)), vineta=0.45, sfx=[(0.0, "whoosh", -14), (0.1, "golpe", -14), (0.4, "trazo", -20)])


@v.plano(3, "es el manuscrito Voynich: el libro cerrado cae sobre la mesa")
def _(d):
    return P(BIB, [BG("bg_biblioteca"), mesa(), OB("voynich_cerrado", 540, 1150, 620, z=0.45, keys=cae(0.0, 0.35, 600, 1150) + [{"t": d, "rot": 2}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "VOYNICH", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.3, "golpe", -14)])


@v.plano(7, "tiene más de doscientas páginas escritas a mano: las páginas pasan muy deprisa")
def _(d):
    return P(BIB, [BG("bg_biblioteca"), mesa()] + flip(["voynich_planta", "voynich_estrellas", "voynich_banos"], d, 9, base=lambda n: OB(n, 540, 1120, 1150, z=0.45)),
             cam(1.0, 1.05, (540, 1120)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 200, max(0.6, d * 0.55), " PÁGINAS", contar_prefijo="+", tam=110, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.1, "trazo", -20), (0.4, "trazo", -20), (0.7, "trazo", -20)])


@v.plano(15, "y su letra: la letra inventada, enorme, con la lupa encima")
def _(d):
    return P(BIB, [BG("bg_galeria"), OB("glifos", 540, 1100, 1500, z=0.45, keys=[{"t": 0, "x": 700}, {"t": d, "x": 380, "ease": "lineal"}]), lupa_pasa(300, 760, 1050, d, ancho=520)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.02, d - 0.03, "LETRA", "#141414", "#ffd23fe6", 140, y=560)], sfx=[(0.1, "trazo", -18)])


@v.plano(19, "no aparece en ningún otro libro del mundo: la estantería, los libros se tachan")
def _(d):
    return P(BIB, [BG("bg_biblioteca", z=0.2), OB("libro_a", 330, 1150, 460, z=0.5, keys=aparece(0.05)), OB("libro_d", 750, 1150, 460, z=0.5, keys=aparece(0.15))]
             + tacha(330, 1150, 0.4, 130) + tacha(750, 1150, 0.55, 130),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "NINGÚN OTRO", "#ffffff", "#ff3d3de6", 110, y=560)], sfx=[(0.4, "zap", -18), (0.55, "zap", -18)])


@v.plano(26, "¿y qué hay dentro?: el libro abierto de cerca")
def _(d):
    return P(BIB, [BG("bg_estudio_1800"), mesa(), OB("voynich_estrellas", 540, 1120, 1200, z=0.45, keys=[{"t": 0, "escala": 0.9}, {"t": d, "escala": 1.05}])],
             cam(1.0, 1.1, (700, 1100)), "corte", hud=[cap(0.1, d - 0.05, "¿QUÉ HAY?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(30, "dibujos: plantas que nadie ha sabido identificar: la página de la planta, señalada")
def _(d):
    return P(BIB, [BG("bg_biblioteca"), OB("pagina_planta", 540, 1120, 760, z=0.45, keys=aparece(0.0, 0.3) + [{"t": 0.3, "rot": -2}, {"t": d, "rot": 1}]),
                   senala(540, 860, 0.4, d - 0.05, 110, MAG)],
             cam(1.0, 1.08, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "¿QUÉ PLANTA?", "#141414", "#ff3df2e6", 104, y=560)], sfx=[(0.1, "whoosh", -18), (0.4, "senal", -20)])


@v.plano(38, "mapas de estrellas: la página del círculo de estrellas que gira")
def _(d):
    return P(["#0a0a1e", "#1a1030"], [BG("bg_esp_saturno"), OB("pagina_estrellas", 540, 1120, 780, z=0.45, keys=[{"t": 0, "rot": -6, "escala": 0.9}, {"t": d, "rot": 4, "escala": 1.0}]),
                                      brillo(540, 1180, 260, ORO, 0.35, 0.5, pulso=[0.1, 0.6])],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "ESTRELLAS", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "brillo", -18)])


@v.plano(42, "y mujeres bañándose en extrañas piscinas: la página de las piscinas verdes, una flecha sigue los tubos")
def _(d):
    return P(BIB, [BG("bg_estudio_1800"), OB("pagina_banos", 540, 1120, 780, z=0.45, keys=aparece(0.0, 0.3)),
                   flecha([[360, 960], [560, 880], [770, 1040], [700, 1300], [500, 1380]], 0.3, max(0.8, d * 0.7), CIAN, 8, z=0.6)],
             cam(1.0, 1.06, (540, 1120)), "corte", hud=[cap(0.15, d - 0.05, "PISCINAS", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.1, "agua", -18)])


@v.plano(47, "¿de cuándo es?: el libro cerrado gira bajo la lámpara")
def _(d):
    return P(BIB, [BG("bg_biblioteca"), mesa(), OB("voynich_cerrado", 540, 1150, 600, z=0.45, keys=[{"t": 0, "rot": -10}, {"t": d, "rot": 6, "ease": "suave"}]),
                   brillo(540, 1000, 300, "#ffd08a", 0.4, 0.3)],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "¿DE CUÁNDO?", "#141414", "#ff3df2e6", 110, y=560)], sfx=[(0.1, "senal", -18)])


@v.plano(50, "el carbono catorce de su pergamino: en el laboratorio, una tira del borde entra en un tubo de ensayo")
def _(d):
    s = C.SUELO["bg_laboratorio"]
    return P(LAB, [BG("bg_laboratorio"), PZ("investigadora", 240, s, 860, z=0.5),
                   OB("muestra_c14", 700, 1050, 300, z=0.55, keys=aparece(0.05, 0.3)), brillo(700, 1150, 140, CIAN, 0.5, 0.56, pulso=[0.1, 0.5])],
             cam(1.0, 1.06, (560, 1100)), "corte", hud=[BANDA(), cap(0.2, d - 0.05, "CARBONO 14", "#141414", "#2ff3ffe6", 116, y=560)], sfx=[(0.1, "zap", -18), (0.4, "brillo", -20)])


@v.plano(58, "lo sitúa entre 1404: la tira de pergamino de cerca y el año que cuenta")
def _(d):
    return P(BIB, [BG("bg_biblioteca"), OB("pagina_planta", 540, 1120, 700, z=0.4, keys=[{"t": 0, "rot": 3}, {"t": d, "rot": -2}])],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.05, d - 0.05, 1300, 1404, max(0.5, d * 0.6), "", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "tictac", -22, {"dur": 0.6})])


@v.plano(63, "y 1438: el año sube y el libro brilla")
def _(d):
    return P(BIB, [BG("bg_biblioteca"), OB("pagina_estrellas", 540, 1120, 700, z=0.4, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 2}])],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.05, d - 0.05, 1404, 1438, max(0.5, d * 0.5), "", miles=False, tam=140, color="#141414", capsula="#5dff8ae6", y=560)], sfx=[(0.1, "ding", -18)])


@v.plano(68, "tiene casi seiscientos años: el libro cerrado bajo un haz de polvo dorado")
def _(d):
    return P(BIB, [BG("bg_biblioteca"), mesa(), OB("voynich_cerrado", 540, 1150, 640, z=0.45, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.06}]),
                   polvo("#ffe6b0", 40, (200, 600, 900, 1500), 4)],
             cam(1.0, 1.06, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 600, max(0.6, d * 0.55), " AÑOS", contar_prefijo="≈", tam=120, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "tictac", -22, {"dur": 0.8})])


@v.plano(72, "se llama así por Wilfrid Voynich: el librero, de cerca")
def _(d):
    return P(BIB, [BG("bg_estudio_1800"), OB("librero_cara", 540, 1150, 900, z=0.45, keys=aparece(0.0, 0.3) + [{"t": 0.3, "escala": 1.0}, {"t": d, "escala": 1.04}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "W. VOYNICH", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(78, "un librero que lo compró en 1912: el librero en el campo con el libro bajo el brazo")
def _(d):
    s = C.SUELO["bg_villa"]
    return P(VILLA, [BG("bg_villa"), PZ("librero", 380, s, 900, z=0.5, keys=[{"t": 0, "x": 300}, {"t": d, "x": 400, "ease": "suave"}]),
                     OB("voynich_cerrado", 560, 1080, 170, z=0.55, keys=lanza(0.1, 0.5, (1100, 700), (560, 1080)) + [{"t": 0.5, "rot": -8}])],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[BANDA(), contador(0.1, d - 0.05, 1880, 1912, max(0.6, d * 0.5), "", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.4, "golpe", -18)])


@v.plano(87, "cerca de Roma: la villa entre cipreses")
def _(d):
    return P(VILLA, [BG("bg_villa")], cam(1.12, 1.0, (640, 900)), "corte", hud=[BANDA(), contexto(0.02, d - 0.03, "CERCA DE ROMA")], sfx=[(0.1, "brillo", -22)])


@v.plano(90, "desde entonces lo han intentado lingüistas y matemáticos: un lingüista con gafas y su lupa; luego entra un científico con un bocadillo de letra extraña")
def _(d):
    t = v.w(96) - v.w(90) - 0.3
    return P(BIB, [BG("bg_biblioteca"), OB("linguista", 380, 1150, 760, z=0.45, keys=[{"t": 0, "x": 380}, {"t": t, "x": 300, "ease": "suave"}]),
                   OB("lupa", 280, 1250, 300, z=0.55, keys=[{"t": 0, "rot": -12}, {"t": d, "rot": 8}]),
                   OB("cara_fisico", 800, 1180, 620, z=0.46, keys=[{"t": 0, "x": 1400}, {"t": t, "x": 1400}, {"t": t + 0.3, "x": 800, "ease": "salida"}]),
                   OB("bocadillo", 760, 820, 380, z=0.55, keys=[{"t": 0, "op": 0, "escala": 0.3}, {"t": t + 0.2, "op": 0, "escala": 0.3}, {"t": t + 0.45, "op": 1, "escala": 1.0, "ease": "elastico"}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, t - 0.02, "LINGÜISTAS", "#141414", "#ffd23fe6", 116, y=560),
                                                       cap(t, d - 0.05, "MATEMÁTICOS", "#141414", "#2ff3ffe6", 110, y=560)],
             sfx=[(0.1, "pop", -18), (t, "whoosh", -18)])


@v.plano(98, "y hasta los descifradores de códigos de las dos guerras mundiales: la máquina de cifrar con sus rotores")
def _(d):
    return P(["#1a1a14", "#0a0a08"], [BG("bg_estudio_1800"), OB("descifradora", 300, 1050, 700, z=0.42),
                                      OB("maquina_cifrar", 640, 1350, 760, z=0.5, keys=aparece(0.05, 0.3) + vibra(0.4, d, 640, 3, 0.06)),
                                      brillo(640, 1300, 120, ORO, 0.5, 0.55, pulso=[0.1, 0.25])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "2 GUERRAS", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.3, "tic", -18), (0.6, "tic", -18), (0.9, "tic", -18)])


@v.plano(108, "ninguno lo ha conseguido: el libro abierto y una gran cruz roja")
def _(d):
    return P(BIB, [BG("bg_biblioteca"), mesa(), OB("voynich_banos", 540, 1120, 1150, z=0.45)] + tacha(540, 1120, 0.25, 260),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "NINGUNO", "#ffffff", "#ff3d3de6", 130, y=560)], sfx=[(0.25, "zap", -14)])


@v.plano(112, "¿es un idioma perdido?: un bocadillo con la letra inventada")
def _(d):
    return P(BIB, [BG("bg_biblioteca"), OB("bocadillo", 540, 1100, 900, z=0.45, keys=aparece(0.0, 0.3) + [{"t": 0.3, "rot": -2}, {"t": d, "rot": 2}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "¿IDIOMA?", "#141414", "#2ff3ffe6", 130, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(116, "¿un código secreto?: un candado dorado que tiembla")
def _(d):
    return P(BIB, [BG("bg_biblioteca"), OB("candado", 540, 1100, 520, z=0.45, keys=aparece(0.0, 0.25) + vibra(0.3, d, 540, 6, 0.05))],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "¿CÓDIGO?", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.1, "tic", -16)])


@v.plano(119, "¿o una broma muy antigua?: un gorro de bufón con cascabeles")
def _(d):
    return P(BIB, [BG("bg_biblioteca"), OB("gorro_bufon", 540, 1100, 760, z=0.45, keys=aparece(0.0, 0.25) + [{"t": 0.25, "rot": -6}, {"t": d * 0.6, "rot": 6}, {"t": d, "rot": -3}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "¿BROMA?", "#141414", "#ff3df2e6", 130, y=560)], sfx=[(0.1, "ding", -18), (0.4, "ding", -20)])


@v.plano(124, "hoy se guarda en la Universidad de Yale: la vitrina con el libro abierto en una biblioteca")
def _(d):
    s = C.SUELO["bg_biblioteca"]
    return P(BIB, [BG("bg_biblioteca"), PZ("vitrina", 540, s, 900, z=0.5, pie=20, keys=aparece(0.0, 0.3)), brillo(540, 1080, 200, "#ffd08a", 0.5, 0.55, pulso=[0.1, 0.8])],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "YALE", "#141414", "#ffd23fe6", 140, y=560)], sfx=[(0.1, "brillo", -18)])


@v.plano(132, "en Estados Unidos: la vitrina de cerca")
def _(d):
    s = C.SUELO["bg_biblioteca"]
    return P(BIB, [BG("bg_biblioteca"), PZ("vitrina", 540, s, 900, z=0.5, pie=20)],
             cam(1.3, 1.45, (540, 1050)), "corte", hud=[contexto(0.05, d - 0.05, "ESTADOS UNIDOS")], sfx=[(0.05, "pop", -20)])


@v.plano(135, "¿crees que algún día alguien lo leerá? (bucle): el libro abierto y la lupa que lo recorre")
def _(d):
    return P(BIB, [BG("bg_biblioteca"), mesa(), brillo(540, 1080, 600, "#ffd08a", 0.35, 0.2),
                   OB("voynich_planta", 540, 1120, 1200, z=0.45, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.06}]), lupa_pasa(700, 300, 1000, d, ancho=460)],
             cam(1.0, 1.12, (540, 1100)), "corte", sfx=[(0.1, "trazo", -20)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=560):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(45, "micro: las figuritas en la piscina")(micro(BIB, lambda d: [BG("bg_biblioteca"), OB("pagina_banos", 540, 1120, 780, z=0.45)], None, sfx="agua", foco=(420, 1000)))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-09-banco-d-03-manuscrito-voynich", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1221, "db": -13},
            claves=["Nadie", "leerlo", "manuscrito", "Voynich", "doscientas", "páginas", "letra", "ningún", "dentro", "plantas", "estrellas", "piscinas",
                    "cuándo", "carbono", "catorce", "cuatrocientos", "seiscientos", "librero", "Roma", "lingüistas", "matemáticos", "guerras",
                    "Ninguno", "idioma", "código", "broma", "Yale", "leerá"],
            ep_extra={"sfx_bajo_voz": True})
