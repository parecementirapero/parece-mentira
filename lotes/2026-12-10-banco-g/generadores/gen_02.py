"""02 · Tu perro ve colores (azul y amarillo; el rojo y el verde le cuestan) — método denso, estilo del vídeo largo. Lote 2026-12-10-banco-g.
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210g as C  # noqa: E402
from comun_1210g import *  # noqa: E402,F401,F403
import ilus_1210g  # noqa: E402

SVG = ilus_1210g.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
CIELO = ["#4a9ae0", "#2e7a24"]
GRIS_F = ["#8a8a8a", "#4a4a4a"]
LAB = ["#3a3e48", "#1a1c22"]
OSCURO = ["#141428", "#06060e"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SP = C.SUELO["bg_parque"]
_P = P


def P(fondo, els, *a, **k):
    """Plano con ambiente: motas de luz que flotan y un halo suave arriba (densidad de capas)."""
    return _P(fondo, list(els) + [polvo("#fff6d8", 16, sem=len(els) + 3), brillo(820, 520, 360, "#fff2c8", 0.18, 0.07)], *a, **k)


def corre(x0, x1, alto, d, suelo=SP, z=0.5, fps=7.0, t0=0.0):
    """El perro corre de x0 a x1 (dos fotogramas alternados en seco)."""
    return flip(["perro_a", "perro_b"], d, fps, base=lambda n: PZ(n, x0, suelo, alto, z=z, pie=30,
                                                                   keys=[{"t": 0, "x": x0}, {"t": t0, "x": x0}, {"t": d, "x": x1, "ease": "lineal"}]))


def bota(x, y, ancho, d, n="pelota_azul", z=0.55, cada=0.55, alto=260):
    """Pelota que bota en el sitio."""
    ks, t = [], 0.0
    while t <= d + 0.01:
        ks += [{"t": round(t, 3), "y": y, "ex": 1.12, "ey": 0.88}, {"t": round(t + cada * 0.5, 3), "y": y - alto, "ex": 1.0, "ey": 1.0, "ease": "salida"}]
        t += cada
    return OB(n, x, y, ancho, z=z, keys=ks + [{"t": 0, "rot": 0}, {"t": d, "rot": 200}])


@v.plano(0, "gancho: el perro corre enorme tras una pelota azul y el parque pasa de gris a color")
def _(d):
    t = min(0.55, d * 0.35)
    return P(CIELO, [BG("bg_parque"), {**BG("bg_parque_gris", z=0.06), "keys": [{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.25, "op": 0}]}]
             + corre(380, 520, 640, d, fps=8) + [bota(900, 1330, 220, d, alto=320)],
             cam(1.15, 1.0, (600, 1200)), vineta=0.4, sfx=[(0.0, "whoosh", -14), (t, "brillo", -14), (0.2, "golpe", -20)])


@v.plano(4, "no en blanco y negro: el mismo perro en gris en un parque gris, y una cruz")
def _(d):
    return P(GRIS_F, [BG("bg_parque_gris"), PZ("perro_gris", 540, SP, 620, z=0.5, pie=30, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}])] + tacha(540, 1200, 0.35, 230),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "BLANCO Y NEGRO", "#ffffff", "#141414e6", 100, y=600)],
             sfx=[(0.35, "golpe", -16)])


@v.plano(9, "eso se creyó durante décadas: un televisor antiguo enseña al perro en gris")
def _(d):
    s = C.SUELO["bg_estudio_1800"]
    return P(OSCURO, [BG("bg_estudio_1800"), OB("televisor", 540, 1100, 820, z=0.45, keys=[{"t": 0, "escala": 0.96}, {"t": d, "escala": 1.0}]),
                      OB("perro_gris", 470, 1150, 380, z=0.5, keys=[{"t": 0, "op": 0.0}, {"t": 0.15, "op": 0.9}, {"t": d, "x": 490}]),
                      brillo(480, 1140, 260, "#c8d8d0", 0.35, 0.52, pulso=[0.1, 0.25])],
             cam(1.0, 1.06, (520, 1120)), "corte", hud=[cap(0.2, d - 0.05, "DURANTE DÉCADAS", "#141414", "#ffd23fe6", 96, y=600)],
             sfx=[(0.1, "zap", -22)])


@v.plano(14, "en 1989: un laboratorio, el aparato de los tres paneles se enciende")
def _(d):
    s = C.SUELO["bg_oficina_gris"]
    return P(LAB, [BG("bg_oficina_gris"), PZ("paneles_ay", 600, s, 640, z=0.45, pie=20, keys=aparece(0.1, 0.35)),
                   PZ("cientifico_b", 200, s + 20, 900, z=0.5)],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 1950, 1989, max(0.6, d * 0.55), "", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "zap", -18)])


@v.plano(20, "el científico Jay Neitz lo puso a prueba: el científico levanta la mano junto al aparato")
def _(d):
    s = C.SUELO["bg_oficina_gris"]
    return P(LAB, [BG("bg_oficina_gris"), PZ("paneles_ay", 680, s, 560, z=0.45, pie=20),
                   PZ("cientifico", 300, s + 20, 1000, z=0.5, keys=[{"t": 0, "escala": 0.97}, {"t": 0.4, "escala": 1.0, "ease": "elastico"}])],
             cam(1.0, 1.05, (420, 1050)), "corte", hud=[cap(0.2, d - 0.05, "JAY NEITZ", "#141414", "#2ff3ffe6", 110, y=600)],
             sfx=[(0.2, "pop", -18)])


@v.plano(28, "ponía a varios perros delante de tres paneles de luz: el perro entra y se sienta delante")
def _(d):
    s = C.SUELO["bg_oficina_gris"]
    return P(LAB, [BG("bg_oficina_gris"), PZ("paneles_ay", 680, s - 120, 720, z=0.45, pie=20)]
             + corre(-300, 330, 560, min(d, 0.9), suelo=s + 100, z=0.55)
             + [{**PZ("perro_quieto", 330, s + 100, 560, z=0.55, pie=30), "keys": [{"t": 0, "op": 0}, {"t": min(d, 0.9), "op": 0}, {"t": min(d, 0.9) + 0.01, "op": 1}]}],
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "3 PANELES", "#141414", "#ffd23fe6", 120, y=600)],
             sfx=[(0.1, "whoosh", -18)])


@v.plano(38, "dos iguales y uno de otro color: el panel distinto late y un anillo lo marca")
def _(d):
    return P(LAB, [brillo(540, 1100, 800, "#3a4a8a", 0.35, 0.05), OB("paneles_ay", 540, 1150, 1080, z=0.45, keys=late(0.3, 3, 0.03, 0.35)),
                   senala(816, 1045, 0.3, d - 0.05, 170, MAG)],
             cam(1.0, 1.05, (600, 1100)), "corte", hud=[cap(0.2, d - 0.05, "UNO DISTINTO", "#ffffff", "#ff3df2e6", 110, y=600)],
             sfx=[(0.3, "ding", -18)])


@v.plano(45, "si tocaban el distinto: el hocico del perro se acerca y toca el panel amarillo")
def _(d):
    return P(LAB, [BG("bg_oficina_gris"), OB("paneles_ay", 760, 1050, 1300, z=0.45),
                   OB("perro_cara", 200, 1300, 800, z=0.55, keys=[{"t": 0, "x": -60}, {"t": min(0.6, d * 0.5), "x": 340, "ease": "anticipa"}, {"t": d, "x": 330}])],
             cam(1.0, 1.06, (700, 1100)), "corte", hud=[cap(0.2, d - 0.05, "EL DISTINTO", "#141414", "#ffd23fe6", 110, y=600)],
             sfx=[(min(0.6, d * 0.5), "tic", -14)])


@v.plano(49, "se ganaban un premio: una galleta cae en el cuenco de abajo")
def _(d):
    return P(LAB, [BG("bg_oficina_gris"), OB("paneles_ay", 540, 1100, 1080, z=0.45),
                   OB("premio", 818, 1180, 200, z=0.55, keys=cae(0.1, 0.6, 700, 1180) + [{"t": d, "rot": 12}]),
                   brillo(818, 1180, 120, "#ffd23f", 0.5, 0.5, keys=[{"t": 0, "op": 0}, {"t": 0.55, "op": 1}])],
             cam(1.0, 1.08, (760, 1150)), "corte", hud=[cap(0.3, d - 0.05, "¡PREMIO!", "#141414", "#5dff8ae6", 130, y=600)],
             sfx=[(0.45, "golpe", -16), (0.6, "ding", -18)])


@v.plano(53, "¿y qué pasó?: la cara del perro, muy atenta, mirando los paneles")
def _(d):
    return P(OSCURO, [brillo(540, 1000, 800, "#6a4a8a", 0.35, 0.05), OB("perro_cara", 520, 1150, 1000, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": 0.3, "rot": -8, "ease": "elastico"}, {"t": d, "rot": -6}])],
             cam(1.0, 1.06, (600, 1100)), "corte", hud=[cap(0.1, d - 0.05, "¿Y?", "#ffffff", "#ff3df2e6", 150, y=600)],
             sfx=[(0.1, "pop", -18)])


@v.plano(56, "acertaban: el panel distinto se ilumina y aparece una marca verde")
def _(d):
    return P(LAB, [BG("bg_oficina_gris"), OB("paneles_ay", 540, 1150, 1080, z=0.45), brillo(816, 1045, 220, "#fff4a0", 0.8, 0.5, pulso=[0.2, 0.5]),
                   flecha([[740, 1060], [800, 1120], [920, 960]], 0.05, 0.35, LIMA, 22, punta=False, z=0.7)],
             cam(1.0, 1.06, (700, 1100)), "corte", hud=[cap(0.1, d - 0.05, "¡BIEN!", "#141414", "#5dff8ae6", 140, y=600)],
             sfx=[(0.05, "ding", -14)])


@v.plano(57, "pero no con todos los colores: con rojo y verde, para el perro los tres paneles son casi iguales")
def _(d):
    t = min(0.6, d * 0.4)
    return P(LAB, [BG("bg_oficina_gris"), OB("paneles_rv", 540, 1100, 1080, z=0.45, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.3, "op": 0}]),
                   OB("paneles_rv_perro", 540, 1100, 1080, z=0.46, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.3, "op": 1}]),
                   OB("perro_cara", 860, 1600, 520, z=0.55, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 10}])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "NO CON TODOS", "#ffffff", "#ff3d3de6", 110, y=600)],
             sfx=[(t, "zap", -18)])


@v.plano(63, "nosotros tenemos tres tipos de conos en los ojos: la retina de una persona con conos de tres colores")
def _(d):
    return P(OSCURO, [BG("bg_cerebro"), OB("ojo", 540, 820, 600, z=0.4, keys=[{"t": 0, "op": 0.8}]),
                      OB("conos_persona", 540, 1250, 1000, z=0.5, keys=aparece(0.1, 0.35)),
                      flecha([[540, 960], [540, 1060]], 0.2, 0.5, CIAN, 8, z=0.6)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "PERSONAS: 3", "#141414", "#2ff3ffe6", 110, y=560)],
             sfx=[(0.15, "brillo", -18)])


@v.plano(72, "ellos, solo dos: la retina del perro, conos de dos colores")
def _(d):
    return P(OSCURO, [BG("bg_cerebro"), OB("perro_cara", 540, 820, 520, z=0.4),
                      OB("conos_perro", 540, 1250, 1000, z=0.5, keys=aparece(0.05, 0.35))],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "PERROS: 2", "#141414", "#ffd23fe6", 110, y=560)],
             sfx=[(0.1, "pop", -16)])


@v.plano(75, "ven bien el azul y el amarillo: la barra de colores del perro y anillos en sus dos extremos")
def _(d):
    return P(OSCURO, [BG("bg_cerebro"), OB("espectro_perro", 540, 1150, 1040, z=0.5, keys=aparece(0.05, 0.3)),
                      senala(190, 1150, 0.3, d - 0.05, 120, CIAN), senala(780, 1150, 0.6, d - 0.05, 120, ORO)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "AZUL Y AMARILLO", "#141414", "#ffd23fe6", 96, y=600)],
             sfx=[(0.3, "ding", -18), (0.6, "ding", -20)])


@v.plano(82, "pero el rojo y el verde les cuestan: nuestra barra arriba, la suya abajo; rojo y verde se apagan")
def _(d):
    return P(OSCURO, [BG("bg_cerebro"), OB("espectro_persona", 540, 950, 1040, z=0.5), OB("espectro_perro", 540, 1350, 1040, z=0.5, keys=aparece(0.2, 0.3)),
                      flecha([[640, 1010], [640, 1290]], 0.3, 0.7, "#ffffffcc", 8, z=0.6), flecha([[900, 1010], [880, 1290]], 0.4, 0.8, "#ffffffcc", 8, z=0.6)],
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "ROJO Y VERDE", "#ffffff", "#ff3d3de6", 110, y=600)],
             sfx=[(0.3, "zap", -20)])


@v.plano(90, "les parecen marrones o grises: el hueso rojo pierde el color")
def _(d):
    t = min(0.5, d * 0.35)
    return P(OSCURO, [BG("bg_cerebro"), OB("juguete_rojo", 540, 1150, 860, z=0.5, keys=[{"t": 0, "op": 1, "rot": -6}, {"t": t, "op": 1}, {"t": t + 0.35, "op": 0}, {"t": d, "rot": 4}]),
                      OB("juguete_rojo_perro", 540, 1150, 860, z=0.51, keys=[{"t": 0, "op": 0, "rot": -6}, {"t": t, "op": 0}, {"t": t + 0.35, "op": 1}, {"t": d, "rot": 4}])],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "MARRÓN O GRIS", "#ffffff", "#7a5a3ae6", 104, y=600)],
             sfx=[(t, "subida", -20)])


@v.plano(95, "por eso, una pelota roja en la hierba: así la vemos nosotros, roja y clara")
def _(d):
    return P(CIELO, [BG("bg_parque"), bota(560, 1500, 260, d, "pelota_roja", alto=180), senala(560, 1500, 0.3, d - 0.05, 170, ORO)],
             cam(1.0, 1.05, (560, 1350)), "corte", hud=[cap(0.15, d - 0.05, "TÚ LA VES ASÍ", "#141414", "#ffd23fe6", 110, y=600)],
             sfx=[(0.1, "pop", -18)])


@v.plano(103, "casi desaparece para ellos: la misma escena como la ve el perro, la pelota se confunde con la hierba")
def _(d):
    return P(CIELO, [BG("bg_parque_perro"), OB("pelota_roja_perro", 560, 1500, 260, z=0.55, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 20}]),
                     PZ("perro_quieto", 260, SP + 60, 420, z=0.5, pie=30, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": -3}])],
             cam(1.0, 1.05, (520, 1350)), "corte", hud=[cap(0.15, d - 0.05, "ÉL LA VE ASÍ", "#ffffff", "#7a5a3ae6", 110, y=600)],
             sfx=[(0.1, "whoosh", -20)])


@v.plano(107, "una azul, en cambio, resalta: en la vista del perro, una pelota azul bota y se ve de lejos")
def _(d):
    return P(CIELO, [BG("bg_parque_perro"), bota(600, 1480, 260, d, "pelota_azul_perro", alto=260), senala(600, 1480, 0.3, d - 0.05, 170, CIAN)]
             + corre(-100, 320, 420, d, suelo=SP + 60, z=0.5),
             cam(1.0, 1.05, (540, 1300)), "corte", hud=[cap(0.2, d - 0.05, "RESALTA", "#141414", "#2ff3ffe6", 130, y=600)],
             sfx=[(0.1, "pop", -16)])


@v.plano(112, "a cambio, ven mejor que nosotros con poca luz: el parque de noche y los ojos del perro brillan")
def _(d):
    return P(OSCURO, [BG("bg_parque_noche"), PZ("perro_quieto", 540, SP + 40, 660, z=0.5, pie=30, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.03}]),
                      brillo(848, 985, 40, "#9affd8", 0.9, 0.6, pulso=[0.3, 0.7])],
             cam(1.0, 1.06, (620, 1150)), "corte", hud=[cap(0.2, d - 0.05, "POCA LUZ", "#ffffff", "#2a3a8ae6", 120, y=600)],
             sfx=[(0.2, "brillo", -18)], energia=0.4)


@v.plano(121, "y notan cualquier movimiento: un pájaro cruza a lo lejos y el perro gira la cabeza")
def _(d):
    return P(CIELO, [BG("bg_parque")] + flip(["vencejo_a", "vencejo_b"], d, 8, base=lambda n: OB(n, 900, 600, 180, z=0.3, keys=[{"t": 0, "x": 1100, "y": 560}, {"t": d, "x": 600, "y": 520, "ease": "lineal"}]))
             + [OB("perro_cara", 420, 1250, 900, z=0.5, keys=[{"t": 0, "rot": 6}, {"t": 0.35, "rot": -10, "ease": "elastico"}, {"t": d, "rot": -12}]),
                flecha([[680, 960], [820, 760]], 0.3, 0.7, MAG, 8, disc=[16, 10], z=0.6)],
             cam(1.0, 1.05, (560, 1100)), "corte", hud=[cap(0.2, d - 0.05, "MOVIMIENTO", "#141414", "#ff3df2e6", 120, y=760)],
             sfx=[(0.3, "whoosh", -20)])


@v.plano(125, "¿de qué color es el juguete favorito de tu perro? (bucle): el perro corre tras la pelota azul en el parque de color")
def _(d):
    return P(CIELO, [BG("bg_parque"), OB("juguete_rojo", 300, 1600, 300, z=0.45, keys=[{"t": 0, "rot": -10}, {"t": d, "rot": 0}]),
                     OB("juguete_azul", 800, 1640, 300, z=0.45, keys=[{"t": 0, "rot": 10}, {"t": d, "rot": 0}])]
             + corre(380, 520, 640, d, fps=8) + [bota(900, 1330, 220, d, alto=320)],
             cam(1.0, 1.12, (600, 1200)), "corte", sfx=[(0.1, "whoosh", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(17, "micro: 1989")(micro(LAB, lambda d: [BG("bg_oficina_gris"), OB("paneles_ay", 540, 1150, 1000, z=0.45)], "1989", sfx="tic", foco=(540, 1100)))
v.plano(34, "micro: tres paneles")(micro(LAB, lambda d: [BG("bg_oficina_gris"), OB("paneles_ay", 540, 1100, 1080, z=0.45, keys=late(0.05, 1, 0.04, 0.3))], "3",
                                         cap_f="#2ff3ffe6", sfx="tic", foco=(540, 1050)))
v.plano(101, "micro: la pelota roja")(micro(CIELO, lambda d: [BG("bg_parque"), OB("pelota_roja", 540, 1300, 420, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 30}])],
                                           None, sfx="golpe", foco=(540, 1300)))

golpes(v, n=5, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-g-02-perros-ven-colores", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1211, "db": -13},
            claves=["perro", "colores", "blanco", "negro", "décadas", "ochenta", "nueve", "Neitz", "prueba", "tres", "paneles", "luz", "distinto",
                    "premio", "Acertaban", "todos", "conos", "dos", "azul", "amarillo", "rojo", "verde", "marrones", "grises", "pelota", "desaparece",
                    "resalta", "poca", "movimiento", "juguete"],
            ep_extra={"sfx_bajo_voz": True})
