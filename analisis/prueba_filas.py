"""Prueba 1 (Aytona): ¿van por filas las sílabas escritas de la carta 1 de 1629? Adaptado de CartaLondres1624/analisis/prueba_filas.py, sin cambiar el método.
Uso: python3 -I analisis/prueba_filas.py . calibrar a|b | comprobar
Fila = mismas letras alrededor de la vocal (san, sen, sin, son, sun). a) conserva la vocal; b) vocales en otro orden, igual en todas las filas.
Ventaja = mejor nota de 12 búsquedas con las filas menos la mejor de 12 con los mismos signos barajados entre filas."""
import sys, json, hashlib
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import buscador_amplio as ba, buscador_filas as bf, cifra_comun as cc, carta
SEED, N, UMBRAL = 20330101, 12, 0.20
ROOT = Path(sys.argv[1]); RES = ROOT / "resultados"
CASOS = {"a": (False, 60), "b": (True, 100)}
def filas_de(ids):
    fam = {}
    for i, s in enumerate(ids):
        f = carta.fila_vocal(s)
        if f: fam.setdefault(f[0], {})["aeiou".index(f[1])] = i
    fam = {k: v for k, v in sorted(fam.items()) if len(v) > 1}
    return np.array([(i, n, v) for n, (k, d) in enumerate(fam.items()) for v, i in sorted(d.items())]), list(fam)
def poner(valores, forma, rng, orden):
    libres, out = {}, []
    for s in rng.permutation(len(valores)):
        u = valores[s]
        if len(u) == 2 and u[0] in ba.CON and u[1] in ba.VOC: libres.setdefault(u[0], {}).setdefault(ba.VOC.index(u[1]), []).append(int(s))
    for f in sorted(range(forma[:, 1].max() + 1), key=lambda f: (-(forma[:, 1] == f).sum(), f)):
        q = forma[forma[:, 1] == f, 2]; L = sorted(libres)
        c = max((L[i] for i in rng.permutation(len(L))), key=lambda c: sum(bool(libres[c].get(orden[v])) for v in q))
        out += [(libres[c][orden[v]].pop(), f, v) for v in q if libres[c].get(orden[v])]
    nf = {f: i for i, f in enumerate(sorted({o[1] for o in out}))}
    return np.array([(s, nf[f], v) for s, f, v in out])
def medir(x, rep, M, caso, semilla, rng, b):
    reps = [rep] * N + [bf.barajar(rep, rng) for _ in range(N * b)]
    nota, val, fil, pi = bf.buscar(x, M, [semilla + a for a in range(len(reps))], reps, CASOS[caso][0], CASOS[caso][1])
    o = np.argsort(-nota[:N], kind="stable")
    return nota[o], [float(nota[N*(j+1):N*(j+2)].max()) for j in range(b)], val[o], fil[o], pi[o]
if __name__ == "__main__":
    S = [s for _, l in carta.lineas(ROOT) for s in l]; ids = sorted(set(S)); forma, nombres = filas_de(ids)
    M = bf.preparar(cc.palabras(ROOT, 2))
    if sys.argv[2] == "calibrar":
        caso, r = sys.argv[3], []
        for i, _, x, verdad, rng in ba.como_la_carta(ROOT, SEED + 500, 12 if caso == "a" else 6, len(S)):
            v = ba.verdadera(x, verdad); rep = poner(v, forma, rng, rng.permutation(5) if CASOS[caso][0] else np.arange(5))
            nota, fal, val, _, _ = medir(x, rep, M, caso, SEED + 1000*i, rng, 2)
            en = np.isin(x, rep[:, 0]); bien = np.array([M["U"][val[0][s]] == v[s] for s in x])
            r.append([en.mean(), nota[0]-fal[0], fal[1]-fal[0], bien[en].mean(), bien[~en].mean()])
        r = np.array(r)
        d = dict(caso=caso, signos=len(S), distintos=len(ids), filas=len(nombres), signos_en_filas=len(forma), parte_carta=round(float(np.isin(cc.a_enteros(S), forma[:, 0]).mean()), 2), parte_control=round(r[:, 0].mean(), 2),
                 se_ve=round(float((r[:, 1] > UMBRAL).mean()), 2), falsas=round(float((r[:, 2] > UMBRAL).mean()), 2), ventaja_mediana=round(float(np.median(r[:, 1])), 3), ventaja_min=round(float(r[:, 1].min()), 3),
                 barajando_max=round(float(r[:, 2].max()), 3), acierto_filas=round(float(np.median(r[:, 3])), 2), acierto_resto=round(float(np.median(r[:, 4])), 2))
        (RES / f"prueba_filas_calibrar_{caso}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1)); print(d)
    else:
        x = cc.a_enteros(S)
        for c, caso in enumerate(CASOS):
            p = RES / f"prueba_filas_{caso}.json"; assert not p.exists()
            nota, fal, val, fil, pi = medir(x, forma, M, caso, SEED + 1000*c, np.random.default_rng([SEED, c]), 3)
            ops = [o + "V" for o in bf.OPCIONES] + ["V" + d for d in bf.DETRAS]
            d = dict(notas=[round(float(n), 3) for n in nota], barajando=[round(f, 3) for f in fal], ventaja=round(float(nota[0]-max(fal)), 3), vocales=[["aeiou"[j] for j in q] for q in pi[:3].tolist()],
                     filas={n: [ops[fil[a][k]] for a in range(6)] for k, n in enumerate(nombres)}, tabla={s: [M["U"][val[a][i]] for a in range(4)] for i, s in enumerate(ids)})
            p.write_text(json.dumps(d, ensure_ascii=False, indent=1)); print(caso, {k: v for k, v in d.items() if k != "tabla"})
