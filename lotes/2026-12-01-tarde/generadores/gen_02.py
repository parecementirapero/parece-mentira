"""02 · Su hipo duró décadas (Charles Osborne y qué es el hipo) — método denso, estilo del vídeo largo. Lote 2026-12-01-tarde (Agente 20:00 (Jorge)).
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1201t as C  # noqa: E402
from comun_1201t import *  # noqa: E402,F401,F403
import ilus_1201t  # noqa: E402

SVG = ilus_1201t.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
CEL = ["#0b0f24", "#1b1340"]
GRANJA = ["#5a8ac0", "#3a2614"]
CHARCA = ["#2a6a5a", "#06201a"]
CIAN, MAG, LIMA, AMB, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SG = SUELO["bg_granja"]


def hipa(cara, hic, x, y, ancho, d, cada=0.6, t0=0.1, salto=40):
    """Busto que hipa: en cada golpe pega un respingo y cambia a la cara de «hic»."""
    ky, kc, kh = [{"t": 0, "y": y}], [{"t": 0, "op": 1}], [{"t": 0, "op": 0}]
    tb, golpes = t0, []
    while tb < d - 0.1:
        ky += [{"t": round(tb, 3), "y": y}, {"t": round(tb + 0.07, 3), "y": y - salto, "ease": "salida"}, {"t": round(tb + 0.3, 3), "y": y, "ease": "suave"}]
        kc += [{"t": round(tb, 3), "op": 1}, {"t": round(tb + 0.001, 3), "op": 0}, {"t": round(tb + 0.22, 3), "op": 0}, {"t": round(tb + 0.221, 3), "op": 1}]
        kh += [{"t": round(tb, 3), "op": 0}, {"t": round(tb + 0.001, 3), "op": 1}, {"t": round(tb + 0.22, 3), "op": 1}, {"t": round(tb + 0.221, 3), "op": 0}]
        golpes.append(tb)
        tb += cada
    els = [OB(cara, x, y, ancho, z=0.5, keys=ky + kc), OB(hic, x, y, ancho, z=0.51, keys=ky + kh)]
    return els, [(round(t, 3), "pop", -16) for t in golpes]


@v.plano(0, "gancho: la cara enorme de Charles pega un respingo de hipo, «HIC»")
def _(d):
    els, s = hipa("osb_cara", "osb_hic", 540, 1100, 1150, d, 0.55, 0.0, 60)
    return P(GRANJA, [BG("bg_granja")] + els + [onda(540, 820, 0.0, r1=380, color=AMB, dur=0.5), onda(540, 820, 0.55, r1=380, color=AMB, dur=0.5)],
             cam(1.0, 1.1, (540, 1000)), vineta=0.35, sfx=s)


@v.plano(4, "sesenta y ocho años sin parar: el contador de años corre mientras hipa")
def _(d):
    els, s = hipa("osb_cara", "osb_hic", 540, 1150, 1000, d, 0.6, 0.2, 40)
    return P(GRANJA, [BG("bg_granja")] + els, cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 68, max(0.6, d * 0.7), " AÑOS", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600)], sfx=s)


@v.plano(10, "Charles Osborne: el granjero de pie delante del granero")
def _(d):
    return P(GRANJA, [BG("bg_granja"), PZ("osb_pie", 400, SG + 300, 980, z=0.5, keys=aparece(0.0))], cam(1.0, 1.05, (500, 1100)), "corte",
             hud=[cap(0.2, d - 0.05, "CHARLES OSBORNE", "#141414", "#ffffffe6", 90, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(14, "mil novecientos veintidós: el año en la granja")
def _(d):
    return P(GRANJA, [BG("bg_granja"), PZ("osb_pie", 400, SG + 300, 980, z=0.5, keys=[{"t": 0, "x": 400}, {"t": d, "x": 440}])], cam(1.1, 1.2, (600, 1000)), "corte",
             hud=[contador(0.05, d - 0.05, 1900, 1922, max(0.5, d * 0.6), "", miles=False, tam=150, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.05, "tic", -20)])


@v.plano(17, "intentando pesar un cerdo enorme: el cerdo sube a la báscula y la aguja salta")
def _(d):
    return P(GRANJA, [BG("bg_granja"), PZ("bascula", 700, SG + 380, 820, z=0.45),
                      PZ("cerdo", 700, SG + 300, 420, z=0.55, keys=cae(0.0, 0.6, SG - 200, SG + 300 - 210)),
                      PZ("osb_pie", 220, SG + 360, 900, z=0.5)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "PESAR UN CERDO", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(0.45, "golpe", -16)])


@v.plano(21, "micro: el cerdo enorme de cerca")
def _(d):
    return P(GRANJA, [BG("bg_granja"), OB("cerdo", 540, 1150, 1000, z=0.55, keys=late(0.05, 2, 0.06, 0.35))], cam(1.0, 1.08, (540, 1100)), "corte",
             hud=[cap(0.0, d - 0.02, "≈160 KG", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.02, "golpe", -18)])


@v.plano(22, "y no paró hasta casi el final de su vida: Charles mayor, todavía hipando")
def _(d):
    els, s = hipa("osb_viejo", "osb_viejo", 540, 1150, 1000, d, 0.6, 0.2, 35)
    return P(["#3a3a4a", "#14141c"], [BG("bg_ventana_invierno")] + els, cam(1.0, 1.06, (540, 1050)), "corte",
             hud=[cap(0.4, d - 0.05, "HASTA 1990", "#141414", "#ffffffe6", 120, y=600)], sfx=s)


@v.plano(32, "entre veinte y cuarenta hipos por minuto: hipa muy deprisa")
def _(d):
    els, s = hipa("osb_cara", "osb_hic", 540, 1150, 1000, d, 0.32, 0.05, 30)
    return P(GRANJA, [BG("bg_granja")] + els, cam(1.05, 1.1, (540, 1050)), "corte",
             hud=[cap(0.1, d - 0.05, "20-40 POR MINUTO", "#141414", "#2ff3ffe6", 100, y=600)], sfx=s)


@v.plano(39, "más de cuatrocientos millones en total: el contador se dispara")
def _(d):
    els, s = hipa("osb_cara", "osb_hic", 540, 1250, 800, d, 0.3, 0.05, 20)
    return P(CEL, [BG("bg_via_lactea")] + els, cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 400, max(0.6, d * 0.7), " MILLONES", miles=False, tam=110, color="#141414", capsula="#ff3df2e6", y=560, contar_prefijo="+")], sfx=s)


@v.plano(45, "aun así, se casó dos veces: dos alianzas que se juntan")
def _(d):
    return P(["#3a2a1a", "#120a06"], [BG("bg_estudio_1800"), OB("anillos", 540, 1050, 760, z=0.55, keys=aparece(0.2) + late(0.8, 1, 0.08, 0.4))],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.5, d - 0.05, "2 BODAS", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.2, "ding", -16)])


@v.plano(51, "y tuvo ocho hijos: ocho bebés aparecen uno a uno")
def _(d):
    els = []
    for i in range(8):
        fila, col = divmod(i, 4)
        els.append(OB("bebe", 170 + col * 247, 900 + fila * 420, 300, z=0.5 + fila * 0.01, keys=aparece(0.05 + i * 0.09)))
    return P(["#3a2a1a", "#120a06"], [BG("bg_estudio_1800")] + els, cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[contador(0.05, d - 0.05, 1, 8, 0.75, " HIJOS", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.05 + i * 0.09, "pop", -22) for i in range(8)])


@v.plano(55, "pero ¿qué es el hipo?: una chica hipa en su cocina")
def _(d):
    els, s = hipa("hip_cara", "hip_hic", 540, 1150, 1000, d, 0.7, 0.3, 40)
    return P(["#e8d8c0", "#6a5040"], [BG("bg_cocina")] + els, cam(1.0, 1.06, (540, 1050)), "corte",
             hud=[cap(0.3, d - 0.05, "¿QUÉ ES?", "#141414", "#ffd23fe6", 140, y=600)], sfx=s)


@v.plano(60, "tu diafragma, el músculo que te ayuda a respirar: corte del pecho y se señala el diafragma")
def _(d):
    return P(CEL, [BG("bg_cerebro"), OB("torso_a", 540, 1080, 760, z=0.5, keys=aparece(0.0)), senala(540, 1170, 0.5, d - 0.05, 260, LIMA)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "DIAFRAGMA", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.5, "ding", -18)])


@v.plano(63, "micro: el músculo de respirar, el pecho sube y baja")
def _(d):
    return P(CEL, [BG("bg_cerebro"), OB("torso_a", 540, 1080, 900, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d * 0.5, "escala": 1.04, "ease": "suave"}, {"t": d, "escala": 1.0, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.05, d - 0.05, "PARA RESPIRAR", "#141414", "#ffffffe6", 100, y=600)], sfx=[(0.05, "roce", -22)])


@v.plano(69, "se contrae de golpe: el diafragma baja de un tirón")
def _(d):
    return P(CEL, [BG("bg_cerebro"), OB("torso_a", 540, 1080, 760, z=0.5, keys=[{"t": 0, "op": 1}, {"t": 0.2, "op": 1}, {"t": 0.21, "op": 0}]),
                   OB("torso_b", 540, 1080, 760, z=0.51, keys=[{"t": 0, "op": 0}, {"t": 0.2, "op": 0}, {"t": 0.21, "op": 1}] + late(0.21, 1, 0.05, 0.25))],
             cam(1.0, 1.05, (540, 1150), temblor=0), "corte", hud=[cap(0.25, d - 0.05, "¡DE GOLPE!", "#ffffff", "#c0392be6", 130, y=600)], sfx=[(0.2, "golpe", -14)])


@v.plano(73, "entra aire deprisa: flecha de aire que baja por la tráquea")
def _(d):
    return P(CEL, [BG("bg_cerebro"), OB("torso_b", 540, 1080, 760, z=0.5), flecha([[540, 520], [540, 900]], 0.05, min(0.4, d * 0.4), CIAN, 16, z=0.7)],
             cam(1.0, 1.05, (540, 900)), "corte", hud=[cap(0.2, d - 0.05, "AIRE DEPRISA", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.05, "whoosh", -16)])


@v.plano(77, "una fracción de segundo después: un cronómetro de milésimas")
def _(d):
    return P(CEL, [BG("bg_cerebro"), OB("glotis_a", 540, 1150, 760, z=0.5)], cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 35, max(0.5, d * 0.6), " MILÉSIMAS", miles=False, tam=100, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.05, "tic", -20)])


@v.plano(82, "la garganta se cierra: la glotis se cierra de golpe")
def _(d):
    t = min(0.9, d * 0.5)
    return P(CEL, [BG("bg_cerebro"), OB("glotis_a", 540, 1150, 760, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.01, "op": 0}]),
                   OB("glotis_b", 540, 1150, 760, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.01, "op": 1}]),
                   senala(492, 1250, 0.1, d - 0.05, 90, ROJO)],
             cam(1.2, 1.5, (520, 1220)), "corte", hud=[cap(t, d - 0.05, "SE CIERRA", "#ffffff", "#c0392be6", 120, y=600)], sfx=[(t, "golpe", -16)])


@v.plano(86, "hic: la chica pega el respingo")
def _(d):
    els, s = hipa("hip_cara", "hip_hic", 540, 1150, 1100, d, 5.0, 0.05, 60)
    return P(["#e8d8c0", "#6a5040"], [BG("bg_cocina")] + els + [onda(540, 900, 0.05, r1=420, color=AMB, dur=0.6)], cam(1.0, 1.08, (540, 1000)), "corte",
             hud=[cap(0.05, d - 0.05, "¡HIC!", "#141414", "#ffd23fe6", 160, y=600)], sfx=s)


@v.plano(87, "lo raro es que ya hipabas antes de nacer: el feto en la bolsa da respingos")
def _(d):
    ks = aparece(0.0)
    tb = 0.6
    while tb < d - 0.2:
        ks += [{"t": round(tb, 3), "y": 1100}, {"t": round(tb + 0.07, 3), "y": 1075, "ease": "salida"}, {"t": round(tb + 0.3, 3), "y": 1100, "ease": "suave"}]
        tb += 0.7
    return P(["#3a0a14", "#12040a"], [OB("feto", 540, 1100, 860, z=0.5, keys=ks), brillo(540, 1100, 520, "#ff8a7a", 0.4, 0.3)],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.5, d - 0.05, "ANTES DE NACER", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(0.6, "pop", -20), (1.3, "pop", -20)])


@v.plano(96, "desde la semana diez del embarazo: el contador de semanas")
def _(d):
    return P(["#3a0a14", "#12040a"], [OB("feto", 540, 1100, 700, z=0.5, keys=[{"t": 0, "rot": -4}, {"t": d, "rot": 4, "ease": "suave"}]), brillo(540, 1100, 420, "#ff8a7a", 0.4, 0.3)],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 10, max(0.5, d * 0.6), " SEMANAS", miles=False, tam=110, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.05, "tic", -20)])


@v.plano(102, "una idea es que es un resto de antepasados que respiraban con branquias: un renacuajo nada")
def _(d):
    return P(CHARCA, [polvo("#bff0d0", 40, sem=4), OB("renacuajo", 540, 1050, 760, z=0.5, keys=[{"t": 0, "x": 200, "rot": -4}, {"t": d * 0.5, "x": 560, "rot": 4, "ease": "suave"}, {"t": d, "x": 700, "rot": -2, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.4, d - 0.05, "UN RESTO ANTIGUO", "#141414", "#5dff8ae6", 100, y=600)], sfx=[(0.1, "agua", -20)])


@v.plano(112, "que respiraban con branquias: se señalan las branquias")
def _(d):
    return P(CHARCA, [polvo("#bff0d0", 40, sem=5), OB("renacuajo", 540, 1050, 980, z=0.5, keys=[{"t": 0, "rot": 2}, {"t": d, "rot": -3}]), senala(660, 1050, 0.2, d - 0.05, 230, ROJO)],
             cam(1.0, 1.05, (600, 1050)), "corte", hud=[cap(0.3, d - 0.05, "BRANQUIAS", "#ffffff", "#c0392be6", 120, y=600)], sfx=[(0.2, "burbuja", -18)])


@v.plano(115, "como los renacuajos: el renacuajo se aleja nadando")
def _(d):
    return P(CHARCA, [polvo("#bff0d0", 50, sem=6), OB("renacuajo", 540, 1050, 600, z=0.5, keys=[{"t": 0, "x": 420}, {"t": d, "x": 860, "ease": "lineal"}])],
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.1, d - 0.05, "RENACUAJOS", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.1, "burbuja", -20)])


@v.plano(118, "otra, que ayuda a los bebés a sacar el aire de la tripa: el bebé y burbujas de aire que suben")
def _(d):
    burb = [OB("gota", 540 + dx, 1000, 70, z=0.6, keys=[{"t": 0, "op": 0}, {"t": t0, "op": 0.9, "y": 1000}, {"t": t0 + 0.9, "op": 0, "y": 640, "ease": "salida"}])
            for dx, t0 in ((-40, 0.4), (30, 0.8), (-10, 1.2), (50, 1.6), (-60, 2.0))]
    return P(["#e8e0f0", "#8a7aa0"], [BG("bg_dormitorio"), OB("bebe", 540, 1200, 720, z=0.5, keys=aparece(0.0))] + burb, cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[cap(0.6, d - 0.05, "AIRE FUERA", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.4, "burbuja", -18), (0.8, "burbuja", -18), (1.2, "burbuja", -18)])


@v.plano(131, "para que les quepa más leche: aparece el biberón")
def _(d):
    return P(["#e8e0f0", "#8a7aa0"], [BG("bg_dormitorio"), OB("bebe", 400, 1200, 640, z=0.5), OB("biberon", 800, 1100, 240, z=0.55, keys=aparece(0.1) + late(0.6, 1, 0.08, 0.4))],
             cam(1.0, 1.05, (560, 1100)), "corte", hud=[cap(0.3, d - 0.05, "MÁS LECHE", "#141414", "#ffffffe6", 120, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(137, "¿remedio seguro?: agua, un vaso, la chica duda")
def _(d):
    return P(["#e8d8c0", "#6a5040"], [BG("bg_cocina"), OB("hip_bebe", 380, 1150, 900, z=0.5), OB("botella_agua", 830, 1150, 200, z=0.55, keys=aparece(0.1))],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.1, d - 0.05, "¿REMEDIO?", "#141414", "#ffd23fe6", 140, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(139, "no hay ninguno: el médico niega y el agua queda tachada")
def _(d):
    return P(OSC, [BG("bg_oficina_gris"), PZ("medico_1", 360, 1720, 900, z=0.5, keys=[{"t": 0, "rot": -2}, {"t": 0.3, "rot": 2}, {"t": 0.6, "rot": -2}, {"t": 0.9, "rot": 0}]),
                   OB("botella_agua", 820, 1150, 200, z=0.55)] + tacha(820, 1150, 0.3, 150),
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "NINGUNO", "#ffffff", "#c0392be6", 140, y=600)], sfx=[(0.3, "zap", -18)])


@v.plano(142, "¿cuál usas tú? (bucle): vuelve Charles hipando")
def _(d):
    els, s = hipa("osb_cara", "osb_hic", 540, 1100, 1150, d, 0.55, 0.15, 60)
    return P(GRANJA, [BG("bg_granja")] + els, cam(1.0, 1.06, (540, 1000)), "corte", sfx=s)


golpes(v, n=12, deja=1.0, maximo=0.7)
partir(v)
v.construir("2026-12-01-tarde-02-hipo", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1202, "db": -13},
            claves=["hipo", "décadas", "Sesenta", "ocho", "años", "Charles", "Osborne", "mil", "novecientos", "veintidós", "cerdo", "vida", "veinte", "cuarenta",
                    "minuto", "cuatrocientos", "millones", "casó", "hijos", "diafragma", "respirar", "golpe", "aire", "garganta", "cierra", "hic",
                    "nacer", "diez", "branquias", "renacuajos", "bebés", "leche", "Remedio", "ninguno"],
            ep_extra={"sfx_bajo_voz": True})
