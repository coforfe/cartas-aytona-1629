"""Prueba 2 (Aytona): ¿lee la clave K6A de la «cifra A» de Felipe IV (Cyphersolver, targets/santacruz1630, MIT; sin cambios)
las cartas de Felipe IV a Aytona de 26 de julio de 1629?
  python3 -I analisis/prueba_k6a.py . calibrar          -> controles; resultados/prueba2_calibracion.json
  python3 -I analisis/prueba_k6a.py . comprobar 1       -> carta 1; resultados/prueba2_carta1.json
  python3 -I analisis/prueba_k6a.py . comprobar 2       -> carta 2 (la reserva); resultados/prueba2_carta2.json
Solo se miden números y grupos de letras en minúscula: los nombres de los signos raros (T, Q, Z…) son nuestros y no tienen por qué
coincidir con los de Cyphersolver.
  M1 cobertura = fracción de esos grupos que tienen valor en la clave (K6A + añadidos);
  M2 nota      = log-probabilidad media por letra del texto que sale, con un modelo de trigramas de letras del Quijote
                 (lo que no tiene valor corta el texto);
  barajadas    = 200 claves con los mismos valores repartidos al azar entre los mismos grupos.
Predicción sellada en resultados/prueba2_prediccion.json antes de mirar la carta 1."""
import json, math, random, re, sys, unicodedata
from collections import Counter
from pathlib import Path
SEED = 20330102
R = Path(sys.argv[1]).resolve(); FASE = sys.argv[2]
K = R / "datos/raw/cyphersolver_santacruz1630"


def norm(w):
    w = unicodedata.normalize("NFD", w.lower()); w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    w = w.replace("ç", "z").replace("v", "u").replace("j", "i").replace("y", "i").replace("h", "")
    return re.sub(r"[^a-zñ]", "", w)


def clave():
    k = {}
    for f, col in (("key_K6A_additions_EM.tsv", 1), ("key_K6A_additions.tsv", 1), ("key_K6A.tsv", 1)):   # la principal manda
        for ln in (K / f).read_text(encoding="utf-8").splitlines():
            if ln.startswith("#") or not ln.strip():
                continue
            c = ln.split("\t")
            v = c[col].split("(")[0].replace("-", "").strip()
            k[c[0]] = "" if v in ("∅", "") else norm(v.split("/")[0])
    return k


def medible(t):
    return bool(re.fullmatch(r"[a-z]+|\d+", t))


def modelo():
    t = (R / "datos/referencia/pg2000_es_quijote.txt").read_text(encoding="utf-8")
    t = norm(t[t.find("En un lugar de la Mancha"):])
    tri, bi = Counter(t[i:i+3] for i in range(len(t)-2)), Counter(t[i:i+2] for i in range(len(t)-1))
    A = 28
    def lp(a, b, c): return math.log((tri[a+b+c] + 0.1) / (bi[a+b] + 0.1 * A))
    return lp, t


def nota(tokens, k, lp):
    s = n = 0; seg = ""
    for t in tokens + [None]:
        v = k.get(t) if t is not None and medible(t) else None
        if v is None:
            for i in range(2, len(seg)):
                s += lp(seg[i-2], seg[i-1], seg[i]); n += 1
            seg = ""
        else:
            seg += v
    return s / n if n else -99.0


def cobertura(tokens, k):
    m = [t for t in tokens if medible(t)]
    return sum(t in k for t in m) / len(m) if m else 0.0


def barajar(tokens, k, lp, rng, veces=200):
    usados = sorted({t for t in tokens if medible(t) and t in k}); vals = [k[t] for t in usados]; out = []
    for _ in range(veces):
        v = vals[:]; rng.shuffle(v); kk = dict(k); kk.update(zip(usados, v)); out.append(nota(tokens, kk, lp))
    return sorted(out)


def leer(n):
    f = R / f"resultados/transcripcion_v1_carta{n}.txt"
    return [x.rstrip("?") for l in f.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#") for x in l.split()[1:]]


def cifrar_control(k, texto, rng, n):
    """Castellano de la época cifrado con la propia clave: en cada sitio, el valor más largo que encaje; un grupo al azar de los que lo dan."""
    inv = {}
    for t, v in sorted(k.items()):
        if v and medible(t): inv.setdefault(v, []).append(t)
    vals = sorted(inv, key=len, reverse=True); out, i = [], 0
    while len(out) < n and i < len(texto):
        for v in vals:
            if texto.startswith(v, i):
                out.append(rng.choice(inv[v])); i += len(v); break
        else:
            out.append("Z"); i += 1        # letra sin grupo: un signo que no se mide
    return out


def main():
    rng = random.Random(SEED); k = clave(); lp, q = modelo()
    if FASE == "calibrar":
        n = len(leer(1)); res = {"semilla": SEED, "grupos_carta1": n, "valores_en_clave": len(k), "positivo": [], "negativo": []}
        for j in range(5):
            ini = rng.randrange(100000, len(q) - 5000)
            pos = cifrar_control(k, q[ini:], rng, n); b = barajar(pos, k, lp, rng)
            res["positivo"].append({"cobertura": round(cobertura(pos, k), 3), "nota": round(nota(pos, k, lp), 3), "barajadas_max": round(b[-1], 3), "barajadas_mediana": round(b[100], 3)})
            neg = [rng.choice(sorted(t for t in k if medible(t))) for _ in range(n)]; b = barajar(neg, k, lp, rng)
            res["negativo"].append({"nota": round(nota(neg, k, lp), 3), "barajadas_max": round(b[-1], 3), "barajadas_mediana": round(b[100], 3)})
        (R / "resultados/prueba2_calibracion.json").write_text(json.dumps(res, ensure_ascii=False, indent=1)); print(json.dumps(res, ensure_ascii=False, indent=1))
    else:
        c = sys.argv[3]; pred = json.loads((R / "resultados/prueba2_prediccion.json").read_text(encoding="utf-8"))
        tok = leer(c); b = barajar(tok, k, lp, rng); m1, m2 = cobertura(tok, k), nota(tok, k, lp)
        res = {"carta": c, "grupos": len(tok), "medibles": sum(map(medible, tok)), "M1_cobertura": round(m1, 3), "M2_nota": round(m2, 3),
               "barajadas_max": round(b[-1], 3), "barajadas_mediana": round(b[100], 3),
               "sin_valor": sorted({t for t in tok if medible(t) and t not in k}),
               "superada": m1 >= pred["M1_minimo"] and m2 > b[-1], "refutada": m1 < pred["M1_refuta"] or m2 <= b[100],
               "lectura": " ".join(k.get(t, f"[{t}]") if medible(t) else f"<{t}>" for t in tok)}
        (R / f"resultados/prueba2_carta{c}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
        print(json.dumps({x: y for x, y in res.items() if x != "lectura"}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
