"""Salida literal de la clave K6A (sin cambios), renglón a renglón, para las dos cartas.
[x] = grupo sin valor en la clave; <x> = signo nuestro que no se mide (su nombre no tiene por qué coincidir con el de Cyphersolver).
Uso: python3 -I analisis/lectura_k6a.py .   -> resultados/lectura_k6a_carta1.txt y _carta2.txt"""
import sys
from pathlib import Path
sys.argv = [sys.argv[0], sys.argv[1], "importado"]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import prueba_k6a as p
R = Path(sys.argv[1]).resolve(); k = p.clave()
for c in ("1", "2"):
    out = ["# Salida literal de la clave K6A (Cyphersolver, targets/santacruz1630, sin cambios). Renglón | cifra | salida. [x] sin valor; <x> signo no medido."]
    for l in (R / f"resultados/transcripcion_v1_carta{c}.txt").read_text(encoding="utf-8").splitlines():
        if not l.strip() or l.startswith("#"): continue
        n, *t = l.split(); t = [x.rstrip("?") for x in t]
        s = " ".join((k.get(x) or "∅") if p.medible(x) and x in k else (f"[{x}]" if p.medible(x) else f"<{x}>") for x in t)
        out.append(f"{n}\t{' '.join(l.split()[1:])}\t{s}")
    (R / f"resultados/lectura_k6a_carta{c}.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
