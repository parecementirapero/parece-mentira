"""02 · La fresa NO es una baya (y el plátano sí) — método denso, estilo del vídeo largo. Lote 2026-12-03-tarde (Agente 20:00 (Jorge)).
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1203t as C  # noqa: E402
from comun_1203t import *  # noqa: E402,F401,F403
import ilus_1203t  # noqa: E402

SVG = ilus_1203t.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
COC = ["#f4e8d4", "#c8b090"]
CAMPO = ["#8ad0ff", "#e8f6ff"]
OSC2 = ["#141428", "#06060e"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SC = SUELO["bg_cocina"]


def ok(x, y, t0, s=1.0, z=0.9):
    """Marca de «sí» verde que se dibuja."""
    return flecha([[x - 70 * s, y], [x - 20 * s, y + 55 * s], [x + 80 * s, y - 70 * s]], t0, t0 + 0.25, "#2ecc40", 24, punta=False, z=z)


def coc(*els):
    return [BG("bg_cocina"), BANDA(), *els]


@v.plano(0, "gancho: una fresa enorme cae y bota sobre la mesa; la palabra BAYA se tacha")
def _(d):
    t = min(0.55, d * 0.45)
    return P(COC, coc(OB("fresa", 540, 1180, 640, z=0.5, keys=cae(0.0, t, 820, 1180) + [{"t": 0, "rot": -14}, {"t": t, "rot": 0, "ease": "salida"}, {"t": d, "rot": 4}]))
             + tacha(540, 1180, t + 0.1, 230),
             cam(1.08, 1.0, (540, 1150)), vineta=0.35, sfx=[(t * 0.7, "golpe", -12), (t + 0.1, "zap", -16)])


@v.plano(5, "la fresa, o frutilla, no: la fresa gira y se marca en rojo")
def _(d):
    return P(COC, coc(OB("fresa", 540, 1180, 600, z=0.5, keys=[{"t": 0, "rot": -6}, {"t": d, "rot": 6, "ease": "suave"}]),
                      senala(540, 1180, max(0.2, d - 0.9), d - 0.05, 330, ROJO)),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "FRUTILLA", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.15, "pop", -18)])


@v.plano(10, "el plátano, sí: el plátano entra deslizando y se marca con un sí verde")
def _(d):
    return P(COC, coc(OB("platano", 540, 1200, 800, z=0.5, keys=lanza(0.0, 0.4, (1300, 1200), (540, 1200)) + [{"t": 0, "rot": 8}, {"t": 0.4, "rot": 0}]),
                      ok(540, 1000, 0.5)),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.4, d - 0.05, "SÍ ES BAYA", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.0, "whoosh", -18), (0.5, "ding", -16)])


def fila(d, n, t_aparece):
    """Uva, tomate, kiwi y berenjena en fila; van entrando con muelle."""
    piezas = (("uvas", 190, 1180, 300), ("tomate", 450, 1230, 280), ("kiwi_corte", 700, 1230, 260), ("berenjena", 920, 1180, 210))
    els = []
    for i, (nm, x, y, a) in enumerate(piezas[:n]):
        t = t_aparece if i == n - 1 else -1
        ks = (aparece(t, 0.35) if t >= 0 else []) + [{"t": 0, "rot": -3}, {"t": d, "rot": 3}]
        els.append(OB(nm, x, y, a, z=0.5 + i * 0.01, keys=ks))
    return els


@v.plano(13, "y la uva: entra el racimo")
def _(d):
    return P(COC, coc(*fila(d, 1, 0.05)), cam(1.15, 1.2, (300, 1200)), "corte", sfx=[(0.05, "pop", -16)])


@v.plano(16, "el tomate: entra el tomate")
def _(d):
    return P(COC, coc(*fila(d, 2, 0.05)), cam(1.1, 1.12, (380, 1200)), "corte", sfx=[(0.05, "pop", -16)])


@v.plano(18, "el kiwi: entra el kiwi partido")
def _(d):
    return P(COC, coc(*fila(d, 3, 0.05)), cam(1.05, 1.06, (480, 1200)), "corte", sfx=[(0.05, "pop", -16)])


@v.plano(20, "y la berenjena también: entra la berenjena y las cuatro se encienden")
def _(d):
    els = fila(d, 4, 0.05)
    for x in (190, 450, 700, 920):
        els.append(ok(x, 960, 0.5 + x / 4000, 0.6))
    return P(COC, coc(*els), cam(1.0, 1.03, (540, 1200)), "corte", hud=[cap(0.5, d - 0.05, "BAYAS", "#141414", "#5dff8ae6", 130, y=600)], sfx=[(0.05, "pop", -16), (0.5, "ding", -16)])


@v.plano(24, "¿por qué?: una lupa pasa por encima de las frutas")
def _(d):
    return P(COC, coc(*fila(d, 4, -1), OB("lupa", 540, 1150, 420, z=0.7, keys=[{"t": 0, "x": 200}, {"t": d, "x": 880, "ease": "suave"}])),
             cam(1.0, 1.04, (540, 1200)), "corte", hud=[cap(0.1, d - 0.05, "¿POR QUÉ?", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "roce", -18)])


@v.plano(26, "una baya nace de una sola flor: una flor se abre en el campo")
def _(d):
    return P(CAMPO, [BG("bg_granja"), BANDA(), OB("flor_corte", 540, 1150, 760, z=0.5, keys=aparece(0.05, 0.5) + [{"t": 0.5, "rot": -2}, {"t": d, "rot": 2}])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.4, d - 0.05, "1 FLOR", "#141414", "#ff3df2e6", 130, y=600)], sfx=[(0.05, "brillo", -16)])


@v.plano(33, "con un solo ovario: la cámara se acerca al centro de la flor y se marca el ovario")
def _(d):
    return P(CAMPO, [BG("bg_granja"), BANDA(), OB("flor_corte", 540, 1150, 760, z=0.5), senala(540, 1180, 0.15, d - 0.05, 80, MAG)],
             cam(1.4, 1.6, (540, 1180)), "corte", hud=[cap(0.15, d - 0.05, "1 OVARIO", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.15, "ding", -18)])


@v.plano(37, "y por dentro es carne que envuelve las semillas: el kiwi partido gira y se marcan las semillas")
def _(d):
    return P(COC, coc(OB("kiwi_corte", 540, 1200, 700, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0, "rot": 0}, {"t": d, "rot": 25}]),
                      senala(540, 1200, 0.8, d - 0.05, 170, MAG)),
             cam(1.0, 1.06, (540, 1200)), "corte", hud=[cap(0.3, d - 0.05, "CARNE Y SEMILLAS", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(0.0, "pop", -18), (0.8, "ding", -18)])


@v.plano(46, "el plátano cumple: el plátano bota en la mesa con un sí verde")
def _(d):
    return P(COC, coc(OB("platano", 540, 1250, 820, z=0.5, keys=cae(0.0, 0.5, 900, 1250)), ok(540, 1010, 0.5)),
             cam(1.0, 1.05, (540, 1200)), "corte", sfx=[(0.3, "golpe", -14), (0.5, "ding", -16)])


@v.plano(49, "los que comemos tienen semillas diminutas: rodaja de plátano grande y se marcan los puntitos negros")
def _(d):
    return P(COC, coc(OB("platano_corte", 540, 1200, 720, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0, "rot": 0}, {"t": d, "rot": 12}]),
                      senala(540, 1190, 1.0, d - 0.05, 130, MAG)),
             cam(1.0, 1.12, (540, 1200)), "corte", hud=[cap(0.3, d - 0.05, "PUNTITOS = SEMILLAS", "#141414", "#ffd23fe6", 96, y=600)], sfx=[(0.0, "pop", -18), (1.0, "tic", -18)])


@v.plano(58, "pero los plátanos salvajes están llenos de semillas duras: la rodaja salvaje entra junto a la de casa")
def _(d):
    return P(COC, coc(OB("platano_corte", 280, 1200, 430, z=0.5),
                      OB("platano_salvaje", 780, 1200, 470, z=0.5, keys=lanza(0.0, 0.4, (1300, 1200), (780, 1200)) + late(0.9, 2, 0.08)),
                      senala(780, 1200, 1.2, d - 0.05, 260, ROJO)),
             cam(1.0, 1.04, (540, 1200)), "corte", hud=[cap(0.4, d - 0.05, "SALVAJE", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(0.0, "whoosh", -18), (0.9, "golpe", -16)])


@v.plano(67, "¿y la fresa?: la fresa vuelve rodando")
def _(d):
    return P(COC, coc(OB("fresa", 540, 1180, 560, z=0.5, keys=[{"t": 0, "x": -200, "rot": -120}, {"t": 0.5, "x": 540, "rot": 0, "ease": "salida"}, {"t": d, "x": 560, "rot": 4}])),
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.02, d - 0.05, "¿FRESA?", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.0, "whoosh", -18)])


@v.plano(70, "mira esos granitos de fuera: primer plano de la fresa y la lupa sobre los granitos")
def _(d):
    return P(COC, coc(OB("fresa", 540, 1250, 1100, z=0.5), OB("lupa", 640, 1150, 380, z=0.7, keys=[{"t": 0, "x": 760, "y": 1300}, {"t": d, "x": 600, "y": 1100, "ease": "suave"}]),
                      senala(560, 1140, 0.5, d - 0.05, 70, ORO)),
             cam(1.1, 1.3, (560, 1150)), "corte", sfx=[(0.1, "roce", -18), (0.5, "tic", -18)])


@v.plano(75, "no son semillas: un granito amarillo enorme y la palabra semilla tachada")
def _(d):
    return P(COC, coc(OB("fresa", 540, 1400, 1500, z=0.4), OB("aquenio_zoom", 540, 1150, 300, z=0.6, keys=aparece(0.0, 0.3))) + tacha(540, 1150, 0.4, 170),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "SEMILLAS", "#141414", "#ffffffe6", 110, y=600)], sfx=[(0.4, "zap", -16)])


@v.plano(78, "cada uno es un fruto de verdad, con su semilla dentro: el aquenio cortado, con su semilla marcada")
def _(d):
    return P(COC, coc(OB("aquenio_zoom", 540, 1200, 560, z=0.6, keys=aparece(0.0, 0.4) + [{"t": 0, "rot": -4}, {"t": d, "rot": 4}]),
                      senala(540, 1180, 1.6, d - 0.05, 110, MAG)),
             cam(1.0, 1.06, (540, 1200)), "corte", hud=[cap(0.2, d - 0.05, "UN FRUTO", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.0, "pop", -18), (1.6, "ding", -16)])


@v.plano(89, "la parte roja que te comes es la base de la flor, que se hincha: la flor de la fresa se convierte en la fresa partida")
def _(d):
    t = min(1.4, d * 0.4)
    return P(CAMPO, [BG("bg_granja"), BANDA(),
                     OB("flor_fresa", 540, 1150, 760, z=0.5, keys=[{"t": 0, "op": 1, "escala": 1.0}, {"t": t, "op": 1}, {"t": t + 0.4, "op": 0, "escala": 0.8}]),
                     OB("fresa_corte", 540, 1200, 600, z=0.55, keys=[{"t": 0, "op": 0, "escala": 0.3}, {"t": t, "op": 0, "escala": 0.3}, {"t": t + 0.5, "op": 1, "escala": 1.0, "ease": "elastico"}]),
                     senala(540, 1250, t + 0.6, d - 0.05, 170, ROJO)],
             cam(1.0, 1.05, (540, 1180)), "corte", hud=[cap(0.3, d - 0.05, "BASE DE LA FLOR", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(t, "subida", -18), (t + 0.5, "pop", -16)])


@v.plano(104, "con la frambuesa pasa algo parecido: la frambuesa cae en la mesa")
def _(d):
    return P(COC, coc(OB("frambuesa", 540, 1200, 520, z=0.5, keys=cae(0.0, 0.5, 850, 1200))),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "FRAMBUESA", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.3, "golpe", -16)])


@v.plano(110, "es un montón de frutitos pegados: primer plano y se marcan varios frutitos uno a uno")
def _(d):
    els = [OB("frambuesa", 540, 1250, 1000, z=0.5)]
    for i, (x, y) in enumerate(((430, 1080), (620, 1150), (500, 1300), (680, 1360))):
        els.append(senala(x, y, 0.2 + i * 0.3, d - 0.05, 70, ORO))
    return P(COC, coc(*els), cam(1.0, 1.1, (540, 1200)), "corte", hud=[cap(0.3, d - 0.05, "FRUTITOS PEGADOS", "#141414", "#ffd23fe6", 100, y=600)],
             sfx=[(0.2, "tic", -20), (0.5, "tic", -20), (0.8, "tic", -20), (1.1, "tic", -20)])


@v.plano(116, "y la sandía también es una baya: la tajada entra y se marca con un sí")
def _(d):
    return P(COC, coc(OB("sandia_corte", 540, 1220, 840, z=0.5, keys=lanza(0.0, 0.45, (-500, 1220), (540, 1220))), ok(540, 1000, 1.4)),
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.4, d - 0.05, "SANDÍA = BAYA", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.0, "whoosh", -18), (1.4, "ding", -14)],
             energia=0.85)


@v.plano(126, "¿cuál te ha sorprendido más? (bucle): la fresa vuelve a caer entre el plátano y la sandía")
def _(d):
    return P(COC, coc(OB("platano", 230, 1350, 420, z=0.45), OB("sandia_corte", 860, 1350, 400, z=0.45),
                      OB("fresa", 540, 1180, 600, z=0.5, keys=cae(0.0, 0.5, 800, 1180) + [{"t": 0, "rot": -14}, {"t": 0.5, "rot": 0}])),
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "¿CUÁL?", "#141414", "#ff3df2e6", 130, y=600)], sfx=[(0.3, "golpe", -14)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.2, 1.35, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(65, "micro: semillas duras")(micro(COC, lambda d: coc(OB("platano_salvaje", 540, 1200, 900)), "DURAS", "#ffffff", "#ff3d3de6", "golpe", foco=(540, 1200)))
v.plano(122, "micro: baya")(micro(COC, lambda d: coc(OB("sandia_corte", 540, 1220, 1100)), None, sfx="tic", foco=(540, 1150)))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v)
v.construir("2026-12-03-tarde-02-fresa-no-es-baya", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1302, "db": -13},
            claves=["baya", "fresa", "frutilla", "plátano", "uva", "tomate", "kiwi", "berenjena", "flor", "ovario", "carne", "semillas",
                    "diminutas", "puntitos", "negros", "salvajes", "duras", "granitos", "fruto", "roja", "base", "hincha", "frambuesa",
                    "frutitos", "pegados", "sandía", "botánica"],
            ep_extra={"sfx_bajo_voz": True})
