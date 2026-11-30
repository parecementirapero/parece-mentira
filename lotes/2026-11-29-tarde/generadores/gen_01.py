"""01 · Nadie sonreía en las fotos antiguas — método denso, estilo del vídeo largo. Lote 2026-11-29-tarde (Agente 20:00 (Jorge)).
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1129t as C  # noqa: E402
from comun_1129t import *  # noqa: E402,F401,F403
import ilus_1129t  # noqa: E402

SVG = ilus_1129t.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
EST = ["#3a2a22", "#1a120e"]
GAL = ["#3a1a14", "#120806"]
CLARO = ["#f6efe0", "#c8b090"]
S_E = SUELO["bg_estudio_1800"]
ORO, ROJO, CIAN = "#ffd23f", "#ff3d3d", "#2ff3ff"


def balancea(amp=3.0, periodo=1.6, d=4.0):
    ks, t, s = [], 0.0, 1
    while t <= d + periodo:
        ks.append({"t": round(t, 3), "rot": s * amp, "ease": "suave"})
        t += periodo / 2
        s = -s
    return ks


@v.plano(0, "gancho: retrato antiguo enorme y serio que cae y se balancea delante de la cámara")
def _(d):
    k = [{"t": 0, "y": 700, "escala": 1.25}, {"t": 0.35, "y": 1000, "escala": 1.0, "ease": "salida"}] + balancea(2.5, 1.4, d)[1:]
    return P(EST, [BG("bg_estudio_1800")] + retrato("sep_h_serio", 540, 1000, 820, keys=k),
             cam(1.0, 1.05, (540, 1000)), vineta=0.35, sfx=[(0.0, "whoosh", -14), (0.35, "impacto", -16)])


@v.plano(5, "mira cualquier retrato del siglo diecinueve: pared de la galería con tres retratos que aparecen")
def _(d):
    els = [BG("bg_galeria")]
    els += retrato("sep_m_seria", 260, 880, 380, keys=aparece(0.05))
    els += retrato("pint_serio", 800, 880, 400, marco="marco_cuadro", fondo="fondo_cuadro", keys=aparece(0.25))
    els += retrato("sep_h_serio", 540, 1330, 340, keys=aparece(0.45))
    return P(GAL, els, cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.5, d - 0.05, "SIGLO XIX", "#141414", "#ffd23fe6", 110, y=560)],
             sfx=[(0.05, "pop", -20), (0.25, "pop", -20), (0.45, "pop", -20)])


@v.plano(11, "todos serios, como enfadados: la mujer del retrato, de cerca")
def _(d):
    return P(GAL, [BG("bg_galeria")] + retrato("sep_m_seria", 540, 1050, 900), cam(1.05, 1.25, (540, 900)), "corte",
             hud=[cap(0.1, d - 0.05, "TODOS SERIOS", "#ffffff", "#c0392be6", 100, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(15, "¿por qué?: retratos que se encienden uno tras otro")
def _(d):
    els = [BG("bg_galeria")]
    for i, (p, x) in enumerate((("sep_h_serio", 230), ("sep_m_seria", 540), ("sep_h_serio", 850))):
        els += retrato(p, x, 1000, 300, keys=aparece(0.03 + i * 0.08))
    return P(GAL, els, cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(0.05, d - 0.05, "¿POR QUÉ?", "#141414", "#ffd23fe6", 130, y=500)],
             sfx=[(0.05, "impacto", -18)])


@v.plano(17, "lo primero era el tiempo: reloj de arena que cae en el estudio")
def _(d):
    return P(EST, [BG("bg_estudio_1800")] + flip(["reloj_arena_a", "reloj_arena_b"], d, 2.5, base=lambda n: OB(n, 540, 1050, 520, z=0.6, keys=aparece(0.0))),
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "EL TIEMPO", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.05, "roce", -18)])


@v.plano(22, "hacia mil ochocientos treinta y nueve: la cámara de fuelle en el estudio")
def _(d):
    return P(EST, [BG("bg_estudio_1800"), PZ("camara_fuelle", 560, S_E, 1050, keys=aparece(0.0), pie=25)],
             cam(1.0, 1.05, (560, 1050)), "corte",
             hud=[contador(0.05, d - 0.05, 1800, 1839, max(0.5, d * 0.6), miles=False, tam=130, color="#141414", capsula="#ffffffe6", y=600)],
             sfx=[(0.05, "tic", -20)])


@v.plano(28, "una foto podía tardar hasta un cuarto de hora: el contador de minutos corre junto a la cámara")
def _(d):
    S = S_E
    return P(EST, [BG("bg_estudio_1800"), PZ("camara_fuelle", 300, S, 900), PZ("sep_pie", 800, S, 900, keys=aparece(0.0))],
             cam(1.0, 1.06, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 15, max(0.8, d * 0.8), " MIN", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "tic", -20), (d * 0.5, "tic", -20)])


@v.plano(37, "había que quedarse quieto como una estatua: el señor posa rígido; foco que lo ilumina")
def _(d):
    return P(EST, [BG("bg_estudio_1800"), PZ("sep_pie", 540, S_E, 1250), brillo(540, 900, 380, "#fff0c8", 0.35, 0.45, keys=late(0.2, 2, 0.05, 0.6))],
             cam(1.15, 1.25, (540, 800)), "corte", hud=[cap(0.2, d - 0.05, "QUIETO", "#ffffff", "#141414e6", 120, y=600)], sfx=[(0.2, "pop", -20)])


@v.plano(44, "y una sonrisa no aguanta tanto: la sonrisa del retrato se apaga")
def _(d):
    return P(EST, [BG("bg_estudio_1800")] + retrato("sep_h_sonrie", 540, 1000, 820, persona2="sep_h_serio", t2=max(0.4, d * 0.55)),
             cam(1.1, 1.2, (540, 900)), "corte", hud=[cap(0.1, d - 0.05, "NO AGUANTA", "#ffffff", "#c0392be6", 110, y=600)],
             sfx=[(max(0.4, d * 0.55), "roce", -18)])


@v.plano(50, "pero en pocos años bastaban unos segundos: el flash de la cámara")
def _(d):
    return P(EST, [BG("bg_estudio_1800"), PZ("camara_fuelle_sin", 540, S_E, 1100),
                   OB("destello", 330, 980, 560, z=0.7, keys=[{"t": 0, "op": 0, "escala": 0.4}, {"t": 0.3, "op": 0, "escala": 0.4}, {"t": 0.4, "op": 1, "escala": 1.2}, {"t": 0.9, "op": 0, "escala": 1.4}])],
             cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 900, 20, max(0.6, d * 0.7), " S", miles=False, tam=130, color="#141414", capsula="#5dff8ae6", y=600)],
             sfx=[(0.4, "ding", -16)])


@v.plano(57, "¿y sabes qué? la gente siguió seria: dos retratos serios nuevos")
def _(d):
    els = [BG("bg_galeria")] + retrato("sep_m_seria", 300, 1000, 440, keys=aparece(0.0)) + retrato("sep_h_serio", 780, 1000, 440, keys=aparece(0.15))
    return P(GAL, els, cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.0, d - 0.05, "SIGUIÓ SERIA", "#ffffff", "#c0392be6", 100, y=600)],
             sfx=[(0.0, "pop", -20), (0.15, "pop", -20)])


@v.plano(64, "la razón de fondo era la pintura: el caballete con un cuadro")
def _(d):
    S = SUELO["bg_galeria"]
    return P(GAL, [BG("bg_galeria"), PZ("caballete", 540, S, 1100, keys=aparece(0.0)), brillo(540, 800, 400, "#ffe0a0", 0.3, 0.3)],
             cam(1.0, 1.06, (540, 950)), "corte", hud=[cap(0.2, d - 0.05, "LA PINTURA", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.05, "whoosh", -18)])


@v.plano(71, "antes de la cámara, un retrato era un cuadro solemne: retrato pintado en marco dorado")
def _(d):
    return P(GAL, [BG("bg_galeria")] + retrato("pint_serio", 540, 1000, 820, marco="marco_cuadro", fondo="fondo_cuadro", keys=aparece(0.0)),
             cam(1.0, 1.08, (540, 1000)), "corte", hud=[cap(0.3, d - 0.05, "SOLEMNE", "#ffffff", "#141414e6", 110, y=600)], sfx=[(0.05, "pop", -18)])


@v.plano(81, "y en los cuadros casi nadie enseñaba los dientes: zoom a la boca y se tacha")
def _(d):
    return P(GAL, [BG("bg_galeria")] + retrato("pint_serio", 540, 1000, 820, marco="marco_cuadro", fondo="fondo_cuadro"),
             cam(1.2, 1.7, (540, 1000), (540, 1020)), "corte", hud=[cap(0.2, d - 0.05, "SIN DIENTES", "#ffffff", "#c0392be6", 110, y=600)],
             sfx=[(0.2, "pop", -18)])


@v.plano(90, "y cuidarse los dientes era cosa de pocos: una muela que brilla")
def _(d):
    return P(CLARO, [BG("bg_oficina_gris"), BANDA(), OB("diente", 540, 1050, 560, z=0.6, keys=aparece(0.0) + late(0.4, 2, 0.06, 0.4)),
                     brillo(540, 1050, 380, "#ffffff", 0.4, 0.5)],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "UN LUJO", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.05, "ding", -18)])


@v.plano(98, "en Inglaterra, algunos fotógrafos: el fotógrafo bajo la tela de la cámara")
def _(d):
    return P(EST, [BG("bg_estudio_1800"), PZ("camara_fuelle", 540, S_E, 1150, keys=[{"t": 0, "x": 500}, {"t": d, "x": 580, "ease": "suave"}])],
             cam(1.05, 1.1, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "INGLATERRA", "#ffffff", "#2a5ae8e6", 100, y=600)], sfx=[(0.1, "roce", -20)])


@v.plano(103, "pedían decir prunes, ciruelas en inglés: la ciruela cae y rebota")
def _(d):
    return P(GAL, [BG("bg_galeria"), OB("ciruela", 540, 1050, 600, z=0.6, keys=cae(0.0, 0.45, 600, 1050))],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.1, d - 0.05, "«PRUNES»", "#ffffff", "#7a2a8ae6", 130, y=600)],
             sfx=[(0.45, "pop", -16)])


@v.plano(108, "para que la boca quedara pequeña: la señora del retrato con la boca fruncida")
def _(d):
    return P(EST, [BG("bg_estudio_1800")] + retrato("prunes", 540, 1000, 860, keys=aparece(0.0)), cam(1.15, 1.45, (540, 900), (540, 960)), "corte",
             hud=[cap(0.0, d - 0.05, "BOCA PEQUEÑA", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(114, "lo cambió la foto para todos: aparece una cámara de cajón sencilla con destello")
def _(d):
    return P(CLARO, [BG("bg_cocina"), OB("camara_caja", 540, 1050, 720, z=0.6, keys=aparece(0.0)),
                     OB("destello", 380, 900, 420, z=0.7, keys=[{"t": 0, "op": 0}, {"t": 0.4, "op": 0}, {"t": 0.5, "op": 1}, {"t": 0.9, "op": 0}])],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "PARA TODOS", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.5, "ding", -16)])


@v.plano(120, "en mil ochocientos ochenta y ocho llegaron las cámaras sencillas: muchas cámaras que llegan")
def _(d):
    els = [BG("bg_cocina")]
    for i, x in enumerate((240, 540, 840)):
        els.append(OB("camara_caja", x, 1150, 300, z=0.6 + i * 0.01, keys=lanza(0.05 + i * 0.12, 0.45 + i * 0.12, (x, 1700), (x, 1150))))
    return P(CLARO, els, cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[contador(0.05, d - 0.05, 1839, 1888, max(0.6, d * 0.6), miles=False, tam=130, color="#141414", capsula="#ffffffe6", y=600)],
             sfx=[(0.05 + 0.12 * i, "pop", -20) for i in range(3)])


@v.plano(130, "y la foto se vendió como diversión, para guardar momentos felices: fotos sonrientes")
def _(d):
    els = [BG("bg_cocina")] + retrato("hoy_rie", 330, 1000, 520, marco="marco_foto", fondo="fondo_foto", keys=[{"t": 0, "rot": -6}] + aparece(0.0))
    els += retrato("hoy2_rie", 760, 1080, 520, marco="marco_foto", fondo="fondo_foto", z=0.6, keys=[{"t": 0, "rot": 5}] + aparece(min(0.6, d * 0.3)))
    return P(CLARO, els, cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "FELICES", "#141414", "#5dff8ae6", 120, y=600)],
             sfx=[(0.0, "pop", -18), (min(0.6, d * 0.3), "pop", -18)])


@v.plano(141, "¿y tú, sonríes en las fotos? (bucle): el retrato antiguo sonríe y vuelve a ponerse serio")
def _(d):
    k = balancea(2.5, 1.4, d)
    return P(EST, [BG("bg_estudio_1800")] + retrato("sep_h_sonrie", 540, 1000, 820, keys=k, persona2="sep_h_serio", t2=max(0.5, d * 0.7)),
             cam(1.0, 1.04, (540, 1000)), "corte", sfx=[(0.05, "pop", -18)])


def micro(fondo, els, txt=None, col="#ffffff", cap_f="#c0392be6", sfx="pop", foco=(540, 1000)):
    def fn(d):
        return P(fondo, els(d), cam(1.2, 1.35, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 120, y=600)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(33, "micro: un cuarto de hora")(micro(EST, lambda d: [BG("bg_estudio_1800"), OB("reloj_arena_a", 540, 1050, 700)], "15 MIN", "#141414", "#ffd23fe6", "tic"))
v.plano(42, "micro: los ojos del señor, quietos")(micro(EST, lambda d: [BG("bg_estudio_1800")] + retrato("sep_h_serio", 540, 1100, 1300), foco=(540, 880)))
v.plano(55, "micro: el objetivo de la cámara")(micro(EST, lambda d: [BG("bg_estudio_1800"), OB("camara_fuelle_sin", 700, 1000, 1500)], sfx="tic", foco=(300, 900)))
v.plano(86, "micro: nadie")(micro(GAL, lambda d: [BG("bg_galeria")] + retrato("sep_m_seria", 540, 1100, 1300), foco=(540, 950)))
v.plano(125, "micro: 1888")(micro(CLARO, lambda d: [BG("bg_cocina"), OB("camara_caja", 540, 1050, 900)], "1888", "#141414", "#ffd23fe6", "impacto"))
v.plano(138, "micro: la foto sonriente de cerca")(micro(CLARO, lambda d: [BG("bg_cocina")] + retrato("hoy_rie", 540, 1050, 1000, marco="marco_foto", fondo="fondo_foto"), foco=(540, 950)))

v.plano(25, "micro: 1839")(micro(EST, lambda d: [BG("bg_estudio_1800"), OB("camara_fuelle", 640, 1000, 1400)], "1839", "#141414", "#ffffffe6", "tic", foco=(380, 900)))
v.plano(48, "micro: la boca seria")(micro(EST, lambda d: [BG("bg_estudio_1800")] + retrato("sep_h_serio", 540, 900, 1500), foco=(540, 1000)))
v.plano(62, "micro: seria")(micro(GAL, lambda d: [BG("bg_galeria")] + retrato("sep_m_seria", 540, 1100, 1400), "SERIA", foco=(540, 950)))
v.plano(101, "micro: el objetivo de latón")(micro(EST, lambda d: [BG("bg_estudio_1800"), OB("camara_fuelle", 760, 1000, 1700)], sfx="tic", foco=(280, 900)))
v.plano(113, "micro: la boca fruncida")(micro(EST, lambda d: [BG("bg_estudio_1800")] + retrato("prunes", 540, 850, 1600), foco=(540, 1000)))

v.construir("2026-11-29-tarde-01-sonreir-fotos", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1291, "db": -13},
            claves=["sonreía", "fotos", "serios", "tiempo", "cuarto", "hora", "estatua", "sonrisa", "segundos", "seria", "pintura", "cuadro",
                    "dientes", "prunes", "ciruelas", "boca", "todos", "ochenta", "diversión", "felices"],
            ep_extra={"sfx_bajo_voz": True})
