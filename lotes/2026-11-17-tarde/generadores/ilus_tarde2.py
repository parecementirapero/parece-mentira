"""Ilustraciones v2 del lote 2026-11-17-tarde con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26), rehechas el 2026-12-11
para resubir el 02 («Ese Sol ya es pasado»). Orden: biblioteca reciente (`ilus_1203t`, que trae el vídeo largo y los lotes
25-11..03-12) → piezas antiguas del lote (`ilus_tarde`, por si falta alguna) → piezas redibujadas, con el mismo nombre y
lienzo (`ilus_tarde_v0N.py` que haya en la carpeta).
Uso: python3 -B ilus_tarde2.py DIR_SVG"""
import glob, importlib.util, os, sys

sys.dont_write_bytecode = True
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
    _mod(os.path.join(AQUI, "ilus_tarde.py"), "ilus_tarde").generar(dirsvg)
    for ruta in sorted(glob.glob(os.path.join(AQUI, "ilus_tarde_v0[0-9].py"))):
        n = os.path.basename(ruta)[:-3]
        _mod(ruta, n).generar(dirsvg)
    return dirsvg


if __name__ == "__main__":
    generar(sys.argv[1])
    print("SVG en", sys.argv[1])
