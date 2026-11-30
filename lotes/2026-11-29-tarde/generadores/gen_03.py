"""03 · Cierra los ojos (los fosfenos) — método denso, estilo del vídeo largo. Lote 2026-11-29-tarde (Agente 20:00 (Jorge)).
Experimento del lote: vídeo más corto (≈49 s, 138 palabras).
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1129t as C  # noqa: E402
from comun_1129t import *  # noqa: E402,F401,F403
import ilus_1129t  # noqa: E402

SVG = ilus_1129t.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#05050a", "#000000"]
NOCHE = ["#141428", "#06060e"]
CIAN, MAG, LIMA, AMB, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"


def chispas(x, y, ancho, t0=0.0, pieza="fosf_puntos", z=0.7, rot=20, d=3.0):
    return OB(pieza, x, y, ancho, z=z, keys=[{"t": 0, "op": 0.0 if t0 > 0 else 0.7, "escala": 0.6 if t0 > 0 else 0.85, "rot": 0}, {"t": t0, "op": 0.0 if t0 > 0 else 0.7, "escala": 0.6 if t0 > 0 else 0.85},
                                             {"t": t0 + 0.25, "op": 1, "escala": 1.0}, {"t": d, "op": 1, "escala": 1.15, "rot": rot, "ease": "lineal"}])


@v.plano(0, "gancho: cara enorme con los ojos apretados y estallan luces de colores delante")
def _(d):
    return P(NOCHE, [BG("bg_dormitorio"), OB("frota_aprieta", 540, 1050, 1150, z=0.5), chispas(540, 820, 900, 0.0, d=d),
                     chispas(540, 820, 700, 0.15, "fosf_manchas", 0.72, -15, d)],
             cam(1.0, 1.08, (540, 900)), vineta=0.35, sfx=[(0.0, "brillo", -16)])


@v.plano(3, "si los aprietas, ves luces que no existen: todo negro y las luces bailan")
def _(d):
    return P(NEGRO, [chispas(540, 1000, 1000, 0.0, d=d), chispas(540, 1000, 800, 0.3, "fosf_manchas", 0.72, -20, d)], cam(1.0, 1.1, (540, 1000)), "corte",
             hud=[cap(0.3, d - 0.05, "NO EXISTEN", "#ffffff", "#c0392be6", 110, y=600)], sfx=[(0.3, "brillo", -18)])


@v.plano(11, "se llaman fosfenos: la cuadrícula brilla")
def _(d):
    return P(NEGRO, [OB("fosf_rejilla", 540, 1000, 1000, z=0.5, keys=[{"t": 0, "rot": -5}, {"t": d, "rot": 8}] + late(0.1, 2, 0.06, 0.4))],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "FOSFENOS", "#141414", "#2ff3ffe6", 130, y=600)], sfx=[(0.1, "ding", -18)])


@v.plano(14, "¿de dónde salen?: un ojo enorme que mira")
def _(d):
    return P(NOCHE, [BG("bg_seccion_cabeza"), OB("ojo", 540, 1050, 980, z=0.5, keys=aparece(0.0) + late(0.5, 1, 0.05, 0.3))],
             cam(1.0, 1.08, (540, 1050)), "corte", hud=[cap(0.05, d - 0.05, "¿DE DÓNDE?", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.05, "pop", -18)])


@v.plano(17, "al fondo del ojo, la retina: corte del ojo y se señala la retina")
def _(d):
    return P(NOCHE, [BG("bg_seccion_cabeza"), OB("corte_ojo", 540, 1000, 1040, z=0.5, keys=aparece(0.0)), senala(770, 1000, 0.3, d - 0.05, 130, MAG)],
             cam(1.0, 1.08, (600, 1000)), "corte", hud=[cap(0.3, d - 0.05, "RETINA", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.3, "pop", -18)])


@v.plano(24, "tiene células que avisan al cerebro cuando les llega luz: entra la luz y las células se encienden")
def _(d):
    els = [BG("bg_seccion_cabeza"), OB("celulas_retina", 540, 1050, 1000, z=0.5)]
    for i in range(4):
        x = 250 + i * 190
        els.append(flecha([[x, 560], [x, 820]], 0.1 + i * 0.1, 0.4 + i * 0.1, AMB, 10, z=0.7))
        els.append(brillo(x, 900, 120, AMB, 0.6, 0.6, keys=[{"t": 0, "op": 0}, {"t": 0.45 + i * 0.1, "op": 0}, {"t": 0.55 + i * 0.1, "op": 1}]))
    return P(NOCHE, els, cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.05, d - 0.05, "¡AVISAN!", "#141414", "#ffd23fe6", 110, y=600)],
             sfx=[(0.45, "pop", -20), (0.65, "pop", -20)])


@v.plano(28, "al cerebro: la señal viaja hasta el cerebro y se enciende")
def _(d):
    return P(NOCHE, [BG("bg_cerebro"), OB("cerebro", 600, 1050, 820, z=0.5), flecha([[40, 1150], [300, 1100], [470, 1060]], 0.0, 0.5, CIAN, 12, z=0.7),
                     brillo(600, 1050, 420, CIAN, 0.5, 0.45, keys=[{"t": 0, "op": 0}, {"t": 0.5, "op": 0}, {"t": 0.7, "op": 1}])],
             cam(1.0, 1.06, (560, 1050)), "corte", sfx=[(0.5, "ding", -18)])


@v.plano(33, "pero si aprietas el ojo, la presión también las activa: el ojo se aplasta con una flecha roja")
def _(d):
    k = [{"t": 0, "ex": 1.0}, {"t": 0.3, "ex": 1.0}, {"t": 0.6, "ex": 0.9, "ease": "salida"}, {"t": d, "ex": 0.9}]
    return P(NOCHE, [BG("bg_seccion_cabeza"), OB("corte_ojo", 560, 1000, 1000, z=0.5, keys=k),
                     flecha([[0, 1000], [130, 1000]], 0.1, 0.5, ROJO, 18, z=0.7),
                     brillo(770, 1000, 200, MAG, 0.7, 0.6, keys=[{"t": 0, "op": 0}, {"t": 0.6, "op": 0}, {"t": 0.75, "op": 1}] + late(0.8, 2, 0.1, 0.4))],
             cam(1.0, 1.05, (560, 1000)), "corte", hud=[cap(0.2, d - 0.05, "PRESIÓN", "#ffffff", "#c0392be6", 120, y=600)], sfx=[(0.5, "impacto", -18)])


@v.plano(43, "y el cerebro no sabe de dónde viene el aviso: el cerebro con dos flechas que llegan")
def _(d):
    return P(NOCHE, [BG("bg_cerebro"), OB("cerebro", 540, 1050, 760, z=0.5, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 3, "ease": "suave"}]),
                     flecha([[60, 800], [330, 950]], 0.1, 0.5, AMB, 12, z=0.7), flecha([[60, 1300], [330, 1150]], 0.3, 0.7, ROJO, 12, z=0.7)],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.5, d - 0.05, "¿LUZ O PRESIÓN?", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(0.1, "tic", -20), (0.3, "tic", -20)])


@v.plano(53, "para él, todo es luz: el cerebro brilla entero")
def _(d):
    return P(NOCHE, [BG("bg_cerebro"), OB("cerebro_brillo", 540, 1050, 860, z=0.5, keys=aparece(0.0) + late(0.2, 2, 0.06, 0.4)),
                     brillo(540, 1050, 520, AMB, 0.6, 0.45)], cam(1.0, 1.08, (540, 1050)), "corte",
             hud=[cap(0.1, d - 0.05, "TODO ES LUZ", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "ding", -16)])


@v.plano(58, "por eso ves puntos: los puntos de colores")
def _(d):
    return P(NEGRO, [chispas(540, 1000, 1050, 0.0, d=d)], cam(1.0, 1.08, (540, 1000)), "corte",
             hud=[cap(0.05, d - 0.05, "PUNTOS", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.05, "pop", -18)])


@v.plano(62, "manchas: manchas de colores que se mueven")
def _(d):
    return P(NEGRO, [chispas(540, 1000, 1050, 0.0, "fosf_manchas", 0.6, 25, d)], cam(1.0, 1.08, (540, 1000)), "corte",
             hud=[cap(0.0, d - 0.02, "MANCHAS", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.05, "pop", -18)])


@v.plano(64, "y hasta cuadrículas que se mueven: la rejilla gira")
def _(d):
    return P(NEGRO, [OB("fosf_rejilla", 540, 1000, 1050, z=0.5, keys=[{"t": 0, "rot": 0, "escala": 0.8}, {"t": d, "rot": 25, "escala": 1.05, "ease": "lineal"}])],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "CUADRÍCULAS", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.1, "whoosh", -18)])


@v.plano(69, "los griegos antiguos creían: un sabio griego pensativo")
def _(d):
    return P(["#3a1a14", "#120806"], [BG("bg_galeria"), OB("griego", 540, 1100, 1000, z=0.5, keys=aparece(0.0))],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "ANTIGUA GRECIA", "#ffffff", "#2a5ae8e6", 100, y=600)], sfx=[(0.05, "pop", -18)])


@v.plano(74, "que el ojo tenía fuego dentro: una llama dentro del ojo")
def _(d):
    return P(NOCHE, [BG("bg_seccion_cabeza"), OB("ojo", 540, 1050, 980, z=0.5), OB("llama_vela", 545, 1035, 150, z=0.6, keys=aparece(0.2) + late(0.4, 4, 0.08, 0.25)),
                     brillo(545, 1035, 200, "#ffb15e", 0.6, 0.55)],
             cam(1.1, 1.3, (540, 1040)), "corte", hud=[cap(0.3, d - 0.05, "¿FUEGO?", "#141414", "#ff9a5ae6", 130, y=600)], sfx=[(0.2, "roce", -18)])


@v.plano(79, "siglos después, Isaac Newton")
def _(d):
    return P(["#3a2a22", "#1a120e"], [BG("bg_estudio_1800"), OB("newton", 540, 1100, 1000, z=0.5, keys=aparece(0.0))],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "ISAAC NEWTON", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.05, "pop", -18)])


@v.plano(84, "se apretaba un lado del ojo y veía un anillo de color en el otro")
def _(d):
    return P(NOCHE, [BG("bg_seccion_cabeza"), OB("ojo", 540, 1050, 980, z=0.5), flecha([[0, 1050], [140, 1050]], 0.1, 0.5, ROJO, 18, z=0.7),
                     OB("fosf_anillo", 820, 1050, 420, z=0.6, keys=[{"t": 0, "op": 0, "escala": 0.5}, {"t": 0.6, "op": 0, "escala": 0.5}, {"t": 0.9, "op": 1, "escala": 1.0}] + late(1.0, 2, 0.06, 0.4))],
             cam(1.0, 1.05, (600, 1050)), "corte", hud=[cap(0.5, d - 0.05, "ANILLO", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.5, "impacto", -18), (0.9, "ding", -18)])


@v.plano(98, "también salen: la cara de sorpresa")
def _(d):
    return P(NOCHE, [BG("bg_dormitorio"), OB("frota_sorpresa", 540, 1050, 1100, z=0.5, keys=aparece(0.0))], cam(1.0, 1.06, (540, 900)), "corte",
             hud=[cap(0.0, d - 0.02, "TAMBIÉN", "#ffffff", "#141414e6", 110, y=600)], sfx=[(0.05, "pop", -18)])


@v.plano(109, "y muchos astronautas los ven con los ojos cerrados: astronauta en órbita")
def _(d):
    return P(["#02030a", "#0a1030"], [BG("bg_estratosfera"), OB("astronauta", 540, 1000, 560, z=0.5, keys=[{"t": 0, "rot": -6}, {"t": d, "rot": 6, "ease": "suave"}] + flota(d, 18, 1000)),
                                      OB("particula", -300, 700, 500, z=0.7, keys=[{"t": 0, "x": -300}, {"t": min(d, 1.0), "x": 1400, "ease": "lineal"}])],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.3, d - 0.05, "ASTRONAUTAS", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.3, "whoosh", -18)])


@v.plano(118, "partículas del espacio que les cruzan el ojo: la partícula atraviesa el ojo y salta una chispa")
def _(d):
    return P(NEGRO, [OB("ojo", 540, 1050, 980, z=0.5), OB("particula", -300, 1040, 600, z=0.7, keys=[{"t": 0, "x": -300}, {"t": 0.6, "x": 1500, "ease": "lineal"}]),
                     OB("destello", 540, 1040, 420, z=0.75, keys=[{"t": 0, "op": 0}, {"t": 0.3, "op": 0}, {"t": 0.38, "op": 1}, {"t": 0.8, "op": 0}])],
             cam(1.05, 1.15, (540, 1050)), "corte", hud=[cap(0.4, d - 0.05, "PARTÍCULAS", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.3, "whoosh", -16), (0.38, "brillo", -18)])


@v.plano(126, "eso sí: frotarse fuerte no es buena idea: la cara con los ojos cerrados, en calma")
def _(d):
    return P(NOCHE, [BG("bg_dormitorio"), OB("frota_cerrados", 540, 1050, 1100, z=0.5)], cam(1.05, 1.12, (540, 900)), "corte",
             hud=[cap(0.2, d - 0.05, "SIN FROTAR FUERTE", "#ffffff", "#c0392be6", 96, y=600)], sfx=[(0.2, "pop", -18)])


@v.plano(134, "¿tú los has visto? (bucle): vuelve la cara con las luces")
def _(d):
    return P(NOCHE, [BG("bg_dormitorio"), OB("frota_aprieta", 540, 1050, 1150, z=0.5), chispas(540, 820, 900, 0.1, d=d)],
             cam(1.0, 1.06, (540, 900)), "corte", sfx=[(0.1, "brillo", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000)):
    def fn(d):
        return P(fondo, els(d), cam(1.15, 1.3, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 120, y=600)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(100, "micro: estornudar")(micro(NOCHE, lambda d: [BG("bg_dormitorio"), OB("frota_aprieta", 540, 1050, 1100)], "ESTORNUDO", "#ffffff", "#141414e6", foco=(540, 850)))
v.plano(102, "micro: toser")(micro(NOCHE, lambda d: [BG("bg_dormitorio"), OB("frota_sorpresa", 540, 1050, 1100)], "TOS", "#ffffff", "#141414e6", foco=(540, 850)))
v.plano(105, "micro: levantarte de golpe")(micro(NOCHE, lambda d: [BG("bg_dormitorio"), OB("frota_cerrados", 540, 1050, 1100, keys=[{"t": 0, "y": 1250}, {"t": 0.3, "y": 1050, "ease": "salida"}])],
                                                    "DE GOLPE", "#ffffff", "#141414e6", "whoosh", foco=(540, 850)))
v.plano(95, "micro: el anillo")(micro(NEGRO, lambda d: [OB("fosf_anillo", 540, 1000, 900, keys=late(0.0, 2, 0.06, 0.3))], sfx="ding"))

v.plano(40, "micro: presión")(micro(NOCHE, lambda d: [BG("bg_seccion_cabeza"), OB("corte_ojo", 700, 1000, 1500)], "PRESIÓN", "#ffffff", "#c0392be6", "impacto", foco=(800, 1000)))
v.plano(113, "micro: los ojos cerrados del astronauta")(micro(["#02030a", "#0a1030"], lambda d: [BG("bg_estratosfera"), OB("astronauta", 540, 1100, 1200)], sfx="tic", foco=(540, 700)))

v.construir("2026-11-29-tarde-03-fosfenos", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1293, "db": -13},
            claves=["ojos", "aprietas", "luces", "existen", "fosfenos", "retina", "células", "cerebro", "presión", "luz", "puntos", "manchas",
                    "cuadrículas", "griegos", "fuego", "Newton", "anillo", "estornudar", "toser", "astronautas", "partículas", "fuerte"],
            ep_extra={"sfx_bajo_voz": True})
