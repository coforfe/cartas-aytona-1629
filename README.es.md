# Dos cartas de Felipe IV al marqués de Aytona, 1629: un estudio reproducible

[English](README.md) · **Español**

**Parte de la serie [Cartas en clave, 1524-1687](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md).**

> **Estado:**
> - **La clave K6A de la «cifra A» de Felipe IV, reconstruida en [Cyphersolver](https://github.com/dbourdeau/cyphersolver), lee las dos cartas sin cambios.**
> - **Carta 1:** no tiene descifrado de la época y no hemos encontrado ninguna lectura anterior. Se leen con seguridad razonable unos dos tercios de la cifra.
> - **Carta 2:** se lee entera, y coincide con el descifrado de la época que la acompaña.
> - **Falta** que lo revise una persona experta.

**Ir a:** [Qué dicen](#qué-dicen-las-cartas-en-español-y-en-inglés) · [La clave y el sistema](#la-clave-y-el-sistema-de-cifrado) · [Cambios recientes](#cambios-recientes-y-conclusiones) · [Pruebas](#todas-las-pruebas-en-orden) · [Límites](#límites) · [Cómo reproducirlo](#cómo-reproducirlo)

## Resumen ejecutivo

*Última actualización: 27 de diciembre de 2026.*

El 26 de julio de 1629 Felipe IV escribió dos cartas a su embajador, el marqués de Aytona. Las dos se conservan en copias de la época en la Biblioteca Nacional de España, Mss/2361, ff. 378r-379r y 384r-v, y están en parte en cifra.

Este es un estudio histórico y lingüístico. «Cifra», «clave» y «descifrar» se refieren solo a estos textos del siglo XVII.

![El f. 378r: dos renglones en claro que acaban en «del estado de Milán para aquellas materias», y debajo ocho renglones de cifra con números y sílabas como «fan», «pon», «xer» y «ven 128»](docs/img/carta1_f378r.jpg)

*Carta 1, f. 378r. Acaba el texto en claro y empieza la cifra. Foto: Biblioteca Nacional de España, Mss/2361, CC BY 4.0; recortada.*

### Lo que sabemos

- **La clave es de Cyphersolver, no nuestra.** Es la K6A de Brice Dudout, sacada de catorce cartas de Felipe IV al marqués de Santa Cruz (1629-1632). Aquí solo se ha probado en estas dos cartas, que no se usaron para hacerla.
- **Prueba 2.** Antes de copiar la carta 2 sellamos lo que tenía que salir. Lo que salió:
  - la clave da valor al 89 % de los grupos de la carta 1 y al 94 % de la carta 2;
  - en las dos, el texto se parece más al castellano que con cualquiera de 200 claves barajadas.
- **El descifrado de la época de la carta 2** coincide con nuestra lectura en el 81 % de las letras (85 % con las decisiones de edición). La mejor clave barajada llega al 33 %.
- **No basta con nuestro método de siempre.** Con una sola carta de 474 grupos, el buscador de filas que usamos en la carta de 1624 no encuentra la tabla (prueba 1, calibración).

### Lo que no sabemos

- **Un tercio de la cifra de la carta 1.** Algunos grupos no están en la clave, y otros los hemos podido leer mal.
- **Quién es «Bruneau»**, que sale dos veces en la carta 1. La lectura es inferida, y no hemos comprobado quién era.
- **Cuánto falla la transcripción.** La hizo un solo lector, un modelo de Claude.

<!-- contexto -->
<!-- /contexto -->

## Qué dicen las cartas, en español y en inglés

Lectura comentada completa: [en español](lectura_carta_aytona_1629.md) · [in English](lectura_carta_aytona_1629.en.md).

### Carta 1 · gracias por la ayuda en Italia, y el Palatinado

- **El claro de antes.** El rey encarga a Aytona que dé las gracias al Emperador, «mi tío», y al rey de Hungría por su ayuda en el socorro de Italia.
- **La cifra** (inferido):
  - es imposible obrar con efecto en Italia si el Emperador no rompe con Francia;
  - sobre el Palatinado inferior, que Aytona insista siempre, «sin daros por despedido», para sacar de él alguna utilidad;
  - lo que propone Bruneau podría bastar, si se consigue una liga perpetua, defensiva y ofensiva, del Imperio;
  - conseguido eso, entregando el Palatinado «se quedará ganando».
- **El claro de después.** Trata de cómo pagar las pensiones de los Electores y príncipes de Alemania. Firma: *De Madrid a 26 de julio de 1629. Yo el Rey. Don Juan de Billela.*

Trozos que se leen con seguridad razonable:

> «a la diversión de Francia, me ha parecido deciros que [es] imposible que se obre en Italia con efecto» · «si el Emperador no rompe con ejército» · «del Palatinado inferior … será bien que insistáis siempre» · «sin daros por despedido, por lo que importa que del Palatinado se saque alguna utilidad» · «si se sacase una liga defensiva y ofensiva del Imperio» · «lo que se debe desear es … la unión con el Imperio» · «entregando el Palatinado se quedará ganando»

*In English.* The king asks Aytona to thank the Emperor and the King of Hungary for their help in Italy. The cipher (inferred) says three things:
- nothing can be achieved in Italy unless the Emperor breaks with France;
- Aytona must always press for some advantage from the Lower Palatinate;
- a perpetual offensive and defensive league with the Empire would make giving up the Palatinate worthwhile.

About two thirds of the cipher reads with reasonable confidence.

### Carta 2 · gracias al Emperador por el socorro de Bolduque

![Arriba, dos renglones de cifra tras «he sabido que»: «ven 128 D 11 …», «188 tra 194 sal 11 ven nun tra …»; debajo, tras una raya roja, el descifrado de la época: «El Emperador ha embiado gente de guerra para el socorro de Bolduque»](docs/img/carta2_cifra_y_claro.jpg)

*Carta 2, f. 384r. Arriba, el principio de la cifra; debajo, el principio del descifrado de la época, que va en la misma hoja. Foto: Biblioteca Nacional de España, Mss/2361, CC BY 4.0; recortada y montada.*

El descifrado de la época dice:
- el Emperador había enviado gente de guerra para el socorro de Bolduque (Bois-le-Duc), y Wallenstein, «el duque de Fritland», también;
- el rey le escribe para darle las gracias, y le pide que, si «mi tía» (la infanta Isabel Clara Eugenia) necesita más gente, se la mande;
- Aytona debe entregar la carta y no perder tiempo «en llegando el caso».

La clave K6A, sin cambios, reproduce ese descifrado. La cifra dice además una frase que el descifrado resume.

*In English.* Letter 2 thanks the Emperor for sending troops to relieve Bois-le-Duc, besieged by the Dutch. Wallenstein had sent troops too. The king asks the Emperor to send the Infanta Isabella more troops if she needs them. The K6A key, unchanged, reproduces the period decipherment.

<!-- clave -->
## La clave y el sistema de cifrado

**Origen.** Es la clave K6A de Cyphersolver, [`targets/santacruz1630`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/santacruz1630), de Brice Dudout, con licencia MIT. Se usa sin cambios, en la versión del commit 55ad7a9: `key_K6A.tsv` y sus dos archivos de añadidos.

**El sistema** es la «cifra A» de Felipe IV (1627-1632), un silabario con homófonos y un nomenclátor:
- **Números del 1 al 99** para letras y sílabas: 9 = n, 65 = la, 97 = pa.
- **Números del 100 al 260** para palabras enteras: 128 = Emperador, 222 = Italia, 194 = guerra, 188 = gente.
- **Grupos de letras** que valen otra sílaba, con la vocal casi siempre cambiada: fan = que, pon = co, far = da, ven = el.
- **Signos sueltos** para letras, palabras y nulos: Δ = g, V = muy, S = carta, P = caso.

**Los grupos más frecuentes en estas dos cartas** (valor de K6A):

| Grupo | Valor | Grupo | Valor | Grupo | Valor |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 9 | n | fan | que | v | s |
| 4 | a | 65 | la | for | do |
| 11 | a | ed | se | ven | el |
| id | si | 40 | i | pon | co |
| 18 | o | 72 | re | far | da |
| fer | de | xer | me | tra | de |
| 77 | es | ho | to | 68 | lo |
| 128 | Emperador | 188 | gente | 222 | Italia |

**Nuestras decisiones de edición** (no forman parte de la prueba; el detalle está en [`analisis/edicion_k6a.py`](analisis/edicion_k6a.py)):

| Lo que copiamos | Lo que creemos que es | Motivo |
|:---:|:---:|:---|
| t cruzada | T = r | carta 2: «acudir», «encargo» |
| R con s | en | carta 2: «pidiendo», «en razón», «en que» |
| bra, bre, gan | tra, tre, pan | t, b y g, p se confunden en esta mano |
| circulito | 0 = d | «sin daros por despedido», «del Palatinado» |
| theta | p | «la proposición», «lo que propone» |
<!-- /clave -->

## Cambios recientes y conclusiones

### La clave K6A lee las dos cartas de 1629 · 27 de diciembre de 2026

![Arriba, la cifra de la carta 2; debajo, tras una raya roja, el principio del descifrado de la época](docs/img/carta2_cifra_y_claro.jpg)

*Carta 2, f. 384r: la cifra y su descifrado de la época. Foto: Biblioteca Nacional de España, Mss/2361, CC BY 4.0; recortada y montada.*

- **La misma clave, sin cambios, lee las dos cartas.** Son de julio de 1629, de las más tempranas de la «cifra A».
- **La carta 2 era la parte apartada.** Se copió después de sellar la predicción, y la clave pasó también allí.
- **El descifrado de la época lo confirma**, y da peso a la lectura de la carta 1, que no tiene descifrado.

## Todas las pruebas, en orden

| Prueba | Pregunta | Resultado | Medida | Umbral |
|:---:|:---|:---:|:---:|:---:|
| 1 | ¿Se puede sacar la tabla de filas de la carta 1 sola? | No se hizo (calibración insuficiente) | se ve en el 8 % de los controles | — |
| 2 | ¿Lee la clave K6A las dos cartas? | Superada | cobertura 0,89 y 0,94; nota sobre la mejor barajada | cobertura ≥ 0,60 y nota > mejor barajada |

Detalle, predicciones selladas y límites en [`informe_carta_aytona_1629.md`](informe_carta_aytona_1629.md).

## Límites

- **Un solo lector.** La transcripción la hizo un solo lector, un modelo de Claude, sobre las imágenes del PDF de la BNE.
- **Lo leído por el sentido.** En la carta 1, algunos signos y palabras están puestos por el sentido. Va marcado en la [lectura comentada](lectura_carta_aytona_1629.md).
- **La comparación con el descifrado de la época no estaba sellada.** No sabíamos que existía hasta ver la hoja.
- **Búsqueda de lecturas anteriores.** No hemos encontrado ninguna de la carta 1, sin agotar la búsqueda.

## Cómo reproducirlo

Los programas solo leen las transcripciones de estas cartas y el texto del *Quijote*. Las fotos y la clave no van en el repositorio: se descargan de la BNE y de Cyphersolver, como explica [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/prueba_k6a.py . comprobar 1
python3 -I analisis/prueba_k6a.py . comprobar 2
python3 -I analisis/comparar_descifrado_carta2.py .
python3 -I analisis/edicion_k6a.py .
```

## Licencia y créditos

- **Fotos:** Biblioteca Nacional de España, Mss/2361, CC BY 4.0.
- **Clave:** Brice Dudout, Cyphersolver, `targets/santacruz1630`, MIT.
- **Este trabajo:** el código va con licencia MIT ([LICENSE](LICENSE)); textos, figuras y resultados, con CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
