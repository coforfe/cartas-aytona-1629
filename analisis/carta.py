"""Lee la transcripción de la carta 1 de Aytona (f. 378r-v). La carta 2 (f. 384r) es la reserva y aún no está transcrita.
Adaptado de CartaLondres1624/analisis/carta.py (misma interfaz: lineas, fila_vocal)."""
import re
from pathlib import Path
def lineas(root, reserva=False, v=1):
    nombre = "transcripcion_v1_carta2.txt" if reserva else f"transcripcion_v{v}_carta1.txt"
    out = []
    for l in (Path(root) / "resultados" / nombre).read_text(encoding="utf-8").splitlines():
        if not l.strip() or l.startswith("#"):
            continue
        k, t = l.split(" ", 1)
        out.append((k, [x.rstrip("?") for x in t.split()]))
    return out
def fila_vocal(s):
    """('f_n', 'a') para «fan»; None si no es una sílaba escrita con letras."""
    m = re.fullmatch(r"([a-zç]*)([aeiou])([a-z]*)", s)
    return None if not m or not (m[1] or m[3]) else (m[1].replace("ç", "c") + "_" + m[3], m[2])
