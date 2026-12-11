"""02 · Desde el Mulhacén se ve África — VERSIÓN 2 con el ESTILO DEL VÍDEO LARGO, para resubirlo (2026-12-11).
Misma voz, mismos planos atados a las mismas palabras, mismo texto y música que `gen_02.py` (lote 2026-11-20-tarde).
Cambios: arranque más fuerte (el montañero ya grande en el fotograma 0, levanta el brazo y señala; las montañas del Rif
se encienden al otro lado del mar con la flecha que sale de su dedo), escenario donde antes había paneles oscuros
(el espacio sobre la Tierra en los diagramas de la curva, un salón nazarí para el rey, la cara del montañero para
«¿cómo?») y todas las piezas redibujadas (`ilus_1120t_v02.py`), con personas genéricas de `ilus_personajes`.
Piezas: biblioteca reciente (`ilus_1203t`) → piezas antiguas del lote (`ilus_1120t`) → piezas redibujadas
(`ilus_1120t_v02`, mismo nombre y lienzo), cargadas por ruta aquí mismo (sin módulo combinado compartido).
Uso: python3 -B gen_02_v2.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import importlib.util, os, sys

sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
sys.path.insert(0, AQUI)
sys.path.insert(0, RAIZ)
from motor.denso import *  # noqa: E402,F401,F403


def _mod(ruta, nombre):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def piezas(dirsvg):
    os.makedirs(dirsvg, exist_ok=True)
    _mod(os.path.join(RAIZ, "lotes", "2026-12-03-tarde", "generadores", "ilus_1203t.py"), "ilus_1203t").generar(dirsvg)
    _mod(os.path.join(AQUI, "ilus_1120t.py"), "ilus_1120t").generar(dirsvg)
    v02 = _mod(os.path.join(AQUI, "ilus_1120t_v02.py"), "ilus_1120t_v02")
    v02.generar(dirsvg)
    return dirsvg, v02


SVG, V02 = piezas(os.path.join(sys.argv[1], "_svg_lote"))
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)

CIELO = ["#1a4a9a", "#a8d4f8"]
ESP = ["#02030a", "#0c2450"]
PIEL = ["#e0aa82", "#b07a56"]
ORO = ["#7a5030", "#a8784a"]
ARCO_Y = 1450          # cima del arco de la Tierra (lienzo 1080×900 con la cima en y=450)
EXC_W, SEN_W = 420, 620                    # lienzos del montañero (los dos con la cadera en x=196 y los pies en y=738)
DEDO = V02.DEDO["xy"]                      # punta del dedo en el lienzo de `montanero_senala`


def arco(keys=None): return IMG("tierra_arco", ancho=1080, x=540, y=ARCO_Y, z=0.3, keys=keys or [])


def espacio(): return BG("bg_espacio_arco")


def vista(rif=True, z=0.05): return BG("bg_vista_africa" if rif else "bg_vista_africa_sin", z=z)


def nieve(n=30, sem=1): return polvo("#ffffff", n, (0, 500, 1080, 1700), sem)


def BANDA():
    """Franja oscura bajo el subtítulo en fondos claros (fija, sin sonido)."""
    return {**IMG("banda_sub", ancho=1080, x=540, y=330), "hud": True, "z": 0.5, "sin_pop": True,
            "keys": [{"t": 0, "op": 1}, {"t": 98, "op": 1}, {"t": 99, "op": 1}]}


def amarillo(t0, t1, texto, y=1360, tam=96, color="#ffd23f", x=540):
    """Palabra clave con cápsula oscura (sobre la nieve y el cielo claro el texto suelto no llega a 3:1 de contraste)."""
    return {**rotulo(t0, t1, texto, tam=tam, color=color, capsula="#0a0a14c8", rot=-4, x=x, y=y), "_clave": True}


def montanero(x, y, ancho, d, t_sw=None, keys=None, z=0.6):
    """El montañero de espaldas (excursionista) y, desde t_sw, señalando (montanero_senala), en el mismo sitio.
    x, y: centro del lienzo de `excursionista`; el de `montanero_senala` se desplaza para que el cuerpo no salte."""
    k = ancho / EXC_W
    ks = keys or []
    dx = (SEN_W / 2 - EXC_W / 2) * k

    def mover(ks_, off):
        return [{**kk, **({"x": kk["x"] + off} if "x" in kk else {})} for kk in ks_]
    if t_sw is None:
        return [IMG("excursionista", ancho=ancho, x=x, y=y, z=z, keys=ks)]
    a = IMG("excursionista", ancho=ancho, x=x, y=y, z=z, keys=ks + [{"t": 0, "op": 1}, {"t": t_sw, "op": 1, "ease": "lineal"}, {"t": t_sw + 0.001, "op": 0}])
    b = IMG("montanero_senala", ancho=SEN_W * k, x=x + dx, y=y, z=z + 0.001,
            keys=mover(ks, dx) + [{"t": 0, "op": 0}, {"t": t_sw, "op": 0, "ease": "lineal"}, {"t": t_sw + 0.001, "op": 1}])
    return [a, b]


def dedo(x, y, ancho):
    """Punta del dedo en pantalla del montañero colocado con montanero(x, y, ancho)."""
    k = ancho / EXC_W
    xs = x + (SEN_W / 2 - EXC_W / 2) * k
    return xs + (DEDO[0] - SEN_W / 2) * k, y + (DEDO[1] - 380) * k


# ================================================================== PLANOS
@v.plano(0, "gancho: el montañero ya grande en la cima levanta el brazo y señala; al otro lado del mar se encienden las montañas de África")
def _(d):
    t_sw = max(0.45, v.w(2) - v.w(0))          # «se»: levanta el brazo
    t_af = max(t_sw + 0.25, v.w(4) - v.w(0))   # «África»: el Rif brilla y se rodea
    x, y, an = 330, 1520, 540
    ks = [{"t": 0, "x": x - 150, "y": y + 90, "rot": -4, "escala": 0.95}, {"t": 0.4, "x": x, "y": y, "rot": 0, "escala": 1.0, "ease": "elastico"},
          {"t": d, "x": x + 24, "y": y - 16, "escala": 1.03, "ease": "suave"}]
    fx_, fy_ = dedo(x, y, an)
    return P(CIELO, [vista(False), {**vista(True, 0.06), "keys": [{"t": 0, "op": 0.15}, {"t": t_af, "op": 1, "ease": "suave"}]},
                     brillo(560, 950, 360, "#ff9adf", 0.55, 0.07, keys=[{"t": 0, "op": 0}, {"t": t_af, "op": 1, "ease": "salida"}, {"t": d, "op": 0.75}]),
                     *montanero(x, y, an, d, t_sw, ks),
                     flecha([[fx_ + 30, fy_ - 10], [690, 1000]], t_sw + 0.08, t_af, CIAN, 9, disc=[22, 14], z=0.62),
                     senala(600, 945, t_af, d - 0.05, 150, MAGENTA), nieve(26, 1)],
             cam(1.3, 1.0, (430, 1250), (540, 1100)), vineta=0.4,
             sfx=[(0.0, "whoosh", -16), (0.02, "rumor", -18, {"dur": 1.4}), (t_sw, "roce", -16), (t_af - 0.05, "impacto", -14), (t_af + 0.1, "brillo", -18)])


@v.plano(5, "esto es el Mulhacén: la cima nevada con el vértice de piedra; un ave cruza el cielo")
def _(d):
    return P(CIELO, [BG("bg_cumbre"), IMG("vencejo_a", ancho=150, z=0.2, keys=recorrido(v.w(5), v.w(11), (1150, 520), (-120, 640), d)), nieve(30, 2)],
             cam(1.0, 1.25, (540, 1200), (560, 900)), "desenfoque", sfx=[(0.05, "rumor", -20, {"dur": d})])


@v.plano(9, "en Granada: mapa del sur de la península, la sierra señalada")
def _(d):
    return P(["#0a2a5a", "#0a2a5a"], [BG("mapa_estrecho"), senala(560, 470, 0.05, d - 0.1, 130, AMBAR), brillo(560, 470, 200, "#fff4c0", 0.4, 0.07, pulso=[0.2, 1.2])],
             cam(1.3, 1.4, (540, 700)), "corte", hud=[BANDA(), rotulo(0.1, d - 0.05, "GRANADA", tam=96, color="#141414", capsula="#ffd23fe6", y=900)], sfx=[(0.05, "pop", -20)])


@v.plano(11, "tres mil cuatrocientos setenta y nueve metros: la montaña sube y la cifra corre")
def _(d):
    return P(CIELO, [BG("bg_montanas_dia"), IMG("montana", ancho=1000, x=540, y=1300, z=0.4, keys=arranque(540, 1300, d, "abajo", 120, 10)),
                     flecha([[960, 1700], [960, 900]], 0.1, d * 0.75, LIMA, 10, z=0.6), nieve(14, 21)],
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[contador(0.05, d - 0.03, 0, 3479, d * 0.75, " M", y=560, tam=130, color=LIMA, capsula="#000000a0")],
             sfx=[(0.05, "subida", -18, {"dur": d * 0.75})])


@v.plano(18, "el pico más alto de la península: la cima destaca sobre las demás")
def _(d):
    return P(CIELO, [BG("bg_montanas_dia"), IMG("montana", ancho=820, x=540, y=1250, z=0.4, keys=late(0.2, 1)), senala(540, 960, 0.2, d - 0.1, 90, AMBAR),
                     brillo(540, 960, 160, "#ffffff", 0.45, 0.45, pulso=[0.3, 1.0]), nieve(14, 18)],
             cam(1.7, 1.55, (540, 1000), (540, 1060)), "corte", hud=[rotulo(0.1, d - 0.03, "EL MÁS ALTO", tam=100, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.2, "ding", -20)])


@v.plano(25, "en un día muy claro: la cumbre bajo el sol, brillo que late")
def _(d):
    return P(CIELO, [BG("bg_cumbre"), brillo(860, 330, 300, "#fff4c0", 0.6, 0.07, pulso=[0.12, 1.5]), nieve(20, 3)],
             cam(1.05, 1.12, (700, 700)), "corte", sfx=[(0.1, "brillo", -20)])


@v.plano(30, "al sur: en el mapa, flecha de la sierra hacia abajo")
def _(d):
    return P(["#0a2a5a", "#0a2a5a"], [BG("mapa_estrecho"), flecha([[560, 540], [560, 1000]], 0.05, d * 0.8, CIAN, 12, z=0.6)],
             cam(1.0, 1.04, (540, 900)), "corte", hud=[BANDA(), amarillo(0.1, d - 0.05, "SUR", y=620, tam=140, color=CIAN)], sfx=[(0.05, "whoosh", -20)])


@v.plano(32, "al otro lado del Mediterráneo: la flecha cruza el mar hasta la otra orilla")
def _(d):
    return P(["#0a2a5a", "#0a2a5a"], [BG("mapa_estrecho"), flecha([[560, 540], [560, 1000], [400, 1330]], 0.0, d * 0.8, CIAN, 12, z=0.6), polvo("#ffffff", 20, (0, 900, 1080, 1250), 4)],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[BANDA(), rotulo(0.2, d - 0.05, "MEDITERRÁNEO", tam=84, color="#ffffff", capsula="#1a5a9ae6", y=1120)], sfx=[(0.1, "ola", -20)])


@v.plano(37, "aparecen las montañas del Rif: desde la cima, las sierras de África se encienden en el horizonte")
def _(d):
    return P(CIELO, [vista(False), {**vista(True, 0.06), "keys": [{"t": 0, "op": 0}, {"t": d * 0.6, "op": 1, "ease": "suave"}]}, senala(540, 940, d * 0.5, d - 0.1, 130, MAGENTA),
                     brillo(540, 950, 300, "#ff9adf", 0.45, 0.07, keys=[{"t": 0, "op": 0}, {"t": d * 0.6, "op": 1}])],
             cam(1.3, 1.45, (540, 1000)), "corte", sfx=[(0.1, "subida", -18, {"dur": d * 0.6}), (d * 0.6, "impacto", -16)])


@v.plano(42, "en Marruecos: en el mapa, la otra orilla señalada")
def _(d):
    return P(["#0a2a5a", "#0a2a5a"], [BG("mapa_estrecho"), senala(320, 1420, 0.05, d - 0.1, 140, MAGENTA), brillo(320, 1420, 200, "#ff9adf", 0.35, 0.07, pulso=[0.2, 1.2])],
             cam(1.2, 1.3, (420, 1300)), "corte", hud=[BANDA(), rotulo(0.1, d - 0.05, "MARRUECOS", tam=96, color="#ffffff", capsula="#c0397ae6", y=1080)], sfx=[(0.05, "pop", -20)])


@v.plano(44, "¿cómo puedes ver otro continente?: la cara del montañero, asombrado, y los prismáticos que suben")
def _(d):
    return P(CIELO, [vista(True), IMG("montanero_cara", ancho=900, x=400, y=1420, z=0.5, keys=arranque(400, 1420, d, "izquierda", 140, 20)),
                     IMG("prismaticos", ancho=420, x=820, y=1500, z=0.6, keys=[{"t": 0, "y": 1800, "rot": 18}, {"t": d * 0.6, "y": 1460, "rot": 4, "ease": "salida"}, {"t": d, "y": 1450, "rot": 2}]),
                     senala(540, 940, 0.3, d - 0.05, 110, MAGENTA), nieve(20, 44)],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[amarillo(0.2, d - 0.05, "¿CÓMO?", y=560, tam=140, color=CIAN)], sfx=[(0.1, "roce", -20), (d * 0.55, "pop", -20)])


@v.plano(49, "por la curva de la Tierra: el casquete azul sube desde abajo en el espacio")
def _(d):
    return P(ESP, [espacio(), arco([{"t": 0, "y": ARCO_Y + 300}, {"t": 0.5, "y": ARCO_Y, "ease": "salida"}]),
                   flecha([[200, ARCO_Y + 230], [540, ARCO_Y - 40], [880, ARCO_Y + 230]], 0.5, d * 0.9, AMBAR, 8, disc=[20, 14], punta=False, z=0.6),
                   senala(540, ARCO_Y + 40, 0.5, d - 0.1, 120, AMBAR)],
             cam(1.0, 1.05, (540, 1400)), "corte", hud=[amarillo(0.2, d - 0.05, "CURVA", y=560, tam=140, color=AMBAR)], sfx=[(0.3, "trazo", -20)])


@v.plano(55, "en la playa: una persona mira el mar")
def _(d):
    return P(CIELO, [BG("bg_playa"), IMG("persona_pie", ancho=180, x=300, y=1500, z=0.5, keys=[{"t": 0, "x": 260}, {"t": d, "x": 320, "ease": "suave"}]),
                     IMG("vencejo_b", ancho=90, z=0.2, keys=recorrido(v.w(55), v.w(74), (-80, 620), (1160, 760), d))],
             cam(1.0, 1.06, (540, 1200)), "desenfoque", sfx=[(0.05, "ola", -18)])


@v.plano(58, "con los ojos a un metro setenta del suelo: la altura de sus ojos")
def _(d):
    return P(CIELO, [BG("bg_playa"), IMG("persona_pie", ancho=260, x=420, y=1400, z=0.5), flecha([[260, 1720], [260, 1110]], 0.1, d * 0.6, LIMA, 10, z=0.6),
                     flecha([[230, 1100], [470, 1100]], d * 0.6, d * 0.7, LIMA, 6, punta=False, z=0.6),
                     IMG("vencejo_b", ancho=90, z=0.2, keys=recorrido(v.w(55), v.w(74), (-80, 620), (1160, 760), d))],
             cam(1.3, 1.35, (420, 1400)), "corte", hud=[rotulo(0.2, d - 0.05, "1,70 M", tam=110, color="#141414", capsula="#b8ff3ae6", y=880)], sfx=[(0.1, "subida", -20, {"dur": d * 0.6})])


@v.plano(67, "el horizonte está a unos cinco kilómetros: la mirada llega hasta la línea del mar")
def _(d):
    return P(CIELO, [BG("bg_playa"), IMG("persona_pie", ancho=180, x=200, y=1480, z=0.5), flecha([[240, 1290], [1000, 1000]], 0.05, d * 0.6, CIAN, 8, disc=[26, 18], z=0.6),
                     senala(1000, 1000, d * 0.6, d - 0.1, 60, CIAN), IMG("vencejo_b", ancho=90, z=0.2, keys=recorrido(v.w(55), v.w(74), (-80, 620), (1160, 760), d))],
             cam(1.0, 1.04, (540, 1200)), "corte", hud=[contador(0.1, d - 0.03, 0, 5, d * 0.6, " KM", y=560, tam=130, color=CIAN, capsula="#000000a0")],
             sfx=[(0.05, "whoosh", -22)])


@v.plano(74, "más allá, el planeta se esconde: en el arco, la línea de la mirada pasa por encima del mar")
def _(d):
    return P(ESP, [espacio(), arco(), IMG("persona_pie_clara", ancho=60, x=540, y=ARCO_Y - 40, z=0.55),
                   flecha([[555, ARCO_Y - 65], [1060, ARCO_Y - 65]], 0.05, d * 0.6, CIAN, 6, disc=[22, 14], z=0.6),
                   senala(820, ARCO_Y + 80, d * 0.6, d - 0.1, 90, MAGENTA)],
             cam(1.0, 1.05, (540, 1400)), "corte", hud=[amarillo(0.3, d - 0.05, "SE ESCONDE", y=560, tam=120, color=MAGENTA)], sfx=[(0.1, "roce", -20)])


@v.plano(80, "pero cuanto más alto subes: el montañero sube por la montaña")
def _(d):
    sube = [{"t": 0, "x": 260, "y": 1600}, {"t": d, "x": 520, "y": 1050, "ease": "suave"}]
    paso = [{"t": round(k * 0.3, 2), "rot": (-4 if k % 2 else 4), "ease": "suave"} for k in range(int(d / 0.3) + 2)]
    return P(CIELO, [BG("bg_montanas_dia"), IMG("montana", ancho=1100, x=540, y=1350, z=0.4),
                     IMG("excursionista", ancho=170, z=0.6, keys=sube + paso),
                     flecha([[860, 1700], [860, 1000]], 0.1, d * 0.8, LIMA, 10, z=0.6), nieve(14, 80)],
             cam(1.0, 1.05, (540, 1300)), "corte", sfx=[(0.1, "subida", -20, {"dur": d})])


@v.plano(85, "más lejos se va el horizonte: desde lo alto, la línea de la mirada llega mucho más lejos")
def _(d):
    return P(ESP, [espacio(), arco(), IMG("montana", ancho=260, x=540, y=ARCO_Y - 80, z=0.5),
                   flecha([[560, ARCO_Y - 175], [1060, ARCO_Y - 60]], 0.05, d * 0.7, LIMA, 7, disc=[22, 14], z=0.6)],
             cam(1.0, 1.05, (600, 1400)), "corte", hud=[amarillo(0.3, d - 0.05, "MÁS LEJOS", y=560, tam=120, color=LIMA)], sfx=[(0.1, "whoosh", -20)])


@v.plano(91, "desde la cima del Mulhacén: el vértice de la cumbre")
def _(d):
    return P(CIELO, [BG("bg_cumbre"), IMG("montanero_senala", ancho=112, x=640, y=826, z=0.3), brillo(860, 330, 260, "#fff4c0", 0.5, 0.07, pulso=[0.1, 1.2]), nieve(30, 8)],
             cam(1.6, 1.8, (560, 870)), "corte", sfx=[(0.05, "rumor", -20, {"dur": d})])


@v.plano(96, "a más de doscientos kilómetros: la vista al sur y la mirada que vuela hasta el Rif")
def _(d):
    return P(CIELO, [vista(True), flecha([[540, 1700], [540, 1060]], 0.05, d * 0.6, CIAN, 8, disc=[26, 18], z=0.6), nieve(20, 96)],
             cam(1.0, 1.05, (540, 1100)), "corte", sfx=[(0.05, "subida", -20, {"dur": d * 0.6})])


@v.plano(101, "y el Rif también es alto: en el arco, una montaña al otro lado")
def _(d):
    return P(ESP, [espacio(), arco(), IMG("montana", ancho=240, x=330, y=ARCO_Y - 20, z=0.5), IMG("montana", ancho=220, x=760, y=ARCO_Y - 10, z=0.5, keys=aparece(0.1) + late(0.6, 1))],
             cam(1.0, 1.05, (540, 1400)), "corte", hud=[rotulo(0.3, d - 0.05, "RIF", tam=120, color="#ffffff", capsula="#c0397ae6", y=1000, x=760)], sfx=[(0.1, "pop", -20)])


@v.plano(107, "sus cumbres asoman por encima de la curva: el Rif sube sobre el mar")
def _(d):
    return P(CIELO, [vista(False), {**vista(True, 0.06), "keys": [{"t": 0, "op": 0}, {"t": d * 0.7, "op": 1, "ease": "suave"}]},
                     brillo(540, 950, 260, "#ff9adf", 0.4, 0.07, keys=[{"t": 0, "op": 0}, {"t": d * 0.7, "op": 1}])],
             cam(1.8, 1.9, (540, 960)), "corte", hud=[amarillo(0.3, d - 0.05, "ASOMAN", y=560, tam=120, color=MAGENTA)], sfx=[(0.1, "subida", -20, {"dur": d * 0.7})])


@v.plano(115, "se suman los dos horizontes: dos líneas de mirada que se tocan sobre el mar")
def _(d):
    return P(ESP, [espacio(), arco(), IMG("montana", ancho=240, x=330, y=ARCO_Y - 20, z=0.5), IMG("montana", ancho=220, x=760, y=ARCO_Y - 10, z=0.5),
                   flecha([[330, ARCO_Y - 110], [545, ARCO_Y - 4]], 0.05, d * 0.45, LIMA, 7, z=0.6), flecha([[760, ARCO_Y - 100], [555, ARCO_Y - 4]], d * 0.35, d * 0.8, MAGENTA, 7, z=0.6),
                   senala(550, ARCO_Y, d * 0.8, d - 0.05, 50, AMBAR)],
             cam(1.0, 1.06, (540, 1400)), "corte", hud=[rotulo(0.2, d - 0.05, "+", tam=200, color="#ffffff", capsula=None, y=1000)], sfx=[(d * 0.8, "ding", -18)])


@v.plano(120, "y aunque haya un mar en medio: olas del Mediterráneo")
def _(d):
    return P(CIELO, [BG("bg_playa"), polvo("#ffffff", 30, (0, 1000, 1080, 1540), 11), brillo(300, 1150, 260, "#fff6dc", 0.5, 0.07, pulso=[0.15, 0.8]),
                     IMG("vencejo_b", ancho=80, z=0.2, keys=[{"t": 0, "x": 1100, "y": 860}, {"t": d, "x": 200, "y": 800, "ease": "lineal"}])],
             cam(1.4, 1.5, (540, 1150), (600, 1150)), "corte", sfx=[(0.05, "ola", -18)])


@v.plano(127, "África se ve: el montañero señala el horizonte con el Rif")
def _(d):
    x, y, an = 330, 1560, 500
    fx_, fy_ = dedo(x, y, an)
    return P(CIELO, [vista(True), *montanero(x, y, an, d, 0.0, [{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}]),
                     flecha([[fx_ + 30, fy_ - 10], [690, 1000]], 0.05, 0.45, CIAN, 8, disc=[22, 14], z=0.62), senala(600, 945, 0.1, d - 0.1, 140, MAGENTA)],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[rotulo(0.15, d - 0.05, "ÁFRICA", tam=130, color="#ffffff", capsula="#c0397ae6", y=560)], sfx=[(0.05, "impacto", -16)])


@v.plano(130, "¿y el nombre?: la cumbre")
def _(d):
    return P(CIELO, [BG("bg_cumbre"), nieve(25, 12)], cam(1.2, 1.3, (560, 950)), "corte",
             hud=[amarillo(0.1, d - 0.05, "¿EL NOMBRE?", y=560, tam=120, color="#ffd23f")], sfx=[(0.05, "roce", -20)])


@v.plano(133, "viene de Muley Hacén, un rey de Granada: aparece la corona en un salón nazarí")
def _(d):
    return P(ORO, [BG("bg_palacio"), brillo(540, 1100, 600, "#ffd23f", 0.4, 0.06), IMG("corona", ancho=620, x=540, y=1100, z=0.5, keys=aparece(0.05) + [{"t": d, "rot": 3}]),
                   polvo("#fff1c8", 30, (100, 700, 980, 1500), 133)],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[BANDA(), rotulo(0.08, d - 0.03, "MULEY HACÉN", tam=96, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.05, "brillo", -18)])


@v.plano(141, "cuenta la leyenda: la corona flota sobre la cumbre con niebla")
def _(d):
    return P(CIELO, [BG("bg_cumbre"), IMG("corona", ancho=360, x=560, y=620, z=0.5, op=0.85, keys=[{"t": 0, "y": 660}, {"t": d, "y": 600, "ease": "suave"}]),
                     brillo(560, 620, 260, "#ffd23f", 0.35, 0.45), nieve(40, 13)],
             cam(1.0, 1.05, (540, 900)), "desenfoque", hud=[amarillo(0.2, d - 0.05, "LEYENDA", y=1120, tam=110, color=AMBAR)], sfx=[(0.05, "rumor", -20, {"dur": d})])


@v.plano(146, "que lo enterraron ahí arriba, bajo la nieve: el montón de piedras nevado en la cima")
def _(d):
    return P(CIELO, [BG("bg_cumbre"), IMG("lapida_nieve", ancho=700, x=540, y=1250, z=0.5, keys=aparece(0.05)), nieve(60, 14)],
             cam(1.0, 1.08, (540, 1150)), "corte", sfx=[(0.1, "rumor", -18, {"dur": d})])


@v.plano(152, "desde su tumba, se ve otro continente: vista al sur con el Rif (bucle con el principio)")
def _(d):
    return P(CIELO, [vista(True), IMG("lapida_nieve", ancho=520, x=300, y=1700, z=0.6), senala(560, 945, 0.3, d - 0.3, 140, MAGENTA), nieve(30, 15),
                     brillo(560, 950, 300, "#ff9adf", 0.35, 0.07, pulso=[0.2, 1.4])],
             cam(1.0, 1.06, (540, 1100)), "corte", sfx=[(0.1, "brillo", -20), (d * 0.6, "ding", -22)])


# ------------------------------------------------------------------ micro planos (ritmo)
@v.plano(8, "micro: «Mulhacén», el vértice de piedra de cerca")
def _(d):
    return P(CIELO, [BG("bg_cumbre"), IMG("vencejo_a", ancho=150, z=0.2, keys=recorrido(v.w(5), v.w(11), (1150, 520), (-120, 640), d)),
                     IMG("montanero_senala", ancho=112, x=640, y=826, z=0.3), senala(560, 820, 0.05, d - 0.05, 70, AMBAR), nieve(20, 88)],
             cam(2.4, 2.6, (560, 830)), "corte", sfx=[(0.02, "pop", -20)])


@v.plano(39, "micro: «montañas», las sierras lejanas de cerca")
def _(d):
    return P(CIELO, [vista(True), brillo(540, 950, 300, "#ff9adf", 0.45, 0.07, pulso=[0.15, 0.6]), nieve(24, 39)],
             cam(2.2, 2.4, (400, 960), (600, 960)), "corte", sfx=[(0.02, "roce", -22)])


@v.plano(64, "micro: «setenta», el ojo de la persona de la playa con el horizonte reflejado")
def _(d):
    return P(PIEL, [IMG("ojo_simple", ancho=1060, x=540, y=1050, z=0.5, keys=late(0.05, 1)), brillo(470, 1010, 120, "#ffffff", 0.5, 0.55, pulso=[0.2, 0.5]),
                    flecha([[540, 1500], [540, 1180]], 0.05, 0.5, LIMA, 9, z=0.6)], cam(1.0, 1.06, (540, 1050)), "corte", sfx=[(0.02, "pop", -20)])


@v.plano(79, "micro: «esconde», de cerca en el arco: la mirada pasa por encima y el mar se curva hacia abajo")
def _(d):
    return P(ESP, [espacio(), arco(), flecha([[555, ARCO_Y - 65], [1060, ARCO_Y - 65]], 0.0, 0.01, CIAN, 6, disc=[22, 14], z=0.6),
                   senala(820, ARCO_Y + 70, 0.02, d - 0.05, 80, MAGENTA), brillo(820, ARCO_Y + 70, 160, "#ff3df2", 0.35, 0.55, pulso=[0.2, 0.5])],
             cam(2.0, 2.2, (760, ARCO_Y), (800, ARCO_Y + 20)), "corte", sfx=[(0.02, "zap", -20)])


@v.plano(99, "micro: «doscientos», cifra enorme sobre la vista al sur")
def _(d):
    return P(CIELO, [vista(True), brillo(540, 1000, 500, "#2ff3ff", 0.4, 0.06)], cam(1.15, 1.25, (540, 1000)), "corte",
             hud=[rotulo(0.0, d - 0.02, "200 KM", tam=220, color="#141414", capsula="#7df9ffe6", y=1000)], sfx=[(0.0, "golpe", -16)])


@v.plano(138, "micro: «rey», la corona late en el salón")
def _(d):
    return P(ORO, [BG("bg_palacio"), brillo(540, 1100, 600, "#ffd23f", 0.5, 0.06), IMG("corona", ancho=700, x=540, y=1100, z=0.5, keys=late(0.0, 1))],
             cam(1.1, 1.15, (540, 1100)), "corte", hud=[BANDA()], sfx=[(0.02, "ding", -20)])


v.construir("2026-11-20-tarde-02-mulhacen-africa", version=2, bucle=0.35, musica={"generar": "curiosidad", "semilla": 72, "db": -13},
            claves=["África", "Mulhacén", "Granada", "metros", "alto", "península", "claro", "sur", "Mediterráneo", "Rif", "Marruecos", "continente", "curva",
                    "playa", "setenta", "horizonte", "cinco", "esconde", "subes", "doscientos", "asoman", "suman", "mar", "nombre", "rey", "leyenda", "nieve", "tumba"])
