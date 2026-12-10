"""03 · Machu Picchu se construyó sin mortero (piedras encajadas que «bailan» con los terremotos) — método denso, estilo del vídeo largo.
Lote 2026-12-10-banco-a. EXPERIMENTO del lote: gancho de pregunta («¿Qué sujeta estas piedras?»).
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, random, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210a as C  # noqa: E402
from comun_1210a import *  # noqa: E402,F401,F403
import ilus_1210a  # noqa: E402

SVG = ilus_1210a.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
CIELO = ["#5aa0d8", "#e8f4fa"]
TARDE = ["#3a2a5a", "#ffc890"]
PIEDRA = ["#2a2620", "#141210"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
N_PI = len(ilus_1210a.PIEDRAS)
SM = C.SUELO["bg_machu"]


def muro(x, y, ancho, d, baila=None, amp=14, z=0.45, llega=None):
    """El muro de piedras sueltas (todas con el mismo lienzo). `baila`=(t0, t1): cada piedra tiembla por su cuenta y vuelve a su sitio.
    `llega`=(t0, paso): las piedras llegan volando una a una y encajan."""
    alto = ancho * 720 / 1000
    els = [{"tipo": "forma", "forma": "rect", "ancho": ancho * 0.98, "alto": alto * 0.98, "relleno": "#1e1a16", "x": x, "y": y, "z": z - 0.01,
            "keys": ([{"t": 0, "op": 0}, {"t": llega[0] + llega[1] * N_PI * 0.5, "op": 1}] if llega else [])}]
    for k in range(N_PI):
        r = random.Random(30 + k)
        ks = [{"t": 0, "x": x, "y": y, "rot": 0}]
        if baila:
            t0, t1 = baila
            t = t0 + r.uniform(0, 0.06)
            while t < t1:
                ks.append({"t": round(t, 3), "x": x + r.uniform(-amp, amp), "y": y + r.uniform(-amp * 1.2, amp * 0.4), "rot": r.uniform(-2.5, 2.5), "ease": "suave"})
                t += r.uniform(0.09, 0.14)
            ks.append({"t": round(t1 + 0.18, 3), "x": x, "y": y, "rot": 0, "ease": "rebote"})
        if llega:
            t0, paso = llega
            ti = t0 + k * paso
            ox, oy = r.choice((-1, 1)) * r.uniform(500, 900), r.uniform(-900, -400)
            ks = [{"t": 0, "x": x + ox, "y": y + oy, "rot": r.uniform(-40, 40), "op": 0}, {"t": ti, "x": x + ox, "y": y + oy, "op": 0},
                  {"t": ti + 0.02, "op": 1}, {"t": ti + 0.3, "x": x, "y": y, "rot": 0, "ease": "entrada"}]
        els.append(OB(f"pi_{k}", x, y, ancho, z=z + k * 0.001, keys=ks))
    return els


def cantero(x, d, fps=4.0, ancho=None, suelo=SM, z=0.5):
    alto = 640 if ancho is None else ancho * 980 / 560
    return flip(["cantero_a", "cantero_b"], d, fps, base=lambda n: PZ(n, x, suelo, alto, z=z))


@v.plano(0, "gancho (pregunta): el muro de piedras enorme tiembla, cada piedra baila por su cuenta y vuelve a encajar")
def _(d):
    return P(PIEDRA, [BG("bg_machu")] + muro(540, 1080, 1300, d, baila=(0.0, d - 0.25), amp=16),
             cam(1.1, 1.0, (540, 1080), temblor=3), vineta=0.4, sfx=[(0.0, "rumor", -12), (0.05, "golpe", -16), (0.3, "roce", -16), (d - 0.1, "golpe", -14)], energia=0.8)


@v.plano(4, "nada: el muro quieto, se ilumina una junta")
def _(d):
    return P(PIEDRA, [BG("bg_machu")] + muro(540, 1080, 1300, d) + [senala(540, 1060, 0.15, d - 0.05, 150, CIAN)],
             cam(1.0, 1.06, (540, 1080)), "corte", hud=[cap(0.05, d - 0.05, "NADA", "#141414", "#ffd23fe6", 150, y=560)], sfx=[(0.05, "impacto", -14)])


@v.plano(5, "ni cemento ni barro: de cerca, las juntas vacías y una cruz roja sobre el cemento")
def _(d):
    return P(PIEDRA, muro(560, 1100, 2000, d) + tacha(540, 1200, 0.3, 140),
             cam(1.0, 1.05, (560, 1150)), "corte", hud=[cap(0.15, d - 0.05, "SIN CEMENTO", "#ffffff", "#ff3d3de6", 110, y=600)], sfx=[(0.3, "zap", -16)])


@v.plano(9, "esto es Machu Picchu: la ciudad de piedra entre montañas, con una llama que cruza")
def _(d):
    return P(CIELO, [BG("bg_machu"), PZ("llama", 900, SM + 10, 380, z=0.5, keys=[{"t": 0, "x": 1000}, {"t": d, "x": 760}])],
             cam(1.08, 1.0, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "MACHU PICCHU", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.1, "whoosh", -16), (0.4, "ding", -18)])


@v.plano(13, "en los Andes de Perú: montañas y niebla, la cámara sube")
def _(d):
    return P(CIELO, [BG("bg_machu"), PZ("llama", 760, SM + 10, 380, z=0.5, keys=[{"t": 0, "x": 760}, {"t": d, "x": 640}])],
             cam(1.25, 1.35, (620, 800)), "corte", hud=[contexto(0.2, d - 0.05, "ANDES · PERÚ")], sfx=[(0.1, "rumor", -20)])


@v.plano(18, "a más de dos mil metros de altura: una flecha sube desde abajo hasta la ciudad")
def _(d):
    return P(CIELO, [BG("bg_machu"), flecha([[160, 1800], [160, 1180]], 0.1, max(0.5, d * 0.55), LIMA, 10, z=0.6)],
             cam(1.0, 1.05, (540, 1200)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 2000, max(0.6, d * 0.55), " M", contar_prefijo="+", tam=130, color="#141414", capsula="#5dff8ae6", y=600)],
             sfx=[(0.1, "subida", -18)])


@v.plano(26, "los incas la levantaron hacia 1450: un cantero golpea un bloque en la obra")
def _(d):
    return P(CIELO, [BG("bg_machu_tarde")] + cantero(400, d) + [PZ("bloque_arena", 700, SM, 300, z=0.55)],
             cam(1.0, 1.05, (540, 1200)), "corte",
             hud=[contador(0.1, d - 0.05, 1400, 1450, max(0.6, d * 0.5), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.2, "golpe", -18), (0.45, "golpe", -18)])


@v.plano(34, "seguramente para el emperador Pachacútec: el emperador con su tocado, de frente")
def _(d):
    return P(TARDE, [BG("bg_machu_tarde"), OB("pachacutec", 540, 1150, 820, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                     brillo(540, 1000, 420, ORO, 0.4, 0.4, pulso=[0.15, 1.0])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "PACHACÚTEC", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.2, "ding", -16)])


@v.plano(39, "sin hierro: un pico de hierro cae y se tacha")
def _(d):
    return P(PIEDRA, [BG("bg_machu"), OB("pico_hierro", 540, 1100, 620, z=0.5, keys=[{"t": 0, "rot": -30}, {"t": 0.3, "rot": 0, "ease": "rebote"}])] + tacha(540, 1100, 0.25, 220),
             cam(1.0, 1.05, (540, 1100)), "corte", sfx=[(0.25, "zap", -16)])


@v.plano(42, "y sin rueda: una rueda rueda por la terraza y se tacha")
def _(d):
    return P(CIELO, [BG("bg_machu"), PZ("rueda", 540, SM + 40, 460, z=0.5, keys=[{"t": 0, "x": 900, "rot": 0}, {"t": min(0.5, d * 0.5), "x": 540, "rot": -200, "ease": "salida"}])]
             + tacha(540, SM - 190, max(0.4, d * 0.45), 200),
             cam(1.0, 1.05, (540, 1300)), "corte", hud=[cap(0.05, d - 0.03, "SIN RUEDA", "#ffffff", "#ff3d3de6", 110, y=600)], sfx=[(0.1, "roce", -16), (0.5, "zap", -16)])


@v.plano(44, "golpeaban cada bloque con piedras más duras: el cantero golpea, saltan esquirlas")
def _(d):
    return P(CIELO, [BG("bg_machu")] + cantero(420, d, 5.0, 440) + [PZ("bloque_arena", 720, SM, 320, z=0.55),
                                                                     brillo(640, SM - 330, 90, "#fff4d8", 0.8, 0.6, pulso=[0.6, 0.2])],
             cam(1.05, 1.12, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "PIEDRAS DURAS", "#141414", "#ffd23fe6", 100, y=600)],
             sfx=[(0.1, "golpe", -16), (0.3, "golpe", -18), (0.5, "golpe", -16), (0.7, "golpe", -18)])


@v.plano(52, "y herramientas de bronce: el cincel de bronce gira y brilla")
def _(d):
    return P(PIEDRA, [BG("bg_machu_tarde"), OB("cincel_bronce", 540, 1100, 760, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": -20}, {"t": d, "rot": 10}]),
                      brillo(700, 1080, 200, ORO, 0.6, 0.55, pulso=[0.3, 0.6])],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "BRONCE", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "brillo", -16)])


@v.plano(55, "y lo iban ajustando hasta que encajaba como un rompecabezas: las piedras llegan volando y encajan")
def _(d):
    paso = min(0.14, max(0.05, (d - 0.8) / N_PI))
    return P(PIEDRA, [BG("bg_machu")] + muro(540, 1080, 1100, d, llega=(0.0, paso)),
             cam(1.0, 1.04, (540, 1080)), "corte", hud=[cap(0.05 + paso * N_PI + 0.2, d - 0.05, "ROMPECABEZAS", "#141414", "#5dff8ae6", 100, y=600)],
             sfx=[(0.3, "golpe", -20), (0.6, "golpe", -20), (0.9, "golpe", -18), (1.2, "golpe", -18)])


@v.plano(65, "tan justo, que entre dos piedras no cabe ni una hoja de papel: el papel choca contra la junta")
def _(d):
    t = max(0.6, d * 0.45)
    return P(PIEDRA, muro(540, 1000, 2600, d) + [flecha([[540, 662], [852, 792]], 0.1, 0.5, CIAN, 7, punta=False, z=0.58),
                                                 OB("hoja_papel", 748, 300, 260, z=0.6, keys=[{"t": 0, "y": 250, "rot": 22}, {"t": t, "y": 560, "rot": 22, "ease": "entrada"},
                                                                                             {"t": t + 0.15, "y": 520, "rot": 18, "ease": "salida"}, {"t": d, "y": 535, "rot": 24}])],
             cam(1.0, 1.06, (700, 800)), "corte", hud=[cap(t, d - 0.05, "NI UN PAPEL", "#141414", "#ffd23fe6", 120, y=1120)], sfx=[(t, "golpe", -16)])


@v.plano(78, "¿y por qué tanto trabajo?: la ciudad al atardecer, con una pregunta")
def _(d):
    return P(TARDE, [BG("bg_andes_noche"), PZ("llama", 300, C.SUELO["bg_andes_noche"], 380, z=0.5, keys=[{"t": 0, "x": 260}, {"t": d, "x": 340}]),
                     polvo("#ffffff", 30, (0, 0, 1080, 800), 6, "estrellas")],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "¿POR QUÉ?", "#141414", "#ff3df2e6", 130, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(83, "porque aquí la tierra tiembla: el paisaje se sacude y el sismograma se dispara")
def _(d):
    return P(CIELO, [BG("bg_machu"), OB("sismograma", 540, 900, 900, z=0.6, keys=aparece(0.1, 0.3) + tiembla(540, 900, 0.3, d, 8))],
             cam(1.0, 1.05, (540, 1100), temblor=8), "corte", hud=[cap(0.1, d - 0.05, "TIEMBLA", "#ffffff", "#ff3d3de6", 120, y=600)],
             sfx=[(0.05, "rumor", -10)], energia=0.8)


@v.plano(88, "debajo hay fallas: la montaña cortada y dos fallas rojas que se cruzan")
def _(d):
    return P(PIEDRA, [OB("falla_corte", 540, 1250, 1700, z=0.45, keys=[{"t": 0, "y": 1150}, {"t": 0.35, "y": 1250, "ease": "salida"}]),
                      polvo("#e8d8b8", 30, (0, 900, 1080, 1800), 4), brillo(540, 1165, 220, ROJO, 0.4, 0.5, pulso=[0.3, 0.6])],
             cam(1.0, 1.05, (540, 1250)), "corte", hud=[cap(0.15, d - 0.05, "FALLAS", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(0.1, "whoosh", -16), (0.3, "rumor", -16)])


@v.plano(91, "cuando llega un terremoto: ondas que salen del cruce de las fallas")
def _(d):
    return P(PIEDRA, [OB("falla_corte", 540, 1250, 1700, z=0.45, keys=tiembla(540, 1250, 0.0, d, 10))] + ondas(540, 1165, 0.05, d, 0.35, r1=500, color=ROJO),
             cam(1.0, 1.05, (540, 1200), temblor=6), "corte", hud=[cap(0.1, d - 0.05, "TERREMOTO", "#ffffff", "#ff3d3de6", 110, y=600)],
             sfx=[(0.05, "rumor", -9), (0.3, "impacto", -12)], energia=0.9)


@v.plano(95, "los bloques se mueven, como si bailaran: cada piedra salta por su cuenta")
def _(d):
    return P(PIEDRA, [BG("bg_machu")] + muro(540, 1080, 1150, d, baila=(0.05, d), amp=22),
             cam(1.0, 1.05, (540, 1080), temblor=4), "corte", hud=[cap(0.25, d - 0.05, "¡BAILAN!", "#141414", "#ff3df2e6", 130, y=600)],
             sfx=[(0.05, "rumor", -12), (0.2, "golpe", -20), (0.45, "golpe", -20), (0.7, "golpe", -20)], energia=0.9)


@v.plano(102, "y vuelven a su sitio: las piedras se asientan y el muro queda entero")
def _(d):
    return P(PIEDRA, [BG("bg_machu")] + muro(540, 1080, 1150, d, baila=(0.0, min(0.4, d * 0.3)), amp=18) + [senala(540, 1080, 0.6, d - 0.05, 300, LIMA)],
             cam(1.0, 1.04, (540, 1080)), "corte", hud=[cap(0.4, d - 0.05, "A SU SITIO", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.45, "golpe", -14), (0.6, "ding", -18)])


@v.plano(107, "¿y qué más?: la fachada con su puerta, de cerca")
def _(d):
    return P(PIEDRA, [BG("bg_machu_tarde"), OB("puerta_trapecio", 540, 1100, 1000, z=0.45, keys=aparece(0.0, 0.35))],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.05, d - 0.03, "¿QUÉ MÁS?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(110, "los muros se inclinan un poco hacia dentro: el muro en corte, con las líneas verticales de referencia")
def _(d):
    return P(CIELO, [BG("bg_machu"), PZ("muro_seccion", 540, SM + 60, 900, z=0.5, keys=aparece(0.0, 0.35)),
                     flecha([[260, 1520], [260, 720]], 0.3, 0.7, "#ffffffcc", 5, disc=[18, 12], punta=False, z=0.6),
                     flecha([[820, 1520], [820, 720]], 0.3, 0.7, "#ffffffcc", 5, disc=[18, 12], punta=False, z=0.6),
                     flecha([[300, 760], [400, 760]], 0.8, 1.1, CIAN, 8, z=0.6), flecha([[780, 760], [680, 760]], 0.8, 1.1, CIAN, 8, z=0.6)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "HACIA DENTRO", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(0.3, "trazo", -18)])


@v.plano(118, "puertas y ventanas en forma de trapecio: se dibuja el contorno del trapecio")
def _(d):
    return P(PIEDRA, [BG("bg_machu_tarde"), OB("puerta_trapecio", 540, 1100, 1080, z=0.45),
                      flecha([[184, 1640], [238, 1013], [454, 1013], [508, 1640]], 0.2, max(0.7, d * 0.5), ORO, 9, punta=False, z=0.6)],
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.2, d - 0.05, "TRAPECIO", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.2, "trazo", -18)])


@v.plano(126, "más anchas abajo: flechas que abren la base de la puerta")
def _(d):
    return P(PIEDRA, [BG("bg_machu_tarde"), OB("puerta_trapecio", 540, 1100, 1080, z=0.45),
                      flecha([[346, 1590], [196, 1590]], 0.05, 0.4, LIMA, 9, z=0.6), flecha([[346, 1590], [496, 1590]], 0.05, 0.4, LIMA, 9, z=0.6),
                      flecha([[346, 1060], [262, 1060]], 0.2, 0.5, ROJO, 7, z=0.6), flecha([[346, 1060], [430, 1060]], 0.2, 0.5, ROJO, 7, z=0.6)],
             cam(1.1, 1.18, (400, 1300)), "corte", hud=[cap(0.1, d - 0.05, "MÁS ANCHAS", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.05, "trazo", -18)])


@v.plano(129, "lleva más de quinientos años en pie: la ciudad al atardecer y los años que corren")
def _(d):
    return P(TARDE, [BG("bg_machu_tarde"), PZ("llama", 820, SM + 10, 380, z=0.5, keys=[{"t": 0, "x": 860}, {"t": d, "x": 760}])],
             cam(1.08, 1.0, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 500, max(0.7, d * 0.55), " AÑOS", contar_prefijo="+", tam=130, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "subida", -18)], energia=0.5)


@v.plano(136, "¿te atreverías a construir sin cemento? (bucle): el muro enorme vuelve a temblar y a encajar")
def _(d):
    return P(PIEDRA, [BG("bg_machu")] + muro(540, 1080, 1300, d, baila=(0.1, d - 0.2), amp=14),
             cam(1.0, 1.08, (540, 1080), temblor=2), "corte", hud=[cap(0.2, d - 0.05, "¿TE ATREVES?", "#141414", "#ff3df2e6", 110, y=560)],
             sfx=[(0.1, "rumor", -14)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(75, "micro: la junta, tan fina que no entra nada")(micro(PIEDRA, lambda d: muro(540, 1000, 3200, d), None, sfx="tic", foco=(540, 1000)))
v.plano(33, "micro: el percutor de piedra, de cerca")(micro(PIEDRA, lambda d: [BG("bg_machu_tarde"), OB("martillo_piedra", 540, 1100, 560, z=0.5, keys=[{"t": 0, "rot": -10}, {"t": d, "rot": 8}])],
                                                         None, sfx="golpe"))

golpes(v, n=6, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-a-03-machu-picchu-sin-mortero", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1212, "db": -13},
            claves=["piedras", "Nada", "cemento", "barro", "Machu", "Picchu", "Andes", "Perú", "metros", "incas", "cincuenta", "Pachacútec",
                    "hierro", "rueda", "Golpeaban", "duras", "bronce", "rompecabezas", "papel", "trabajo", "tiembla", "fallas", "terremoto",
                    "bailaran", "sitio", "inclinan", "dentro", "trapecio", "abajo", "quinientos", "construir"],
            ep_extra={"sfx_bajo_voz": True})
