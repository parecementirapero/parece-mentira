"""03 · «Aquí hay dragones» casi no aparece en los mapas antiguos (solo en el globo de cobre de hacia 1510; los mapas sí dibujaban
monstruos marinos) — método denso, estilo del vídeo largo.
Lote 2026-12-10-banco-n. EXPERIMENTO del lote: gancho de orden («Busca dragones en este mapa.»).
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210n as C  # noqa: E402
from comun_1210n import *  # noqa: E402,F401,F403
import ilus_1210n  # noqa: E402

SVG = ilus_1210n.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
PERG = ["#3a2a1a", "#140c08"]
MAR = ["#0e2a3a", "#05101a"]
VELA = ["#2a1c14", "#0c0806"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
MX, MY, MA = 540, 1000, 1200   # el mapa en pantalla
SM = MA / 1000


def mp(px, py, x=MX, y=MY, s=SM):
    """Punto del lienzo del mapa (1000×1400) → pantalla."""
    return (x + (px - 500) * s, y + (py - 700) * s)


def vaiven(x, y, d, amp=4, periodo=0.8, dy=8):
    """El monstruo se balancea (giro y subida) mientras dura el plano."""
    ks, t, s = [], 0.0, 1
    while t <= d + 0.01:
        ks.append({"t": round(t, 3), "x": x, "y": y + s * dy, "rot": s * amp, "ease": "suave"})
        t += periodo / 2
        s = -s
    return ks


def monstruos(d, t0=None, paso=0.25, esc=1.0, z=0.45):
    """Los monstruos dibujados en los mares del mapa (si `t0`, aparecen uno a uno desde t0)."""
    lista = (("serpiente_barco", 360, 700, 380), ("ballena_monstruo", 650, 1230, 400), ("langosta", 430, 1560, 300), ("calamar", 820, 760, 170))
    els = []
    for i, (n, x, y, an) in enumerate(lista):
        x, y = MX + (x - MX) * esc, MY + (y - MY) * esc
        k = vaiven(x, y, d, 3 + i, 0.7 + i * 0.15, 6)
        if t0 is not None:
            k = aparece(t0 + i * paso, 0.35) + k
        els.append(OB(n, x, y, an * esc, z=z + i * 0.001, keys=k))
    return els


def mapa(keys=None, esc=1.0, z=0.4):
    return [OB("mapa_viejo", MX, MY, MA * esc, z=z, keys=keys)]


def lupa(d, recorrido, z=0.7, ancho=420):
    """La lupa recorre el mapa (lista de puntos del centro del cristal)."""
    ks = []
    for i, (x, y) in enumerate(recorrido):
        ks.append({"t": round(i * d / max(1, len(recorrido) - 1), 3), "x": x + ancho * 0.12, "y": y + ancho * 0.38, "ease": "suave"})
    return OB("lupa", recorrido[0][0], recorrido[0][1], ancho, z=z, keys=ks)


def globo(d, x=540, y=1050, ancho=900, fps=6.0, z=0.5):
    return flip(["globo_cobre_a", "globo_cobre_b", "globo_cobre_c"], d, fps, base=lambda n: OB(n, x, y, ancho, z=z))


def gp(px, py, x=540, y=1050, ancho=900):
    s = ancho / 800
    return (x + (px - 400) * s, y + (py - 400) * s)


@v.plano(0, "gancho (orden): el mapa antiguo enorme con sus monstruos y una lupa grande que lo recorre buscando")
def _(d):
    return P(PERG, mapa(keys=[{"t": 0, "escala": 1.06}, {"t": d, "escala": 1.0}]) + monstruos(d) +
             [lupa(d, [(900, 1500), (380, 760), (660, 1180), (420, 1500)], ancho=520), brillo(540, 1000, 500, "#ffd8a0", 0.3, 0.3, pulso=[0.2, 0.9])],
             cam(1.0, 1.08, (540, 1050)), vineta=0.55, sfx=[(0.0, "whoosh", -14), (0.4, "roce", -18), (1.2, "roce", -18)], energia=0.8)


@v.plano(5, "verás monstruos: la cámara se acerca a la serpiente y la ballena del mapa")
def _(d):
    return P(PERG, mapa() + monstruos(d) + [senala(360, 700, 0.1, d - 0.05, 200, MAG), senala(650, 1230, 0.25, d - 0.05, 220, MAG)],
             cam(1.25, 1.35, (500, 950)), "corte", hud=[cap(0.15, d - 0.05, "MONSTRUOS", "#141414", "#ff3df2e6", 110, y=560)], sfx=[(0.1, "pop", -18), (0.25, "pop", -18)])


@v.plano(7, "pero no la frase: la lupa pasa por los mares vacíos de letras")
def _(d):
    return P(PERG, [BG("bg_mesa_mapas")] + mapa() + monstruos(d) + [lupa(d, [(260, 1100), (800, 900)], ancho=480)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "¿LA FRASE?", "#ffffff", "#141414e6", 120, y=560)], sfx=[(0.1, "roce", -18)])


@v.plano(11, "«aquí hay dragones» casi no sale en los mapas antiguos: la frase sobre el mapa y una cruz roja")
def _(d):
    t = max(0.8, v.w(14) - v.w(11))
    return P(PERG, mapa(keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]) + monstruos(d) + tacha(540, 1050, t + 0.6, 230),
             cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[cap(0.05, d - 0.05, "«AQUÍ HAY DRAGONES»", "#141414", "#ffd23fe6", 84, y=600)], sfx=[(0.05, "pop", -16), (t + 0.6, "zap", -14)])


@v.plano(21, "que se sepa, está en uno solo: el globo de cobre que gira en la biblioteca")
def _(d):
    return P(VELA, [BG("bg_biblioteca")] + globo(d) + [brillo(540, 1050, 520, ORO, 0.4, 0.4, pulso=[0.2, 0.9])],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "UNO SOLO", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "whoosh", -18), (0.3, "ding", -16)])


@v.plano(28, "un pequeño globo de cobre: el globo de cerca, brilla el metal")
def _(d):
    return P(VELA, [BG("bg_biblioteca")] + globo(d, 540, 1080, 1100, 8.0) + [brillo(400, 860, 200, "#fff4e0", 0.6, 0.6, pulso=[0.4, 0.6])],
             cam(1.0, 1.06, (540, 1080)), "corte", hud=[cap(0.1, d - 0.05, "COBRE", "#141414", "#ffb07ae6", 120, y=560)], sfx=[(0.1, "brillo", -16)])


@v.plano(33, "de hacia 1510: los años corren sobre el globo")
def _(d):
    return P(VELA, [BG("bg_biblioteca")] + globo(d, 540, 1100, 800) + [polvo("#fff1c8", 24, (0, 600, 1080, 1500), 3)],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.05, d - 0.05, 1400, 1510, max(0.6, d * 0.5), "", miles=False, contar_prefijo="≈", tam=130, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.05, "subida", -18)])


@v.plano(38, "está en latín, «hic sunt dracones»: el globo de cerca, un anillo sobre la inscripción")
def _(d):
    x, y = gp(470, 420, 540, 1050, 1200)
    return P(VELA, [BG("bg_biblioteca")] + globo(d, 540, 1050, 1200, 3.0) + [senala(x, y, 0.2, d - 0.05, 120, CIAN), brillo(x, y, 140, CIAN, 0.6, 0.6, pulso=[0.3, 0.8])],
             cam(1.2, 1.35, (x, y)), "corte", hud=[amarillo(0.25, d - 0.05, "HIC SUNT DRACONES", y=640, tam=92, color=CIAN)], sfx=[(0.2, "pop", -16)])


@v.plano(44, "junto a la costa de Asia: flecha hacia la costa grabada en el globo")
def _(d):
    x, y = gp(470, 420)
    return P(VELA, [BG("bg_biblioteca")] + globo(d) + [flecha([[880, 1650], [x + 40, y + 60]], 0.1, 0.5, LIMA, 9, z=0.7), senala(x, y, 0.4, d - 0.05, 90, LIMA)],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "COSTA DE ASIA", "#141414", "#5dff8ae6", 100, y=560)], sfx=[(0.1, "trazo", -18)])


@v.plano(50, "¿entonces de dónde viene la idea?: el cartógrafo pensativo en su taller, de noche")
def _(d):
    return P(VELA, [BG("bg_mesa_mapas"), OB("cartografo", 540, 1250, 950, z=0.5, keys=[{"t": 0, "escala": 1.0, "x": 560}, {"t": d, "escala": 1.04, "x": 520}]),
                    brillo(160, 1160, 160, "#ffb860", 0.6, 0.55, pulso=[0.25, 0.7]), brillo(930, 1160, 160, "#ffb860", 0.6, 0.55, pulso=[0.3, 0.7])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "¿DE DÓNDE?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(56, "de los dibujos: la pluma dibuja una serpiente en el mapa")
def _(d):
    return P(VELA, [BG("bg_mesa_mapas"), OB("mapa_viejo", 540, 1250, 900, z=0.4, keys=[{"t": 0, "rot": -4}]),
                    OB("serpiente_barco", 420, 1050, 320, z=0.45, keys=[{"t": 0, "op": 0}, {"t": 0.2, "op": 0}, {"t": 0.8, "op": 1}]),
                    OB("pluma_tintero", 640, 1000, 340, z=0.6, keys=[{"t": 0, "x": 600, "y": 980, "rot": -10}, {"t": d * 0.5, "x": 520, "y": 1060, "rot": 5, "ease": "suave"}, {"t": d, "x": 600, "y": 1000, "rot": -6, "ease": "suave"}])],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "DIBUJOS", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.2, "trazo", -18)])


@v.plano(59, "muchos mapas sí llenaban el mar de monstruos: aparecen uno a uno en los mares")
def _(d):
    return P(PERG, [BG("bg_mesa_mapas")] + mapa() + monstruos(d, t0=0.1, paso=0.22), cam(1.05, 1.0, (540, 1050)), "corte",
             hud=[cap(0.3, d - 0.05, "EL MAR, LLENO", "#141414", "#ff3df2e6", 110, y=560)], sfx=[(0.1, "pop", -18), (0.32, "pop", -18), (0.54, "pop", -18), (0.76, "pop", -18)])


@v.plano(67, "en 1539, la Carta Marina: otro mapa enorme que se despliega")
def _(d):
    return P(PERG, [BG("bg_mesa_mapas")] + mapa(keys=[{"t": 0, "ex": 0.05, "op": 0}, {"t": 0.05, "op": 1}, {"t": 0.4, "ex": 1.0, "ease": "salida"}], esc=0.85)
             + monstruos(d, t0=0.4, paso=0.1, esc=0.85),
             cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[contador(0.05, d - 0.05, 1510, 1539, max(0.5, d * 0.3), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=560),
                  cap(0.3, d - 0.05, "CARTA MARINA", "#ffffff", "#141414e6", 90, y=740)],
             sfx=[(0.05, "roce", -16), (0.4, "golpe", -20)])


@v.plano(76, "un mapa del norte de Europa: la cámara sube a la parte de arriba del mapa, con costas frías")
def _(d):
    return P(PERG, mapa() + monstruos(d) + [polvo("#ffffff", 30, (0, 300, 1080, 900), 5, "nieve")], cam(1.3, 1.4, (380, 800), (420, 700)), "corte",
             hud=[contexto(0.15, d - 0.05, "NORTE DE EUROPA")], sfx=[(0.1, "whoosh", -18)])


@v.plano(82, "dibujó una serpiente enroscada en un barco: la serpiente enorme aprieta el barco en el mar")
def _(d):
    return P(MAR, [BG("bg_mar_abierto"), OB("serpiente_barco", 540, 1150, 1150, z=0.5, keys=arranque(540, 1150, d, "abajo", 160, 20)),
                   polvo("#dff4ff", 30, (0, 1200, 1080, 1700), 6)],
             cam(1.0, 1.06, (540, 1100), temblor=3), "corte", hud=[cap(0.3, d - 0.05, "SERPIENTE", "#ffffff", "#ff3d3de6", 120, y=560)],
             sfx=[(0.1, "ola", -16), (0.4, "impacto", -16)], energia=0.8)


@v.plano(89, "también ballenas que atacan a los marineros: la ballena con colmillos embiste un barco")
def _(d):
    t = max(0.6, d * 0.5)
    return P(MAR, [BG("bg_mar_abierto"), OB("bergantin", 320, 1050, 560, z=0.45, keys=[{"t": 0, "rot": 0}, {"t": t, "rot": 0}, {"t": t + 0.1, "rot": -8, "ease": "salida"}, {"t": d, "rot": -2}]),
                   OB("ballena_monstruo", 760, 1250, 820, z=0.5, keys=[{"t": 0, "x": 1100}, {"t": t, "x": 620, "ease": "entrada"}, {"t": d, "x": 650}])],
             cam(1.0, 1.06, (540, 1150), temblor=2), "corte", hud=[cap(0.2, d - 0.05, "BALLENAS", "#ffffff", "#ff3d3de6", 120, y=560)],
             sfx=[(0.1, "ola", -16), (t, "golpe", -12)])


@v.plano(96, "y una langosta gigante: la langosta avanza abriendo las pinzas")
def _(d):
    return P(MAR, [BG("bg_atlantico"), OB("langosta", 540, 1250, 980, z=0.5, keys=[{"t": 0, "x": 740, "rot": -4}, {"t": d, "x": 520, "rot": 4}] + late(0.2, 2, 0.06, 0.35)),
                   OB("bergantin", 880, 1020, 240, z=0.4, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 3}])],
             cam(1.0, 1.06, (540, 1200)), "corte", hud=[cap(0.15, d - 0.05, "LANGOSTA GIGANTE", "#ffffff", "#ff3d3de6", 92, y=560)], sfx=[(0.15, "golpe", -18)])


@v.plano(100, "unos avisaban de peligros: desde la cubierta, un calamar gigante sube por la borda")
def _(d):
    return P(MAR, [BG("bg_cubierta"), OB("calamar", 760, 1100, 520, z=0.45, keys=[{"t": 0, "y": 1700, "rot": 10}, {"t": d, "y": 1050, "rot": -5, "ease": "salida"}]),
                   brillo(760, 1100, 300, ROJO, 0.4, 0.4, pulso=[0.3, 0.8])],
             cam(1.0, 1.05, (600, 1150)), "corte", hud=[cap(0.15, d - 0.05, "¡PELIGRO!", "#ffffff", "#ff3d3de6", 130, y=560)], sfx=[(0.1, "rumor", -14)], energia=0.8)


@v.plano(104, "otros solo adornaban: el mapa con sus monstruos, dorado y tranquilo")
def _(d):
    return P(PERG, [BG("bg_mesa_mapas")] + mapa() + monstruos(d) + [brillo(540, 1000, 600, ORO, 0.4, 0.5, pulso=[0.4, 0.8]), polvo("#ffe8b0", 30, (0, 300, 1080, 1700), 7)],
             cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "ADORNO", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "brillo", -16)])


@v.plano(107, "y en las tierras desconocidas: la costa del mapa se oscurece y se marca")
def _(d):
    x, y = mp(140, 420)
    return P(PERG, mapa() + monstruos(d) + [senala(x + 40, y, 0.2, d - 0.05, 170, ORO), brillo(x + 40, y, 200, "#000000", 0.5, 0.5)],
             cam(1.15, 1.3, (360, 760)), "corte", hud=[cap(0.2, d - 0.05, "TIERRAS DESCONOCIDAS", "#141414", "#ffd23fe6", 84, y=560)], sfx=[(0.2, "pop", -18)])


@v.plano(117, "«aquí hay leones»: un león aparece dibujado en la tierra")
def _(d):
    x, y = mp(150, 360)
    return P(PERG, mapa() + monstruos(d) + [OB("leon_mapa", x + 70, y + 40, 360, z=0.6, keys=aparece(0.05, 0.35))],
             cam(1.2, 1.3, (x + 120, y)), "corte", hud=[cap(0.03, d - 0.03, "AQUÍ HAY LEONES", "#141414", "#ffb02fe6", 92, y=560)], sfx=[(0.05, "pop", -14)])


@v.plano(120, "hoy la frase de los dragones significa otra cosa: el globo gira despacio en la biblioteca")
def _(d):
    return P(VELA, [BG("bg_biblioteca")] + globo(d, 540, 1100, 800, 4.0) + [polvo("#fff1c8", 24, (0, 600, 1080, 1500), 11)],
             cam(1.05, 1.0, (540, 1100)), "corte", hud=[contexto(0.1, d - 0.05, "HOY")], sfx=[(0.1, "whoosh", -18)], energia=0.4)


@v.plano(129, "territorio sin explorar: el borde del mapa se hunde en la niebla")
def _(d):
    niebla = {"tipo": "forma", "forma": "rect", "ancho": 700, "alto": 2200, "relleno": "#0a0806", "x": 1060, "y": 960, "z": 0.6,
              "keys": [{"t": 0, "x": 1400, "op": 0.0}, {"t": 0.5, "x": 1060, "op": 0.75, "ease": "salida"}]}
    return P(PERG, mapa() + monstruos(d) + [niebla, polvo("#ffffff", 30, (700, 300, 1080, 1700), 12)],
             cam(1.0, 1.06, (600, 1000)), "corte", hud=[cap(0.15, d - 0.05, "SIN EXPLORAR", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(0.1, "rumor", -18)])


@v.plano(132, "¿qué monstruo pondrías tú en tu mapa? (bucle): la lupa vuelve a recorrer el mapa")
def _(d):
    return P(PERG, mapa(keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.06}]) + monstruos(d) +
             [lupa(d, [(420, 1500), (660, 1180), (380, 760)], ancho=520)],
             cam(1.08, 1.0, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "¿Y TÚ?", "#141414", "#ff3df2e6", 130, y=560)], sfx=[(0.1, "roce", -18)], energia=0.6)


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000), y=560):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(85, "micro: la cabeza de la serpiente, la boca abierta")(micro(MAR, lambda d: [BG("bg_mar_abierto"), OB("serpiente_barco", 300, 1500, 2200, z=0.5, keys=late(0.0, 2, 0.04, 0.25)),
                                                                                    polvo("#dff4ff", 20, (0, 800, 1080, 1700), 13)],
                                                                      None, sfx="mordisco", foco=(540, 1000)))
v.plano(93, "micro: los colmillos de la ballena")(micro(MAR, lambda d: [BG("bg_mar_abierto"), OB("ballena_monstruo", 1000, 1050, 2000, z=0.5, keys=[{"t": 0, "x": 1040}, {"t": d, "x": 980}])],
                                                         None, sfx="golpe", foco=(540, 1000)))

golpes(v, n=6, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-n-03-aqui-hay-dragones", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1403, "db": -13},
            claves=["dragones", "mapa", "monstruos", "frase", "antiguos", "solo", "globo", "cobre", "diez", "latín", "dracones", "Asia",
                    "idea", "dibujos", "mar", "Carta", "Marina", "Europa", "serpiente", "barco", "ballenas", "langosta", "peligros",
                    "adornaban", "desconocidas", "leones", "explorar", "monstruo"],
            ep_extra={"sfx_bajo_voz": True})
