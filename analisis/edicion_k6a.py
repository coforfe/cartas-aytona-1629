"""Edición, NO prueba: la clave K6A sin cambios más unas pocas decisiones nuestras de lectura, tomadas después de la prueba 2
(la reserva ya está gastada). Cada decisión lleva su motivo. Escribe resultados/edicion_k6a_carta1.txt y _carta2.txt
y mide otra vez el parecido con el descifrado de la época de la carta 2 (solo descriptivo).
Uso: python3 -I analisis/edicion_k6a.py ."""
import difflib, sys
from pathlib import Path
sys.argv = [sys.argv[0], sys.argv[1], "importado"]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import prueba_k6a as p
R = Path(sys.argv[1]).resolve()
# grupo como lo copiamos -> grupo de K6A que creemos que es (letra mal leída por nosotros)
MAL_LEIDO = {"bra": "tra",   # t y b se confunden en esta mano; «tra» = de da «diversión de Francia», «deciros»
             "bre": "tre",   # ídem; «tre» = de
             "gan": "pan",   # g y p; «pan» = ca da «toca», «sacase»
             "nun": "num",   # carta 2: «el socorro de Bolduque» en el descifrado de la época
             "var": "van",   # carta 2: «al Emperador»
             "je": "Je",     # mayúscula o minúscula: «Je» = pu da «públicos», «puede»
             "o": "0",       # el circulito es el 0 de la clave (= d): «sin daros por despedido», «del Palatinado»
             "ti": "T"}      # la t cruzada es la T de la clave (= r): carta 2 «acudir», «encargo», «dar»
# signos con nombre nuestro: valor por el sentido (inferido), comprobado en la carta 2 cuando se dice
SIGNOS = {"Q": "en",         # carta 2: «pidiendo», «encargo», «en razón», «en que» (cinco veces)
          "D": "",           # K6A D = nulo; carta 2: «ha embiado», «ha hecho»
          "Δ": "g",          # K6A Δ = g; carta 2: «agradecido»
          "V": "mui", "□": "mi", "S": "carta", "E": "nueuo", "P": "caso",   # como K6A; carta 2 lo confirma
          "F": "r",          # carta 1: «diversión», «no rompe», «contentar»
          "Z": "m",          # carta 1: «rompe», «importa»
          "X": "f",          # carta 1: «ofrecerse»; carta 2: «Fritland»
          "Ja": "po",        # K6A Ja = po: «proposición», «propone», «podría»
          "T": "p"}          # nuestra theta (no es la T de K6A): «la proposición», «lo que propone»
NO_MEDIR = {"R"}             # nuestra R no es la R de K6A (= camino): se deja sin valor
def clave():
    k = p.clave(); k.update({a: k[b] for a, b in MAL_LEIDO.items()}); k.update(SIGNOS)
    for x in NO_MEDIR: k.pop(x, None)
    return k
def leer(c):
    k = clave(); filas = []
    for l in (R / f"resultados/transcripcion_v1_carta{c}.txt").read_text(encoding="utf-8").splitlines():
        if not l.strip() or l.startswith("#"): continue
        n, *t = l.split(); t = [x.rstrip("?") for x in t]
        filas.append((n, " ".join(l.split()[1:]), " ".join(k[x] if x in k and k[x] else ("·" if x in k else f"‹{x}›") for x in t)))
    return filas
if __name__ == "__main__":
    for c in ("1", "2"):
        f = leer(c)
        (R / f"resultados/edicion_k6a_carta{c}.txt").write_text("# Clave K6A + decisiones de edición de analisis/edicion_k6a.py. ‹x› = sin valor; · = nulo.\n" + "\n".join("\t".join(x) for x in f) + "\n", encoding="utf-8")
    txt = [l for l in (R / "resultados/descifrado_epoca_carta2.txt").read_text(encoding="utf-8").splitlines() if l and not l.startswith(("#", "="))][0]
    ref = p.norm(txt.split("en llegando el caso")[0] + "en llegando el caso")
    s = p.norm("".join(x[2].replace("‹", "").replace("›", "").replace("·", "") for x in leer("2")))
    print("parecido con el descifrado de la época (carta 2), con la edición:", round(difflib.SequenceMatcher(None, s, ref, autojunk=False).ratio(), 3))
