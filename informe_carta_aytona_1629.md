# Cartas de Felipe IV al marqués de Aytona (Madrid, 26 de julio de 1629)

Biblioteca Nacional de España, Mss/2361, ff. 378r-379r (carta 1) y 384r-v (carta 2), imágenes 389, 390, 395 y 396 (CC BY 4.0). Copias de la época.

## Estado (2026-12-27)

- **Las dos cartas se leen con la clave K6A de la «cifra A» de Felipe IV** (1627-1632), reconstruida por Brice Dudout en Cyphersolver (`targets/santacruz1630`, MIT), aplicada **sin cambios**. La clave no es nuestra: lo nuestro es la transcripción y la comprobación.
- Comprobado en la carta 1 y en la carta 2, que estaba apartada y se copió después de sellar la predicción. En la carta 2, además, la lectura coincide con el descifrado de la época que la acompaña.
- Falta: una lectura de edición de la carta 1 (unos 22 grupos sin valor y los signos raros), y la revisión por una persona experta.

## Las cartas

- **Carta 1** (ff. 378r-379r). Empieza en claro y sigue en cifra durante unos 36 renglones (474 grupos). Trata de la paz con Francia y de una liga con el Emperador. Hay un poco de claro al final, fechado «De Madrid a 26 de julio de 1629». No lleva descifrado de la época.
- **Carta 2** (f. 384r). Encabezado: «Copia de carta de Su Magestad para el Marqués de Aytona… con una carta para el Emperador de gracias por el socorro de Bolduque». Lleva 18 renglones de cifra (248 grupos). Al margen pone «Descifrado», y debajo y en el vuelto va el descifrado de la época. Sigue la carta al Emperador, en claro.

## Pruebas

### Prueba 1 · ¿Se puede sacar la tabla de filas de la carta 1 sola? (2026-12-27)

- **Scripts:** `analisis/prueba_filas.py` (adaptado de la carta de 1624, sin cambiar el método), `buscador_filas.py`, `buscador_amplio.py`, `cifra_comun.py`, `carta.py`.
- **Semilla:** 20330101.
- **Orden:** `python3 -I analisis/prueba_filas.py . calibrar a`.
- **Resultados:** `resultados/prueba_filas_calibrar_a.json`.
- **Predicción sellada:** no se llegó a sellar, porque falló la calibración.

**Antes de mirar.** Antes de buscar la tabla en la carta se mira si el buscador la encuentra en castellano de la época cifrado igual y del mismo tamaño (474 grupos, 14 filas).

**Resultado.** No la encuentra. Solo ve las filas en el 8 % de los controles (ventaja mediana 0,068) y acierta el 45 % de los valores de fila. **No se hizo en la carta:** con este método harían falta varias cartas más.

**Límite.** Es una calibración, no una prueba en la carta.

### Prueba 2 · ¿Lee la clave K6A estas cartas? (2026-12-27)

- **Scripts:** `analisis/prueba_k6a.py`, y además `analisis/comparar_descifrado_carta2.py`.
- **Semilla:** 20330102.
- **Orden:** `python3 -I analisis/prueba_k6a.py . calibrar`, luego `… comprobar 1`, luego `… comprobar 2`.
- **Resultados:** `resultados/prueba2_calibracion.json`, `prueba2_carta1.json`, `prueba2_carta2.json`, `prueba2_carta2_descifrado_epoca.json`.
- **Predicción sellada:** `resultados/prueba2_prediccion.json` (commit 0794e56, antes de mirar la carta 1 y antes de copiar la carta 2).

**Antes de mirar.**
- La clave se bajó de Cyphersolver con permiso de la persona usuaria (`datos/raw/cyphersolver_santacruz1630/`, con SHA-256 en `datos/PROCEDENCIA.md`).
- Solo se miden los números y los grupos de letras en minúscula, porque los nombres de los signos raros son nuestros.
- **M1** es la parte de esos grupos que tiene valor en la clave. **M2** es la nota media por letra del texto que sale, con trigramas del *Quijote*.
- Se compara con 200 claves que tienen los mismos valores repartidos al azar.
- **Regla:**
  - superada si M1 ≥ 0,60 y M2 supera a la mejor barajada;
  - refutada si M1 < 0,40 o M2 no supera la mediana de las barajadas.
- **La refutaría** que la carta 1 no pasara, o que pasara la 1 y no la 2.
- **Límite conocido antes de sellar:** por la página web de Cyphersolver ya se sabían unos diez valores. Entre ellos, 128 = Emperador.

Calibración (cinco controles de cada tipo):

| Control | Nota M2 | Mejor barajada | Mediana barajada | ¿Pasa la regla? |
|:---:|:---:|:---:|:---:|:---:|
| Positivo (castellano cifrado con K6A) | -1,99 a -2,78 | -2,47 a -2,87 | -2,74 a -3,12 | 5 de 5 |
| Negativo (grupos al azar) | -2,55 a -2,63 | -2,45 a -2,49 | -2,56 a -2,58 | 0 de 5 |

**Resultado.** Superada en las dos cartas.

| Carta | Grupos medidos | M1 cobertura | M2 nota | Mejor barajada | Mediana barajada | Veredicto |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | 432 | 0,894 | -2,209 | -2,327 | -2,562 | superada |
| 2 (apartada) | 218 | 0,936 | -2,069 | -2,180 | -2,436 | superada |

**Comprobación añadida, sin sellar** (se pensó después, al ver que el descifrado existía). El descifrado de la época se copió después de medir la carta 2. Se compararon sus letras con las de la lectura con K6A:

| Comparación | Parecido de letras (difflib) |
|:---|:---:|
| Lectura con K6A | 0,813 |
| Mejor de 200 claves barajadas | 0,329 |
| Mediana de las barajadas | 0,197 |

**Límite.**
- Un solo lector ha transcrito las dos cartas.
- Quedan sin valor en K6A unos 22 grupos de la carta 1 y 10 de la carta 2. En parte son lecturas dudosas nuestras (bra, bre, ti, o…) y en parte grupos que la clave no tiene.
- Los signos raros no se han medido.
- La clave es de Cyphersolver. Nosotros la hemos aplicado sin cambios y hemos comprobado que lee estas dos cartas de 1629, anteriores a la mayoría de las que sirvieron para reconstruirla (1629-1632).

## Lo que dicen las cartas (lectura provisional, mecánica, con K6A sin tocar)

**Carta 2.** Coincide con el descifrado de la época: «El Emperador ha embiado gente de guerra para el socorro de Bolduque y que tambien embiava otra el Duque de Fritland…». El rey escribe al Emperador para darle las gracias. Le pide que, si «mi tía» (la infanta Isabel Clara Eugenia) necesita más gente, se la mande. Encarga a Aytona que entregue la carta y que no pierda tiempo en pedir más gente cuando llegue el caso. Texto completo en `resultados/descifrado_epoca_carta2.txt`.

**Carta 1** (inferido; lectura mecánica en `resultados/prueba2_carta1.json`, campo `lectura`):
- trata de Francia y de Italia, y de si el Emperador puede acudir «con exército»;
- sobre el **Palatinado**, que se insista siempre en él;
- sobre una **liga defensiva y ofensiva** con el Imperio y Alemania contra los enemigos, y que así se consiga la utilidad del Palatinado aunque no se especifique;
- sobre que, entregando el Palatinado, se queda ganando;
- acaba pidiendo que se haga «a mi manera».

No es todavía una lectura de edición.
