"""03 · Huele esta moneda: el impuesto sobre la orina de Vespasiano — método denso, estilo del vídeo largo. Lote 2026-12-03-tarde (Agente 20:00 (Jorge)).
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1203t as C  # noqa: E402
from comun_1203t import *  # noqa: E402,F401,F403
import ilus_1203t  # noqa: E402

SVG = ilus_1203t.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
DIA = ["#5ab0f0", "#f0f6fa"]
TARDE = ["#ff9a5a", "#ffe8c0"]
TALLER = ["#8a5a3a", "#4a3e30"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SR = SUELO["bg_calle_roma"]
ST = SUELO["bg_taller_roma"]


def gira(d, periodo=0.8, base=1.0):
    """La moneda gira sobre sí misma (escala horizontal que va y viene)."""
    ks, t, s = [], 0.0, 1
    while t <= d + 0.01:
        ks.append({"t": round(t, 3), "ex": base if s > 0 else base * 0.15, "ease": "suave"})
        t += periodo / 2
        s = -s
    return ks


def calle(tarde=False, *els):
    return [BG("bg_calle_roma_tarde" if tarde else "bg_calle_roma"), BANDA(), *els]


@v.plano(0, "gancho: una moneda romana enorme gira y se acerca a la cámara, con ondas de olor que suben")
def _(d):
    return P(DIA, calle(False, OB("moneda_romana", 540, 1150, 760, z=0.5, keys=arranque(540, 1150, d, "abajo", 300, 40) + [{"t": 0, "ex": 1.0}, {"t": 0.6, "ex": 1.0}] + [{**k, "t": k["t"] + 0.6} for k in gira(d, 1.0)][1:]),
                        OB("olor", 540, 820, 300, z=0.55, keys=[{"t": 0, "op": 0.0, "y": 900}, {"t": 0.4, "op": 0.9}, {"t": d, "op": 0.6, "y": 760, "ease": "suave"}])),
             cam(1.12, 1.0, (540, 1100)), vineta=0.35, sfx=[(0.0, "whoosh", -14), (0.3, "brillo", -18)])


@v.plano(3, "¿a qué huele?: Tito acerca la nariz a la moneda")
def _(d):
    return P(DIA, calle(False, OB("tito_huele", 540, 1300, 900, z=0.5, keys=[{"t": 0, "y": 1320}, {"t": d, "y": 1290}]),
                        OB("moneda_romana", 540, 1450, 260, z=0.6, keys=[{"t": 0, "y": 1600}, {"t": d, "y": 1450, "ease": "salida"}]),
                        OB("olor", 540, 1250, 200, z=0.55, keys=[{"t": 0, "op": 0}, {"t": 0.3, "op": 0.9}])),
             cam(1.0, 1.06, (540, 1250)), "corte", sfx=[(0.2, "roce", -18)])


@v.plano(6, "a nada: las ondas de olor se apagan y se tachan")
def _(d):
    return P(DIA, calle(False, OB("moneda_romana", 540, 1150, 600, z=0.5, keys=gira(d, 1.2)),
                        OB("olor", 540, 820, 300, z=0.55, keys=[{"t": 0, "op": 0.9}, {"t": 0.5, "op": 0.15}])) + tacha(540, 830, 0.3, 140),
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "NADA", "#141414", "#ffffffe6", 130, y=600)], sfx=[(0.3, "zap", -16)])


@v.plano(8, "pues salió de la orina: la moneda sale disparada de dentro de una vasija de barro")
def _(d):
    return P(DIA, calle(False, PZ("anfora", 540, SR + 40, 720, z=0.5, keys=late(0.1, 1, 0.06)),
                        OB("moneda_romana", 540, 900, 220, z=0.55, keys=[{"t": 0, "y": 1050, "op": 0}, {"t": 0.15, "op": 1}, {"t": 0.6, "y": 860, "ease": "salida"}] + gira(d, 0.5))),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "ORINA", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.15, "pop", -16)])


@v.plano(13, "hace casi dos mil años: la calle de Roma al atardecer y los años bajan")
def _(d):
    return P(TARDE, calle(True, PZ("anfora", 200, SR + 40, 420, z=0.5), PZ("anfora", 880, SR + 40, 380, z=0.5),
                          OB("moneda_romana", 540, 1150, 300, z=0.55, keys=gira(d, 0.9))),
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.05, d - 0.05, 2026, 70, max(0.6, d * 0.7), "", miles=False, tam=150, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.05, "subida", -18)])


@v.plano(18, "el emperador romano Vespasiano: su busto con corona de laurel y toga")
def _(d):
    return P(TARDE, calle(True, OB("vesp_cara", 540, 1300, 1000, z=0.5, keys=[{"t": 0, "escala": 1.06}, {"t": d, "escala": 1.0, "ease": "suave"}])),
             cam(1.0, 1.04, (540, 1200)), "corte", hud=[cap(0.3, d - 0.05, "VESPASIANO", "#141414", "#ffffffe6", 110, y=600)], sfx=[(0.3, "pop", -18)])


@v.plano(22, "heredó un imperio sin dinero: un cofre abierto y vacío, con telaraña")
def _(d):
    return P(TARDE, calle(True, OB("cofre_vacio", 540, 1200, 760, z=0.5, keys=aparece(0.0, 0.35) + late(0.7, 2, 0.06))),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "SIN DINERO", "#141414", "#ff3d3de6", 120, y=600)], sfx=[(0.0, "golpe", -16)])


@v.plano(27, "después de una guerra civil: las espadas chocan con un destello")
def _(d):
    return P(["#3a0a0a", "#0a0404"], [BG("bg_calle_roma_tarde"), BANDA(),
                                      OB("espadas", 540, 1150, 700, z=0.5, keys=[{"t": 0, "escala": 1.4, "rot": -20}, {"t": 0.3, "escala": 1.0, "rot": 0, "ease": "golpe"}]),
                                      brillo(540, 1110, 220, "#ffffff", 0.9, 0.55, keys=[{"t": 0.28, "op": 0}, {"t": 0.32, "op": 1}, {"t": 0.6, "op": 0}])],
             cam(1.0, 1.05, (540, 1150), temblor=3), "corte", hud=[cap(0.4, d - 0.05, "GUERRA CIVIL", "#ffffff", "#ff3d3de6", 110, y=600)], sfx=[(0.3, "impacto", -14)])


@v.plano(32, "y puso un impuesto sobre el pis: Vespasiano sonríe y una moneda cae en una vasija")
def _(d):
    return P(TARDE, calle(True, OB("vesp_sonrie", 360, 1300, 760, z=0.5), PZ("anfora", 820, SR + 40, 520, z=0.55),
                          OB("moneda_romana", 820, 900, 150, z=0.56, keys=cae(0.5, 1.0, 700, 1020) + gira(d, 0.4))),
             cam(1.0, 1.04, (540, 1200)), "corte", hud=[cap(0.2, d - 0.05, "IMPUESTO", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.9, "ding", -16)])


@v.plano(39, "en Roma la orina valía dinero: la vasija y un montón de monedas al lado, en balanza")
def _(d):
    return P(DIA, calle(False, PZ("anfora", 330, SR + 40, 560, z=0.5), OB("monedas_oro", 760, 1250, 380, z=0.5, keys=aparece(0.4, 0.4)),
                        rotulo(0.2, d, "=", tam=160, color="#ffd23f", capsula=None, x=550, y=1150, hud=False, z=0.6)),
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "VALÍA DINERO", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.4, "ding", -16)])


@v.plano(45, "se recogía en los urinarios públicos y en vasijas: en la esquina de la calle van apareciendo vasijas")
def _(d):
    els = []
    for i, x in enumerate((180, 400, 640, 880)):
        els.append(PZ("anfora", x, SR + 40 + (i % 2) * 20, 420 + (i % 2) * 40, z=0.5 + i * 0.01, keys=aparece(0.15 + i * 0.35, 0.35)))
    return P(DIA, calle(False, *els), cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "VASIJAS", "#141414", "#ffffffe6", 120, y=600)],
             sfx=[(0.15, "pop", -18), (0.5, "pop", -18), (0.85, "pop", -18), (1.2, "pop", -18)])


@v.plano(54, "y se vendía: la vasija va hacia un lado y la moneda hacia el otro")
def _(d):
    return P(DIA, calle(False, PZ("anfora", 300, SR + 40, 520, z=0.5, keys=[{"t": 0, "x": 300}, {"t": d, "x": 720, "ease": "suave"}]),
                        OB("moneda_romana", 780, 1000, 200, z=0.55, keys=[{"t": 0, "x": 780}, {"t": d, "x": 320, "ease": "suave"}] + gira(d, 0.5)),
                        flecha([[380, 800], [700, 800]], 0.1, 0.5, LIMA, 10, z=0.6)),
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "SE VENDÍA", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.1, "roce", -18)])


@v.plano(57, "¿para qué querían pis?: una lupa sobre la vasija")
def _(d):
    return P(DIA, calle(False, PZ("anfora", 540, SR + 40, 640, z=0.5), OB("lupa", 540, 1050, 420, z=0.7, keys=[{"t": 0, "x": 320, "y": 1150}, {"t": d, "x": 700, "y": 950, "ease": "suave"}])),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "¿PARA QUÉ?", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "roce", -18)])


@v.plano(61, "los lavanderos la usaban: un lavandero pisa la ropa dentro de una tina en su taller")
def _(d):
    ks, t, s = [], 0.0, 1
    while t <= d + 0.01:
        ks.append({"t": round(t, 3), "y": (ST + 160) - 520 + 25 + (18 if s > 0 else -18), "ease": "suave"})
        t += 0.3
        s = -s
    return P(TALLER, [BG("bg_taller_roma"), BANDA(), OB("cuba", 540, ST - 60, 760, z=0.45), PZ("lavandero", 540, ST + 160, 1040, z=0.5, keys=ks),
                      OB("cuba_frente", 540, ST + 10, 760, z=0.55)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "LAVANDEROS", "#141414", "#ffffffe6", 110, y=600)], sfx=[(0.2, "agua", -18), (0.8, "agua", -20)])


@v.plano(66, "para limpiar y blanquear las togas de lana: la toga sucia se vuelve blanca y brilla")
def _(d):
    t = min(1.0, d * 0.4)
    return P(TALLER, [BG("bg_taller_roma"), BANDA(),
                      OB("toga_sucia", 540, 1150, 820, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.4, "op": 0}]),
                      OB("toga_tela", 540, 1150, 820, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.4, "op": 1}] + late(t + 0.4, 1, 0.05)),
                      brillo(540, 1150, 400, "#ffffff", 0.5, 0.52, keys=[{"t": t, "op": 0}, {"t": t + 0.4, "op": 0.7}, {"t": d, "op": 0.3}])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(t, d - 0.05, "BLANCAS", "#141414", "#ffffffe6", 120, y=600)], sfx=[(t, "brillo", -16)])


@v.plano(73, "porque al reposar suelta amoníaco: la molécula de amoníaco sale de la tina y flota")
def _(d):
    return P(TALLER, [BG("bg_taller_roma"), BANDA(), OB("cuba", 540, 1500, 700, z=0.45), OB("cuba_frente", 540, 1560, 700, z=0.55),
                      OB("mol_amoniaco", 540, 1100, 420, z=0.6, keys=[{"t": 0, "y": 1450, "escala": 0.3, "op": 0}, {"t": 0.5, "y": 1100, "escala": 1.0, "op": 1, "ease": "salida"}, {"t": d, "y": 1060, "rot": 20}])],
             cam(1.0, 1.05, (540, 1250)), "corte", hud=[cap(0.4, d - 0.05, "AMONÍACO", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.1, "burbuja", -18)])


@v.plano(78, "los curtidores, para trabajar el cuero: el curtidor junto a una piel estirada en su bastidor")
def _(d):
    return P(TALLER, [BG("bg_taller_roma"), BANDA(), PZ("cuero", 680, ST + 20, 760, z=0.5, keys=aparece(0.3, 0.4)),
                      PZ("curtidor", 250, ST + 40, 900, z=0.55, keys=[{"t": 0, "x": 160}, {"t": d, "x": 250, "ease": "suave"}])],
             cam(1.0, 1.04, (480, 1150)), "corte", hud=[cap(0.4, d - 0.05, "CUERO", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.3, "golpe", -18)])


@v.plano(84, "su hijo Tito le dijo que aquello era un asco: Tito arruga la cara, con olor alrededor")
def _(d):
    return P(DIA, calle(False, OB("tito_asco", 540, 1300, 1000, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05, "ease": "suave"}]),
                        OB("olor", 250, 1000, 240, z=0.55, keys=[{"t": 0, "op": 0}, {"t": 1.2, "op": 0}, {"t": 1.6, "op": 0.9}]),
                        OB("olor", 830, 1000, 240, z=0.55, keys=[{"t": 0, "op": 0}, {"t": 1.4, "op": 0}, {"t": 1.8, "op": 0.9}])),
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.3, d - 0.05, "TITO", "#141414", "#ffffffe6", 130, y=600)], sfx=[(1.5, "roce", -18)])


@v.plano(94, "Vespasiano le acercó una moneda de lo recaudado: padre e hijo; la moneda viaja del padre al hijo")
def _(d):
    return P(TARDE, calle(True, OB("vesp_cara", 270, 1350, 640, z=0.5), OB("tito_huele", 820, 1350, 640, z=0.5),
                          OB("moneda_romana", 300, 1350, 180, z=0.6, keys=[{"t": 0, "x": 330, "y": 1350}, {"t": d * 0.8, "x": 760, "y": 1260, "ease": "suave"}] + gira(d, 0.6)),
                          flecha([[380, 1150], [700, 1150]], 0.2, 0.8, ORO, 10, disc=[20, 12], z=0.6)),
             cam(1.0, 1.04, (540, 1250)), "corte", hud=[cap(0.4, d - 0.05, "LO RECAUDADO", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.2, "roce", -18)])


@v.plano(102, "y le preguntó si le molestaba el olor: la moneda bajo la nariz de Tito y las ondas de olor")
def _(d):
    return P(TARDE, calle(True, OB("tito_huele", 540, 1350, 1000, z=0.5), OB("moneda_romana", 540, 1500, 240, z=0.6, keys=gira(d, 0.8)),
                          OB("olor", 540, 1250, 220, z=0.55, keys=[{"t": 0, "op": 0, "y": 1350}, {"t": 0.4, "op": 0.8}, {"t": d, "op": 0.8, "y": 1220}])),
             cam(1.0, 1.08, (540, 1300)), "corte", hud=[cap(0.4, d - 0.05, "¿HUELE?", "#141414", "#ff3df2e6", 130, y=600)], sfx=[(0.3, "roce", -18)])


@v.plano(110, "Tito dijo que no: Tito niega con la cabeza")
def _(d):
    ks, t, s = [], 0.0, 1
    while t <= d + 0.01:
        ks.append({"t": round(t, 3), "rot": 4 * s, "ease": "suave"})
        t += 0.2
        s = -s
    return P(TARDE, calle(True, OB("tito_sorpresa", 540, 1300, 1000, z=0.5, keys=ks)),
             cam(1.0, 1.04, (540, 1250)), "corte", hud=[cap(0.2, d - 0.05, "NO", "#ffffff", "#ff3d3de6", 150, y=600)], sfx=[(0.2, "tic", -18)])


@v.plano(114, "«pues viene de la orina»: Vespasiano sonríe y la moneda vuelve a la vasija")
def _(d):
    return P(TARDE, calle(True, OB("vesp_sonrie", 420, 1300, 900, z=0.5, keys=late(0.2, 2, 0.04)), PZ("anfora", 900, SR + 40, 420, z=0.55),
                          OB("moneda_romana", 900, 950, 140, z=0.56, keys=cae(0.6, 1.1, 800, 1060))),
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.3, d - 0.05, "DE LA ORINA", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(1.0, "ding", -16)])


@v.plano(119, "de ahí la frase «el dinero no huele»: la moneda gira enorme con la frase en latín")
def _(d):
    return P(DIA, calle(False, OB("moneda_romana", 540, 1150, 820, z=0.5, keys=aparece(0.0, 0.4) + gira(d, 0.9)), brillo(540, 1150, 500, ORO, 0.4, 0.45)),
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.4, d - 0.05, "PECUNIA NON OLET", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(0.0, "subida", -16), (0.4, "brillo", -16)],
             energia=0.85)


@v.plano(127, "y en Italia y en Francia, los urinarios públicos todavía llevan su nombre: un urinario de calle verde en una acera de hoy")
def _(d):
    return P(DIA, [BG("bg_paris"), BANDA(), PZ("vespasiana", 540, SUELO["bg_paris"] + 20, 1000, z=0.5, keys=aparece(0.1, 0.4)),
                   OB("vesp_cara", 880, 900, 260, z=0.6, keys=aparece(1.6, 0.4)), flecha([[820, 1020], [680, 1150]], 1.8, 2.2, ORO, 10, z=0.62)],
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(1.0, d - 0.05, "VESPASIANA", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.1, "pop", -18), (1.6, "ding", -16)])


@v.plano(140, "¿pagarías tú ese impuesto? (bucle): la moneda gira y se acerca como al principio")
def _(d):
    return P(DIA, calle(False, OB("moneda_romana", 540, 1150, 700, z=0.5, keys=[{"t": 0, "escala": 0.9}, {"t": d, "escala": 1.05, "ease": "suave"}] + gira(d, 0.7)),
                        OB("olor", 540, 820, 300, z=0.55, keys=[{"t": 0, "op": 0.0}, {"t": 0.5, "op": 0.8}])),
             cam(1.0, 1.08, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "¿PAGARÍAS?", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.1, "brillo", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.2, 1.35, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(37, "micro: pis")(micro(TARDE, lambda d: calle(True, PZ("anfora", 540, SR + 40, 800)), "PIS", sfx="golpe", foco=(540, 1100)))
v.plano(92, "micro: asco")(micro(DIA, lambda d: calle(False, OB("tito_asco", 540, 1300, 1200)), None, sfx="tic", foco=(540, 1150)))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v)
v.construir("2026-12-03-tarde-03-dinero-no-huele", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1303, "db": -13},
            claves=["Huele", "moneda", "nada", "orina", "dos", "mil", "años", "emperador", "Vespasiano", "dinero", "guerra", "civil", "impuesto",
                    "pis", "Roma", "urinarios", "vasijas", "vendía", "lavanderos", "togas", "lana", "amoníaco", "curtidores", "cuero", "Tito",
                    "asco", "olor", "huele", "Italia", "Francia", "nombre"],
            ep_extra={"sfx_bajo_voz": True})
