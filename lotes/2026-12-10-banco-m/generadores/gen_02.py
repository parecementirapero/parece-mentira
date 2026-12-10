"""02 · Por qué te ruge la barriga (borborigmos: músculos que empujan gas y líquido; el complejo motor migratorio limpia con el
tubo vacío cada 90–120 min) — método denso, estilo del vídeo largo.
Lote 2026-12-10-banco-m. Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210m as C  # noqa: E402
from comun_1210m import *  # noqa: E402,F401,F403
import ilus_1210m  # noqa: E402

SVG = ilus_1210m.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
ROJO_OSC = ["#2a0612", "#12020a"]
CLARO = ["#e8e0d0", "#c8bca8"]
NEGRO = ["#02030a", "#0a1030"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SC = C.SUELO["bg_cocina"]
SO = C.SUELO["bg_oficina_gris"]
TY = 1100   # centro del tubo de intestino en pantalla
TW = 2400   # ancho del tubo en pantalla (lienzo 1400×460)
TK = TW / 1400


def tubo(x=540, keys=None, z=0.4):
    return OB("tubo_intestino", x, TY, TW, z=z, keys=keys or [])


def aprieta(x0, x1, t0, t1, z=0.5):
    """El anillo de músculo recorre el tubo de x0 a x1 (la ola)."""
    return OB("apriete", x0, TY, 240 * TK, z=z, keys=[{"t": 0, "x": x0}, {"t": t0, "x": x0}, {"t": t1, "x": x1, "ease": "suave"}])


def gas(x, y, ancho, t0, d, dx=0, z=0.55):
    return OB("burbuja_gas", x, y, ancho, z=z, keys=[{"t": 0, "op": 0, "escala": 0.3}, {"t": t0, "op": 0, "escala": 0.3},
                                                    {"t": t0 + 0.25, "op": 1, "escala": 1.0, "ease": "elastico"}, {"t": d, "x": x + dx, "ease": "suave"}])


def ruido(x, y, t0, d, r1=300, color=CIAN, cada=0.35):
    return ondas(x, y, t0, d, cada=cada, r1=r1, color=color, dur=0.7, grosor=9)


def est(x=540, y=1100, ancho=1000, keys=None, z=0.45, n="estomago"):
    return OB(n, x, y, ancho, z=z, keys=keys or [])


@v.plano(0, "gancho: el estómago enorme tiembla y retumba; una escoba barre por dentro")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), est(keys=[{"t": 0, "escala": 1.12, "rot": -5}, {"t": 0.35, "escala": 1.0, "rot": 0, "ease": "elastico"}] + [k for k in tiembla(540, 1100, 0.45, d, 4, 0.09) if k["t"] > 0.4]),
                        OB("escoba", 300, 1150, 260, z=0.55, keys=[{"t": 0, "x": 300, "rot": -30}, {"t": d * 0.5, "x": 760, "rot": 20, "ease": "suave"}, {"t": d, "x": 360, "rot": -25, "ease": "suave"}])]
             + ruido(540, 1100, 0.1, d, 520),
             cam(1.1, 1.0, (540, 1150)), vineta=0.5, sfx=[(0.0, "whoosh", -14), (0.2, "rumor", -12), (0.5, "roce", -18)])


@v.plano(4, "ese rugido tiene nombre: a una mujer le ruge la barriga en la oficina; ondas desde su tripa")
def _(d):
    return P(CLARO, [BG("bg_oficina_gris"), PZ("persona_ruge", 540, SO, 800, z=0.45, keys=vibra(0.1, d, 540, 5, 0.06))] + ruido(540, 1130, 0.15, d, 220, MAG),
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "¡GRRR!", "#141414", "#ff3df2e6", 130, y=560)],
             sfx=[(0.15, "rumor", -12)])


@v.plano(8, "borborigmo: el tubo del intestino, la palabra en grande")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), tubo(keys=[{"t": 0, "x": 600}, {"t": d, "x": 480}]), gas(500, TY, 200, 0.1, d, 120)] + ruido(540, TY, 0.1, d, 300),
             cam(1.0, 1.06, (540, TY)), "corte", hud=[amarillo(0.0, d - 0.05, "BORBORIGMO", tam=110, color="#2ff3ff", y=760)],
             sfx=[(0.1, "burbuja", -16)])


@v.plano(10, "una palabra griega que imita el sonido: un sabio griego en el museo, con ondas")
def _(d):
    return P(["#2a0a10", "#120406"], [BG("bg_galeria"), OB("griego", 540, 1150, 900, z=0.5, keys=arranque(540, 1150, d, "abajo", 160, 15))] + ruido(540, 900, 0.4, d, 260, ORO),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[contexto(0.05, d - 0.05, "GRIEGO")],
             sfx=[(0.1, "pop", -18)])


@v.plano(16, "lo hacen tus músculos: el anillo de músculo aprieta el tubo y lo suelta")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), tubo(), OB("apriete", 540, TY, 240 * TK, z=0.5, keys=[{"t": 0, "ey": 1.15}, {"t": 0.25, "ey": 0.9}, {"t": 0.5, "ey": 1.1}, {"t": 0.75, "ey": 0.92}, {"t": d, "ey": 1.0}]),
                        senala(540, TY, 0.2, d - 0.05, 220, LIMA)],
             cam(1.1, 1.18, (540, TY)), "corte", hud=[cap(0.1, d - 0.05, "MÚSCULOS", "#141414", "#5dff8ae6", 120, y=600)],
             sfx=[(0.2, "golpe", -20)])


@v.plano(20, "aprietan el estómago y el intestino en olas: el tubo digestivo entero, una luz cian lo recorre")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), OB("cuerpo_tubo", 540, 1150, 820, z=0.4),
                        OB("cuerpo_ola", 540, 1150, 820, z=0.41, keys=[{"t": 0, "op": 0}, {"t": 0.3, "op": 1}, {"t": 0.6, "op": 0.3}, {"t": 0.9, "op": 1}, {"t": 1.2, "op": 0.3}, {"t": d, "op": 1}]),
                        senala(540 + (520 - 450) * 820 / 900, 1150 + (600 - 750) * 820 / 900, 0.1, d * 0.5, 120, CIAN),
                        senala(540 + (480 - 450) * 820 / 900, 1150 + (900 - 750) * 820 / 900, d * 0.5, d - 0.05, 200, CIAN)],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "EN OLAS", "#141414", "#2ff3ffe6", 120, y=600)],
             sfx=[(0.1, "ola", -16)])


@v.plano(28, "y empujan comida, líquido y gas: el anillo avanza y empuja restos y una burbuja por el tubo")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), tubo(), aprieta(-60, 700, 0.0, d),
                        OB("restos", 200, TY, 420, z=0.48, keys=[{"t": 0, "x": 160}, {"t": d, "x": 860, "ease": "suave"}]),
                        gas(260, TY - 10, 200, 0.3, d, 640)],
             cam(1.0, 1.05, (540, TY)), "corte", hud=[cap(0.1, d - 0.05, "¡EMPUJAN!", "#141414", "#ffd23fe6", 120, y=600)],
             sfx=[(0.1, "roce", -18), (0.6, "agua", -18)])


@v.plano(34, "el gas burbujea, y suena: la burbuja enorme tiembla y suelta ondas")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), OB("burbuja_gas", 540, 1100, 520, z=0.5, keys=aparece(0.0, 0.3) + [{"t": 0.3, "ex": 1.1, "ey": 0.9}, {"t": 0.5, "ex": 0.92, "ey": 1.08}, {"t": 0.7, "ex": 1.06, "ey": 0.95}, {"t": d, "ex": 1.0, "ey": 1.0}])]
             + ruido(540, 1100, 0.3, d, 420, CIAN),
             cam(1.0, 1.08, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "¡BLUP!", "#141414", "#2ff3ffe6", 130, y=600)],
             sfx=[(0.1, "burbuja", -12), (0.4, "rumor", -16)])


@v.plano(39, "¿pero por qué ruge más cuando no has comido?: el plato vacío en la cocina y ella, sorprendida")
def _(d):
    return P(CLARO, [BG("bg_cocina"), PZ("persona_ruge", 360, SC, 800, z=0.45),
                     PZ("mesa_cocina", 760, SC, 520, z=0.4), OB("plato_comida", 760, SC - 470, 300, z=0.5, keys=[{"t": 0, "op": 1}, {"t": 0.4, "op": 1}, {"t": 0.6, "op": 0}]),
                     {"tipo": "forma", "forma": "elipse", "ancho": 300, "alto": 120, "relleno": "#f4f4f6", "x": 760, "y": SC - 470, "z": 0.49}]
             + ruido(360, 1160, 0.5, d, 200, MAG),
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "¿SIN COMER?", "#141414", "#ff3df2e6", 120, y=560)],
             sfx=[(0.4, "pop", -18), (0.6, "rumor", -16)])


@v.plano(48, "porque con el tubo vacío no hay nada que apague el ruido: el tubo sin nada, el sonido rebota")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), tubo(keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}]), gas(540, TY, 220, 0.1, d)] + ruido(540, TY, 0.2, d, 380, ROJO, 0.3),
             cam(1.0, 1.06, (540, TY)), "corte", hud=[cap(0.1, d - 0.05, "TUBO VACÍO", "#ffffff", "#ff3d3de6", 120, y=600)],
             sfx=[(0.2, "rumor", -14)])


@v.plano(60, "y hay más: el tubo digestivo entero, de golpe más cerca")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), OB("cuerpo_tubo", 540, 1150, 900, z=0.4, keys=aparece(0.0, 0.3))],
             cam(1.05, 1.15, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "Y HAY MÁS", "#141414", "#ff3df2e6", 110, y=600)],
             sfx=[(0.05, "whoosh", -16)])


@v.plano(63, "unas dos horas después de vaciarse: de noche, el reloj corre dos horas")
def _(d):
    return P(["#0a0e1a", "#04060c"], [BG("bg_dormitorio")] + reloj(540, 1050, 520, 10, 0, 10, 120, 0.1, d - 0.1),
             cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 2, max(0.5, d * 0.6), " HORAS", contar_prefijo="+", tam=120, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "tictac", -20)])


@v.plano(69, "empieza una ola de limpieza: la escoba enorme barre el tubo de punta a punta")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), tubo(), OB("escoba", 100, TY - 160, 520, z=0.55, keys=[{"t": 0, "x": 60, "rot": -70}, {"t": d, "x": 960, "rot": -60, "ease": "suave"}]),
                        brillo(540, TY, 400, CIAN, 0.4, 0.5, keys=[{"t": 0, "x": 60}, {"t": d, "x": 960}])],
             cam(1.0, 1.05, (540, TY)), "corte", hud=[cap(0.1, d - 0.05, "LIMPIEZA", "#141414", "#2ff3ffe6", 120, y=600)],
             sfx=[(0.1, "roce", -16), (0.5, "whoosh", -18)])


@v.plano(74, "el complejo motor migratorio: el intestino se enciende en cian de arriba abajo")
def _(d):
    return P(NEGRO, [BG("bg_esp_petroleo"), OB("cuerpo_tubo", 540, 1100, 820, z=0.4),
                     OB("cuerpo_ola", 540, 1100, 820, z=0.41, keys=[{"t": 0, "op": 0}, {"t": 0.4, "op": 1}]),
                     brillo(540, 1150, 380, CIAN, 0.5, 0.42, pulso=[0.3, 0.6])],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[amarillo(0.05, d - 0.05, "MOTOR MIGRATORIO", tam=84, color="#2ff3ff", y=1180)],
             sfx=[(0.2, "brillo", -16)])


@v.plano(78, "recorre el intestino barriendo restos y bacterias: la escoba empuja migas y bichos fuera del tubo")
def _(d):
    els = [BG("bg_cuerpo"), tubo(), OB("escoba", 140, TY - 160, 520, z=0.55, keys=[{"t": 0, "x": 120, "rot": -65}, {"t": d, "x": 700, "rot": -60, "ease": "suave"}]),
           OB("restos", 420, TY, 440, z=0.5, keys=[{"t": 0, "x": 420}, {"t": d, "x": 980, "ease": "suave"}])]
    for i, x in enumerate((520, 640)):
        els.append(OB("bacteria", x, TY - 30 + i * 60, 240, z=0.52, keys=[{"t": 0, "x": x, "rot": 0}, {"t": d, "x": x + 520, "rot": 30, "ease": "suave"}]))
    return P(ROJO_OSC, els, cam(1.05, 1.1, (560, TY)), "corte", hud=[cap(0.1, d - 0.05, "¡FUERA!", "#141414", "#5dff8ae6", 120, y=600)],
             sfx=[(0.1, "roce", -16)])


@v.plano(85, "y vuelve cada hora y media o dos horas: el reloj de arena gira y la ola vuelve a pasar")
def _(d):
    return P(["#0a0e1a", "#04060c"], [BG("bg_dormitorio"), OB("reloj_arena_a", 540, 1050, 380, z=0.55, keys=[{"t": 0, "rot": 180}, {"t": 0.45, "rot": 0, "ease": "rebote"}, {"t": d, "rot": 0}]),
                                      brillo(540, 1050, 260, CIAN, 0.5, 0.4, pulso=[0.4, 0.6])],
             cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 90, 120, max(0.6, d * 0.55), " MIN", contar_prefijo="90 A ", tam=110, color="#141414", capsula="#ffd23fe6", y=600, miles=False)],
             sfx=[(0.1, "whoosh", -18), (0.45, "tic", -16)])


@v.plano(94, "hasta que comes: el plato de comida cae en la mesa")
def _(d):
    return P(CLARO, [BG("bg_cocina"), PZ("mesa_cocina", 540, SC, 700, z=0.4), OB("plato_comida", 540, SC - 640, 520, z=0.5, keys=cae(0.0, 0.4, 500, SC - 640))],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "¡A COMER!", "#141414", "#5dff8ae6", 120, y=560)],
             sfx=[(0.3, "golpe", -16)])


@v.plano(97, "por eso puede rugir aunque no tengas hambre: ella, sorprendida, con la barriga sonando")
def _(d):
    return P(CLARO, [BG("bg_oficina_gris"), OB("cara_ruge", 540, 1150, 900, z=0.5, keys=vibra(0.1, d, 540, 4, 0.07))] + ruido(540, 1450, 0.1, d, 300, MAG),
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.1, d - 0.05, "SIN HAMBRE", "#141414", "#ff3df2e6", 120, y=560)],
             sfx=[(0.1, "rumor", -14)])


@v.plano(105, "tragar aire al hablar: ella habla y el aire entra en flechas por la boca")
def _(d):
    return P(CLARO, [BG("bg_cocina"), OB("cara_habla", 540, 1150, 900, z=0.5),
                     flecha([[900, 760], [640, 860]], 0.1, 0.5, CIAN, 10, disc=[22, 12], z=0.6),
                     flecha([[920, 900], [650, 900]], 0.3, 0.7, CIAN, 10, disc=[22, 12], z=0.6)],
             cam(1.0, 1.08, (560, 950)), "corte", hud=[cap(0.1, d - 0.05, "AIRE", "#141414", "#2ff3ffe6", 130, y=560)],
             sfx=[(0.1, "roce", -18)])


@v.plano(110, "o tomar refrescos con gas también suma: el vaso de refresco, las burbujas suben")
def _(d):
    return P(CLARO, [BG("bg_cocina"), PZ("mesa_cocina", 540, SC, 700, z=0.4), OB("vaso_refresco", 540, SC - 760, 380, z=0.5, keys=aparece(0.0, 0.3))]
             + [gas(440 + i * 90, 700, 60, 0.2 + i * 0.12, d, 0) for i in range(3)],
             cam(1.0, 1.08, (540, 900)), "corte", hud=[cap(0.15, d - 0.05, "+ GAS", "#141414", "#ffd23fe6", 130, y=560)],
             sfx=[(0.1, "burbuja", -16), (0.4, "burbuja", -18)])


@v.plano(116, "si comes algo, la ola de limpieza se para: la comida entra y la escoba se cae al suelo del tubo")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), tubo(), OB("escoba", 600, TY - 160, 520, z=0.55, keys=[{"t": 0, "rot": -65, "y": TY - 160}, {"t": d * 0.5, "rot": -95, "y": TY - 20, "ease": "rebote"}]),
                        OB("plato_comida", 160, TY, 360, z=0.5, keys=[{"t": 0, "x": -100}, {"t": d * 0.4, "x": 200, "ease": "salida"}])] + tacha(540, TY, d * 0.5, 120),
             cam(1.0, 1.06, (540, TY)), "corte", hud=[cap(0.1, d - 0.05, "SE PARA", "#ffffff", "#ff3d3de6", 120, y=600)],
             sfx=[(d * 0.5, "golpe", -16)])


@v.plano(125, "y el rugido baja: las ondas se apagan, el estómago se calma")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), est(540, 1100, 900, keys=[{"t": 0, "escala": 1.05}, {"t": d, "escala": 1.0}]),
                        onda(540, 1100, 0.0, 400, MAG, 0.8), onda(540, 1100, 0.3, 260, MAG, 0.8)],
             cam(1.06, 1.0, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "SILENCIO", "#141414", "#5dff8ae6", 120, y=600)],
             sfx=[(0.1, "brillo", -20)])


@v.plano(129, "¿a ti cuándo te ruge más? (bucle): el estómago enorme vuelve a retumbar y la escoba barre")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), est(keys=tiembla(540, 1100, 0.1, d, 4, 0.09)),
                        OB("escoba", 300, 1150, 260, z=0.55, keys=[{"t": 0, "x": 760, "rot": 20}, {"t": d, "x": 300, "rot": -30, "ease": "suave"}])]
             + ruido(540, 1100, 0.1, d, 520),
             cam(1.0, 1.08, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "¿Y A TI?", "#141414", "#ff3df2e6", 120, y=560)],
             sfx=[(0.1, "rumor", -14)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(15, "micro: las ondas del sonido, de cerca")(micro(NEGRO, lambda d: [BG("bg_esp_violeta")] + ruido(540, 1100, 0.0, d, 500, ORO, 0.2), None, sfx="rumor", foco=(540, 1100)))
v.plano(31, "micro: el líquido y la burbuja empujados")(micro(ROJO_OSC, lambda d: [BG("bg_cuerpo"), tubo(), gas(540, TY, 220, 0.0, d, 80), aprieta(300, 420, 0.0, d)],
                                                              None, sfx="agua", foco=(540, TY)))
v.plano(81, "micro: las migas barridas, de cerca")(micro(ROJO_OSC, lambda d: [BG("bg_cuerpo"), tubo(), OB("restos", 540, TY, 560, z=0.5, keys=[{"t": 0, "x": 500}, {"t": d, "x": 620}])],
                                                         None, sfx="roce", foco=(540, TY)))

golpes(v, n=10, deja=0.9, maximo=0.75)
partir(v, n=2)
v.construir("2026-12-10-banco-m-02-por-que-ruge-la-barriga", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1302, "db": -13},
            claves=["barriga", "limpiando", "rugido", "borborigmo", "griega", "sonido", "músculos", "estómago", "intestino", "olas", "gas",
                    "burbujea", "comido", "vacío", "ruido", "horas", "limpieza", "migratorio", "restos", "bacterias", "media", "comes",
                    "hambre", "aire", "refrescos", "para", "baja", "ruge"],
            ep_extra={"sfx_bajo_voz": True})
