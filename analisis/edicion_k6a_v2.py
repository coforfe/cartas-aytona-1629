"""Edición v2 de la carta 1, NO prueba: igual que analisis/edicion_k6a.py, sobre la transcripción v2 de la carta 1
(resultados/transcripcion_v2_carta1.txt) y con un signo más: ʒ = r (v07, «inferior será bien»). Escribe resultados/edicion_k6a_v2_carta1.txt.
Uso: python3 -I analisis/edicion_k6a_v2.py ."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
raiz = sys.argv[1]
import edicion_k6a as e
e.SIGNOS["ʒ"] = "r"
R = Path(raiz).resolve(); k = e.clave(); filas = []
for l in (R / "resultados/transcripcion_v2_carta1.txt").read_text(encoding="utf-8").splitlines():
    if not l.strip() or l.startswith("#"): continue
    n, *t = l.split(); t = [x.rstrip("?") for x in t]
    filas.append((n, " ".join(l.split()[1:]), " ".join(k[x] if x in k and k[x] else ("·" if x in k else f"‹{x}›") for x in t)))
(R / "resultados/edicion_k6a_v2_carta1.txt").write_text("# Clave K6A + decisiones de analisis/edicion_k6a_v2.py. ‹x› = sin valor; · = nulo.\n" + "\n".join("\t".join(x) for x in filas) + "\n", encoding="utf-8")
sin = sum(x[2].count("‹") for x in filas); print("grupos sin valor:", sin)
for x in filas:
    if x[0] in ("v02", "v04", "v05", "v06", "v07"): print(x[0], x[2])
