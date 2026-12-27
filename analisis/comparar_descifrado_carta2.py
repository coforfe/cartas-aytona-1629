"""Comprobación añadida, SIN predicción sellada (se pensó después de ver que existía el descifrado de la época):
¿cuánto se parece la lectura de la carta 2 con la clave K6A al descifrado de la época que la sigue en el manuscrito?
Parecido = proporción de letras emparejadas (difflib) entre las dos cadenas de letras, sin espacios; frente a 200 claves barajadas.
Uso: python3 -I analisis/comparar_descifrado_carta2.py ."""
import difflib, json, random, sys
from pathlib import Path
sys.argv = [sys.argv[0], sys.argv[1], "importado"]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import prueba_k6a as p
R = Path(sys.argv[1]).resolve()
def letras(tok, k): return "".join(k.get(t, "") if p.medible(t) else "" for t in tok)
txt = [l for l in (R / "resultados/descifrado_epoca_carta2.txt").read_text(encoding="utf-8").splitlines() if l and not l.startswith(("#", "="))][0]
ref = p.norm(txt.split("en llegando el caso")[0] + "en llegando el caso")
k = p.clave(); tok = p.leer(2); rng = random.Random(p.SEED + 7)
def par(s): return difflib.SequenceMatcher(None, s, ref, autojunk=False).ratio()
real = par(letras(tok, k))
usados = sorted({t for t in tok if p.medible(t) and t in k}); vals = [k[t] for t in usados]; bar = []
for _ in range(200):
    v = vals[:]; rng.shuffle(v); kk = dict(k); kk.update(zip(usados, v)); bar.append(par(letras(tok, kk)))
bar.sort()
res = {"parecido_clave_K6A": round(real, 3), "barajadas_max": round(bar[-1], 3), "barajadas_mediana": round(bar[100], 3), "letras_descifrado": len(ref), "letras_lectura": len(letras(tok, k))}
(R / "resultados/prueba2_carta2_descifrado_epoca.json").write_text(json.dumps(res, ensure_ascii=False, indent=1)); print(res)
