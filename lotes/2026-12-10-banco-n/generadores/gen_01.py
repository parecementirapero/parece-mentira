"""01 · Por qué salen los ojos rojos en las fotos (el flash rebota en la coroides, llena de sangre) — método denso, estilo del vídeo largo.
Lote 2026-12-10-banco-n. Gancho de dato («Ese rojo es tu sangre.»).
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210n as C  # noqa: E402
from comun_1210n import *  # noqa: E402,F401,F403
import ilus_1210n  # noqa: E402

SVG = ilus_1210n.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
PIEL = ["#d89a76", "#9a5a3e"]
OJO = ["#141a2a", "#05070e"]
SANGRE = ["#3a0a10", "#12030a"]
NOCHE = ["#141a34", "#06060e"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SF = C.SUELO["bg_fiesta"]


def ojo(n, x=540, y=1000, ancho=1500, keys=None, z=0.45):
    """Ojo de frente (lienzo 1000×600): la pupila queda en (x, y - 0,01·ancho)."""
    return OB(n, x, y, ancho, z=z, keys=keys)


def dilata(t0, t1, x=540, y=1000, ancho=1500, de="ojo_peque", a="ojo_grande", keys=None):
    """La pupila cambia de tamaño: un ojo se funde en el otro entre t0 y t1 (misma caja)."""
    k = keys or []
    return [OB(de, x, y, ancho, z=0.45, keys=list(k) + [{"t": 0, "op": 1}, {"t": t0, "op": 1}, {"t": t1, "op": 0}]),
            OB(a, x, y, ancho, z=0.46, keys=list(k) + [{"t": 0, "op": 0}, {"t": t0, "op": 0}, {"t": t1, "op": 1}])]


S_SEC = 1.15


def sp(px, py, x0=540, y0=1000, s=S_SEC):
    """Punto del lienzo del ojo en corte (1000×800) → pantalla."""
    return [x0 + (px - 500) * s, y0 + (py - 400) * s]


def seccion(keys=None):
    return OB("ojo_seccion", 540, 1000, 1000 * S_SEC, z=0.4, keys=keys)


def camara(x=540, y=1100, ancho=800, keys=None, z=0.5):
    return OB("camara_flash", x, y, ancho, z=z, keys=keys)


def flash_de(x, y, ancho, t0, veces=1, cada=0.18, z=0.7, r=520):
    """Destello del flash de una cámara colocada en (x, y) con ese ancho: la ventana del flash está en (0,45, 0,13) del lienzo."""
    fx_, fy_ = x + (297 - 330) * ancho / 660, y + (86 - 330) * ancho / 660
    els = []
    for i in range(veces):
        t = t0 + i * cada
        els.append(OB("destello", fx_, fy_, r, z=z, keys=[{"t": 0, "op": 0, "escala": 0.3}, {"t": t, "op": 0, "escala": 0.3},
                                                          {"t": t + 0.04, "op": 1, "escala": 1.2, "ease": "salida"}, {"t": t + 0.16, "op": 0, "escala": 0.8}]))
    return els


def blanco(t, op=0.85, dur=0.18):
    """Fogonazo blanco a pantalla completa (el flash)."""
    return {"tipo": "forma", "forma": "rect", "ancho": 1300, "alto": 2200, "relleno": "#ffffff", "x": 540, "y": 960, "z": 0.95,
            "keys": [{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.03, "op": op}, {"t": t + dur, "op": 0}]}


def foto(persona, x, y, ancho, rot=0, cae_de=None, dx=0, persona2=None, t2=None, z=0.5, entra=None):
    """Foto instantánea (marco_foto) con una persona. Sin claves de posición compartidas (cada capa se mueve con su propio
    desplazamiento): `cae_de`=(t0, t1, y0) la deja caer desde y0; `dx` la desliza en horizontal durante el plano."""
    els = retrato(persona, x, y, ancho, marco="marco_foto", fondo="fondo_foto", z=z, persona2=persona2, t2=t2)
    for e in els:
        ex, ey = e["x"], e["y"]
        k = [{"t": 0, "rot": rot}]
        if cae_de:
            t0, t1, y0 = cae_de
            k += cae(t0, t1, ey + (y0 - y), ey)
        if dx:
            k += [{"t": 0, "x": ex - dx}, {"t": 4, "x": ex + dx}]
        if entra is not None:
            k += [{"t": 0, "op": 0}, {"t": entra, "op": 0}, {"t": entra + 0.05, "op": 1}]
        e["keys"] = k + [kk for kk in e.get("keys", []) if "op" in kk and len(kk) <= 3 and "x" not in kk and "y" not in kk]
    return els


@v.plano(0, "gancho: el ojo enorme con la pupila roja que late, y salta el flash")
def _(d):
    return P(PIEL, [ojo("ojo_rojo", keys=arranque(540, 1000, d, "abajo", 200, 30)),
                    brillo(540, 985, 260, ROJO, 0.7, 0.5, pulso=[0.35, 0.9]), blanco(0.45, 0.7)],
             cam(1.0, 1.12, (540, 990)), vineta=0.6, sfx=[(0.0, "zap", -14), (0.45, "brillo", -12), (0.6, "impacto", -16)], energia=0.8)


@v.plano(4, "tu sangre: glóbulos rojos que corren por un vaso")
def _(d):
    return P(SANGRE, [OB("capas_retina", 540, 1000, 2600, z=0.4, keys=[{"t": 0, "x": 640}, {"t": d, "x": 440}])],
             cam(1.0, 1.08, (540, 1000)), "corte", hud=[cap(0.05, d - 0.03, "SANGRE", "#ffffff", "#ff3d3de6", 130, y=560)], sfx=[(0.05, "agua", -18)])


@v.plano(5, "la ilumina el flash: la cámara de frente dispara")
def _(d):
    return P(NOCHE, [BG("bg_fiesta"), camara(540, 1120, 820, keys=aparece(0.0, 0.3) + [{"t": 0.3, "escala": 1.0}, {"t": d, "escala": 1.05}])]
             + flash_de(540, 1120, 820, 0.45, r=700) + [blanco(0.47, 0.6)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.6, d - 0.05, "¡FLASH!", "#141414", "#ffd23fe6", 130, y=580)],
             sfx=[(0.45, "zap", -12), (0.5, "brillo", -16)])


@v.plano(9, "la luz entra por la pupila: el ojo en corte y un rayo blanco que entra")
def _(d):
    return P(OJO, [seccion(keys=aparece(0.0, 0.3)), flecha([[-40, 1000], sp(300, 400)], 0.2, 0.6, "#ffffffee", 14, z=0.6),
                   senala(*sp(300, 400), 0.5, d - 0.05, 110, CIAN)],
             cam(1.0, 1.06, (480, 1000)), "corte", hud=[cap(0.25, d - 0.05, "PUPILA", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(0.2, "trazo", -18)])


@v.plano(15, "cruza el ojo y llega a la retina: el rayo atraviesa el ojo hasta el fondo")
def _(d):
    return P(OJO, [seccion(), flecha([[-40, 1000], sp(300, 400), sp(780, 400)], 0.0, max(0.6, d * 0.4), "#ffffffee", 14, z=0.6),
                   brillo(*sp(790, 400), 90, "#ffe8a0", 0.7, 0.62, keys=[{"t": 0, "op": 0}, {"t": max(0.6, d * 0.4), "op": 0}, {"t": max(0.6, d * 0.4) + 0.1, "op": 1}]),
                   senala(*sp(790, 400), max(0.6, d * 0.4), d - 0.05, 120, "#f08a5e")],
             cam(1.0, 1.06, (620, 1000)), "corte", hud=[cap(max(0.5, d * 0.4), d - 0.05, "RETINA", "#141414", "#ffb07ae6", 110, y=560)], sfx=[(0.1, "trazo", -18), (max(0.6, d * 0.4), "tic", -18)])


@v.plano(23, "detrás hay una capa llena de vasos: la cámara baja de la retina a la capa roja")
def _(d):
    return P(SANGRE, [OB("capas_retina", 540, 1000, 1500, z=0.4), polvo("#ff8a8a", 20, (0, 900, 1080, 1700), 4)],
             cam(1.05, 1.25, (540, 700), (540, 1250)), "corte",
             hud=[cap(0.4, d - 0.05, "VASOS SANGUÍNEOS", "#ffffff", "#ff3d3de6", 92, y=560)], sfx=[(0.1, "whoosh", -18), (0.5, "agua", -20)])


@v.plano(31, "la coroides: la capa roja de cerca, que late")
def _(d):
    return P(SANGRE, [OB("capas_retina", 540, 1000, 1500, z=0.4, keys=late(0.1, 2, 0.04, 0.4)),
                      brillo(540, 1300, 380, ROJO, 0.5, 0.5, pulso=[0.3, 0.8])],
             cam(1.4, 1.5, (540, 1300)), "corte", hud=[amarillo(0.15, d - 0.05, "COROIDES", y=640, tam=130, color=ROJO)], sfx=[(0.1, "pop", -16)])


@v.plano(33, "ahí rebota y vuelve teñida de rojo: entra blanco y sale rojo")
def _(d):
    t = max(0.4, d * 0.25)
    return P(OJO, [seccion(), flecha([[-40, 980], sp(300, 383), sp(780, 383)], 0.0, t, "#ffffffee", 12, z=0.6),
                   flecha([sp(780, 417), sp(300, 417), [-40, 1020]], t, min(d - 0.1, t + 0.5), "#ff3d3dee", 16, z=0.61),
                   brillo(*sp(790, 400), 120, ROJO, 0.8, 0.62, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.1, "op": 1}]),
                   brillo(*sp(300, 400), 70, ROJO, 0.6, 0.62, keys=[{"t": 0, "op": 0}, {"t": t + 0.4, "op": 0}, {"t": t + 0.5, "op": 1}])],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(t, d - 0.05, "VUELVE ROJA", "#ffffff", "#ff3d3de6", 110, y=560)],
             sfx=[(0.05, "trazo", -18), (t, "golpe", -16), (t + 0.1, "whoosh", -18)])


@v.plano(40, "por eso la pupila, que siempre se ve negra: el ojo normal, la pupila negra señalada")
def _(d):
    return P(PIEL, [ojo("ojo_grande", keys=[{"t": 0, "escala": 1.05}, {"t": d, "escala": 1.0}]), senala(540, 985, 0.3, d - 0.05, 130, CIAN)],
             cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(0.5, d - 0.05, "NEGRA", "#ffffff", "#141414e6", 120, y=560)], sfx=[(0.3, "pop", -18)])


@v.plano(49, "en la foto brilla: la foto de una chica con los ojos rojos cae sobre la mesa")
def _(d):
    return P(NOCHE, [BG("bg_fiesta")] + foto("amiga_rojos", 540, 1060, 760, -4, cae_de=(0.0, 0.45, 600)) +
             [brillo(540 - 38, 960, 40, ROJO, 0.8, 0.6, pulso=[0.2, 0.9]), brillo(540 + 38, 960, 40, ROJO, 0.8, 0.6, pulso=[0.2, 0.9])],
             cam(1.0, 1.1, (540, 1000)), "corte", hud=[cap(0.4, d - 0.05, "BRILLA", "#ffffff", "#ff3d3de6", 120, y=580)], sfx=[(0.35, "golpe", -18), (0.5, "brillo", -16)])


@v.plano(53, "¿y por qué no pasa siempre?: dos fotos, una con ojos rojos y otra normal")
def _(d):
    return P(NOCHE, [BG("bg_fiesta")] + foto("amiga_rojos", 330, 1060, 520, -7, dx=15)
             + foto("amigo_foto", 760, 1080, 520, 6, dx=-15, entra=0.15),
             cam(1.0, 1.05, (540, 1060)), "corte", hud=[cap(0.1, d - 0.05, "¿POR QUÉ?", "#141414", "#ff3df2e6", 130, y=580)], sfx=[(0.15, "pop", -18)])


@v.plano(59, "por la pupila: el ojo de cerca, la pupila late")
def _(d):
    return P(PIEL, [ojo("ojo_grande", 540, 1000, 2400, keys=late(0.05, 2, 0.05, 0.3)), senala(540, 976, 0.1, d - 0.05, 200, CIAN),
                    polvo("#ffffff", 16, (0, 400, 1080, 1600), 7)], cam(1.0, 1.05, (540, 980)), "corte",
             hud=[cap(0.05, d - 0.03, "PUPILA", "#141414", "#2ff3ffe6", 120, y=580)], sfx=[(0.05, "tic", -18)])


@v.plano(62, "en la oscuridad se abre mucho: se apaga la luz y la pupila se agranda")
def _(d):
    t0 = min(0.5, d * 0.3)
    oscuro = {"tipo": "forma", "forma": "rect", "ancho": 1300, "alto": 2200, "relleno": "#05060e", "x": 540, "y": 960, "z": 0.3,
              "keys": [{"t": 0, "op": 0}, {"t": t0 * 0.6, "op": 0.65}]}
    return P(PIEL, [oscuro] + dilata(t0, t0 + 0.6),
             cam(1.0, 1.06, (540, 990)), "corte", hud=[cap(t0, d - 0.05, "SE ABRE", "#141414", "#5dff8ae6", 120, y=560)],
             sfx=[(0.05, "tic", -16), (t0, "subida", -18)], energia=0.4)


@v.plano(68, "para dejar entrar más luz: muchos rayos entran por la pupila abierta")
def _(d):
    els = [seccion()]
    for k, dy in enumerate((-30, 0, 30)):
        els.append(flecha([[-40, 1000 + dy * 4], sp(300, 400 + dy), sp(780, 400 + dy * 2.5)], 0.05 + k * 0.12, 0.5 + k * 0.12, "#ffffffdd", 10, z=0.6))
    return P(OJO, els, cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.4, d - 0.05, "MÁS LUZ", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.05, "trazo", -18)])


@v.plano(73, "¿y el flash?: la cámara en la fiesta, el flash se enciende")
def _(d):
    return P(NOCHE, [BG("bg_fiesta"), camara(540, 1150, 700, keys=[{"t": 0, "rot": -8}, {"t": d, "rot": 4}])] + flash_de(540, 1150, 700, 0.3, r=600),
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.05, d - 0.03, "¿Y EL FLASH?", "#141414", "#ff3df2e6", 110, y=580)], sfx=[(0.3, "zap", -14)])


@v.plano(76, "dura tan poco que a la pupila no le da tiempo a cerrarse: fogonazo y la pupila sigue abierta")
def _(d):
    return P(PIEL, [ojo("ojo_grande", keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.06}]), blanco(0.25, 0.85, 0.12),
                    ojo("ojo_rojo", z=0.47, keys=[{"t": 0, "op": 0}, {"t": 0.3, "op": 0}, {"t": 0.32, "op": 1}, {"t": d, "escala": 1.06}])],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.6, d - 0.05, "NO DA TIEMPO", "#ffffff", "#ff3d3de6", 110, y=560)],
             sfx=[(0.25, "zap", -12), (0.6, "tictac", -20)])


@v.plano(89, "si el flash va pegado al objetivo: la cámara, flash y lente señalados y unidos")
def _(d):
    fl, le = (500, 804), (500, 1244)
    return P(NOCHE, [BG("bg_fiesta"), camara(540, 1100, 800), senala(*fl, 0.2, d - 0.05, 110, ORO), senala(*le, 0.4, d - 0.05, 190, CIAN),
                     flecha([[fl[0] + 140, fl[1]], [fl[0] + 140, le[1] - 160]], 0.6, 0.9, "#ffffffcc", 6, disc=[14, 10], z=0.8)],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.5, d - 0.05, "PEGADO", "#141414", "#ffd23fe6", 120, y=580)], sfx=[(0.2, "pop", -18), (0.6, "trazo", -18)])


@v.plano(97, "el reflejo vuelve recto a la cámara: cámara a la izquierda, ojo a la derecha, rayo de ida y vuelta")
def _(d):
    t = max(0.45, d * 0.35)
    return P(NOCHE, [BG("bg_fiesta"), camara(250, 1050, 420), ojo("ojo_rojo", 800, 1020, 700),
                     flecha([[230, 980], [800, 1000]], 0.05, t, "#ffffffee", 10, z=0.7),
                     flecha([[800, 1030], [260, 1110]], t, t + 0.4, "#ff3d3dee", 14, z=0.71)] + flash_de(250, 1050, 420, 0.03, r=340),
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(t + 0.1, d - 0.05, "RECTO", "#ffffff", "#ff3d3de6", 120, y=560)],
             sfx=[(0.03, "zap", -16), (t, "whoosh", -16)])


@v.plano(104, "¿cómo se evita?: la cámara gira y aparece un signo de interrogación")
def _(d):
    return P(NOCHE, [BG("bg_fiesta"), camara(540, 1100, 760, keys=[{"t": 0, "rot": 8, "escala": 0.9}, {"t": 0.4, "rot": 0, "escala": 1.0, "ease": "elastico"}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.05, d - 0.03, "¿TRUCO?", "#141414", "#ff3df2e6", 130, y=580)], sfx=[(0.05, "pop", -18)])


@v.plano(107, "muchas cámaras lanzan destellos cortos antes de la foto: el flash parpadea tres veces")
def _(d):
    return P(NOCHE, [BG("bg_fiesta"), camara(540, 1120, 820)] + flash_de(540, 1120, 820, 0.25, veces=3, cada=0.22, r=420),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "DESTELLOS", "#141414", "#ffd23fe6", 120, y=580)],
             sfx=[(0.25, "tic", -14), (0.47, "tic", -14), (0.69, "tic", -14)])


@v.plano(117, "la pupila se cierra: el ojo con la pupila que se encoge")
def _(d):
    return P(PIEL, dilata(0.15, 0.6, de="ojo_grande", a="ojo_peque") + [senala(540, 985, 0.5, d - 0.05, 90, LIMA)],
             cam(1.0, 1.06, (540, 990)), "corte", hud=[cap(0.3, d - 0.05, "SE CIERRA", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(0.15, "subida", -20)])


@v.plano(121, "y el rojo casi desaparece: la foto de la chica pierde el rojo")
def _(d):
    t2 = max(0.3, d * 0.3)
    return P(NOCHE, [BG("bg_fiesta")] + foto("amiga_rojos", 540, 1060, 760, 3, persona2="amiga_foto", t2=t2) + flash_de(540, 1600, 600, t2 - 0.15, r=500),
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(t2 + 0.15, d - 0.05, "¡SIN ROJO!", "#141414", "#5dff8ae6", 120, y=580)], sfx=[(t2, "ding", -16)])


@v.plano(126, "también ayuda encender la luz del cuarto: el interruptor se enciende y la fiesta se ilumina")
def _(d):
    t = max(0.4, d * 0.3)
    luz = {"tipo": "forma", "forma": "rect", "ancho": 1300, "alto": 2200, "relleno": "#fff4d8", "x": 540, "y": 960, "z": 0.2,
           "keys": [{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.08, "op": 0.45}]}
    return P(NOCHE, [BG("bg_fiesta"), luz, OB("interruptor_off", 540, 1080, 420, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.02, "op": 0}]),
                     OB("interruptor_on", 540, 1080, 420, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.02, "op": 1}] + late(t, 1, 0.08, 0.3)),
                     brillo(540, 700, 500, "#fff4d8", 0.6, 0.3, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.1, "op": 1}])],
             cam(1.0, 1.06, (540, 1080)), "corte", hud=[cap(t + 0.1, d - 0.05, "ENCIENDE LA LUZ", "#141414", "#ffd23fe6", 100, y=580)],
             sfx=[(t, "tic", -12), (t + 0.05, "brillo", -18)])


@v.plano(133, "¿cuántas fotos tuyas…?: caen varias fotos con ojos rojos")
def _(d):
    return P(NOCHE, [BG("bg_fiesta")] + foto("amigo_rojos", 320, 1020, 520, -8, cae_de=(0.0, 0.4, 500))
             + foto("amiga_rojos", 760, 1120, 520, 7, cae_de=(0.15, 0.55, 500)),
             cam(1.0, 1.05, (540, 1060)), "corte", hud=[cap(0.05, d - 0.03, "¿Y TUS FOTOS?", "#141414", "#ff3df2e6", 110, y=580)],
             sfx=[(0.3, "golpe", -18), (0.45, "golpe", -18)])


@v.plano(137, "ojos de vampiro (bucle): el ojo rojo enorme otra vez, latiendo")
def _(d):
    return P(PIEL, [ojo("ojo_rojo", keys=[{"t": 0, "escala": 1.1}, {"t": d, "escala": 1.0}]), brillo(540, 985, 260, ROJO, 0.7, 0.5, pulso=[0.35, 0.9])],
             cam(1.08, 1.0, (540, 990)), "corte", hud=[cap(0.1, d - 0.05, "¿VAMPIRO?", "#ffffff", "#ff3d3de6", 130, y=560)],
             sfx=[(0.1, "rumor", -16)], energia=0.6)


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000), y=560):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(86, "micro: el destello de cerca")(micro(NOCHE, lambda d: [OB("destello", 540, 1000, 900, z=0.6, keys=late(0.0, 2, 0.2, 0.2)), brillo(540, 1000, 500, "#ffffff", 0.6, 0.5, pulso=[0.2, 0.8]),
                                                       polvo("#ffffff", 30, (0, 400, 1080, 1600), 9)], None, sfx="zap"))
v.plano(111, "micro: el flash de la cámara de cerca")(micro(NOCHE, lambda d: [camara(540, 1300, 1400)] + flash_de(540, 1300, 1400, 0.05, veces=2, cada=0.18, r=600),
                                                            None, sfx="tic", foco=(500, 900)))

golpes(v, n=6, deja=1.0, maximo=0.7)
partir(v, n=3)
v.construir("2026-12-10-banco-n-01-ojos-rojos-flash", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1401, "db": -13},
            claves=["rojo", "sangre", "flash", "pupila", "retina", "vasos", "coroides", "rebota", "negra", "brilla", "oscuridad", "abre",
                    "luz", "tiempo", "objetivo", "recto", "evita", "destellos", "cierra", "desaparece", "encender", "vampiro"],
            ep_extra={"sfx_bajo_voz": True})
