"""Ilustraciones v2 del lote 2026-11-20-manana con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26), rehechas el 2026-12-09
a petición de Jorge. Orden: biblioteca reciente (`ilus_1203t`, que trae el vídeo largo y los lotes 25-11..03-12) → piezas
antiguas del lote (`ilus_1120m`, por si falta alguna) → piezas redibujadas, con el mismo nombre y lienzo (`ilus_1120m_v01..03`).
Uso: python3 ilus_1120m2.py DIR_SVG"""
import importlib.util, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
sys.path.insert(0, AQUI)
sys.path.insert(0, RAIZ)


def _mod(ruta, nombre):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def generar(dirsvg):
    os.makedirs(dirsvg, exist_ok=True)
    _mod(os.path.join(RAIZ, "lotes", "2026-12-03-tarde", "generadores", "ilus_1203t.py"), "ilus_1203t").generar(dirsvg)
    _mod(os.path.join(AQUI, "ilus_1120m.py"), "ilus_1120m").generar(dirsvg)
    for n in ("01", "02", "03"):
        _mod(os.path.join(AQUI, f"ilus_1120m_v{n}.py"), f"ilus_1120m_v{n}").generar(dirsvg)
    return dirsvg


if __name__ == "__main__":
    generar(sys.argv[1])
    print("SVG en", sys.argv[1])
