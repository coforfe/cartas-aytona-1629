# Dos cartas de Felipe IV al marqués de Aytona, 1629: un estudio reproducible

[English](README.md) · **Español**

**Parte de la serie [Cartas en clave, 1524-1690](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md).** Allí están todas las cartas por orden histórico, con [el contexto y los personajes de esta](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md#carta-1629).

> **Estado:**
> - **La clave K6A de la «cifra A» de Felipe IV, reconstruida en [Cyphersolver](https://github.com/dbourdeau/cyphersolver), lee las dos cartas sin cambios.**
> - **Carta 1:** no tiene descifrado de la época y no hemos encontrado ninguna lectura anterior. Se leen con seguridad razonable unos dos tercios de la cifra.
> - **Carta 2:** se lee entera, y coincide con el descifrado de la época que la acompaña.
> - **Falta** que lo revise una persona experta.

**Ir a:** [Contexto y personajes](#contexto-histórico-y-personajes) · [Qué dicen](#qué-dicen-las-cartas-en-español-y-en-inglés) · [La clave y el sistema](#la-clave-y-el-sistema-de-cifrado) · [Cambios recientes](#cambios-recientes-y-conclusiones) · [Pruebas](#todas-las-pruebas-en-orden) · [Límites](#límites) · [Cómo reproducirlo](#cómo-reproducirlo)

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
## Contexto histórico y personajes

**Por qué se escribió.** Era la guerra de los Treinta Años. En 1629 los holandeses sitiaban Bolduque ('s-Hertogenbosch), y el Emperador, aliado de Felipe IV, mandó tropas para socorrerla. En Italia, España luchaba con Francia por la sucesión de Mantua. El Palatinado, conquistado unos años antes, seguía en manos españolas e imperiales.

**Qué preocupaba.** Cómo obligar al Emperador a comprometerse. El rey quería que rompiera con Francia y, a cambio de devolver el Palatinado, una liga perpetua, ofensiva y defensiva, del Imperio con España. Bolduque se rindió en septiembre de 1629.

**Quién es quién**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Retrato_de_Felipe_IV_en_Fraga_durante_la_Guerra_de_Catalu%C3%B1a_(Vel%C3%A1zquez).jpg"><img src="docs/img/retratos/1629_felipe_iv.jpg" width="110" alt="Retrato de Felipe IV"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Felipe_IV_de_Espa%C3%B1a">Felipe IV</a></b><br>escribe</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Francisco_de_Moncada,_Marqu%C3%A9s_de_Aytona,_by_Anthonis_van_Dyck.jpg"><img src="docs/img/retratos/1629_marques_de_aytona.jpg" width="110" alt="Retrato de El marqués de Aytona"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Francisco_de_Moncada_y_Moncada">El marqués de Aytona</a></b><br>recibe</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Isabella_Rubens.jpg"><img src="docs/img/retratos/1629_isabel_clara_eugenia.jpg" width="110" alt="Retrato de Isabel Clara Eugenia"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Isabel_Clara_Eugenia_de_Austria">Isabel Clara Eugenia</a></b><br>gobernadora de Flandes, «mi tía»</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Kaiser_Ferdinand_II._1614.jpg"><img src="docs/img/retratos/1632_fernando_ii.jpg" width="110" alt="Retrato de Fernando II"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Fernando_II_del_Sacro_Imperio_Romano_Germ%C3%A1nico">Fernando II</a></b><br>el Emperador, «mi tío»</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Frans_Luycx_002_-_Emperor_Ferdinand_III.jpg"><img src="docs/img/retratos/1629_fernando_iii.jpg" width="110" alt="Retrato de El rey de Hungría"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Fernando_III_del_Sacro_Imperio_Romano_Germ%C3%A1nico">El rey de Hungría</a></b><br>futuro Fernando III</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Albrecht_von_Wallenstein.jpeg"><img src="docs/img/retratos/1629_wallenstein.jpg" width="110" alt="Retrato de Wallenstein"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Albrecht_von_Wallenstein">Wallenstein</a></b><br>«el duque de Fritland»</sub></td>
</tr>
</table>

- *Escribe:* **[Felipe IV](https://es.wikipedia.org/wiki/Felipe_IV_de_Espa%C3%B1a)**, rey de España.
- *Recibe:* el **[marqués de Aytona](https://es.wikipedia.org/wiki/Francisco_de_Moncada_y_Moncada)**, Francisco de Moncada, embajador extraordinario en Flandes.
- *Se menciona a:* el **[emperador Fernando II](https://es.wikipedia.org/wiki/Fernando_II_del_Sacro_Imperio_Romano_Germ%C3%A1nico)**, «mi tío»; su hijo el **[rey de Hungría](https://es.wikipedia.org/wiki/Fernando_III_del_Sacro_Imperio_Romano_Germ%C3%A1nico)**, el futuro Fernando III; la infanta **[Isabel Clara Eugenia](https://es.wikipedia.org/wiki/Isabel_Clara_Eugenia_de_Austria)**, gobernadora de Flandes, «mi tía»; **[Wallenstein](https://es.wikipedia.org/wiki/Albrecht_von_Wallenstein)**, «el duque de Fritland»; y un «Bruneau» que hace una propuesta sobre el Palatinado (lectura inferida).

*Cada nombre lleva a su biografía, casi siempre en Wikipedia, y cada retrato, a su original. Los nombres sin enlace son de personas de las que no hemos encontrado una biografía segura.*

<details><summary><b>Retratos: autores, fechas y licencias</b></summary>

Los retratos vienen de [Wikimedia Commons](https://commons.wikimedia.org/), recortados y reducidos. No todos son de la época de la carta. Autor, fecha e identificación son los que da Commons.

- **Felipe IV:** Diego Velázquez, 1644; Frick Collection. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Retrato_de_Felipe_IV_en_Fraga_durante_la_Guerra_de_Catalu%C3%B1a_%28Vel%C3%A1zquez%29.jpg)
- **El marqués de Aytona:** Anton van Dyck, hacia 1633-1634; Kunsthistorisches Museum de Viena. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Francisco_de_Moncada,_Marqu%C3%A9s_de_Aytona,_by_Anthonis_van_Dyck.jpg)
- **Isabel Clara Eugenia:** taller de Rubens, hacia 1615; National Gallery de Londres. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Isabella_Rubens.jpg)
- **Fernando II:** anónimo, 1614. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Kaiser_Ferdinand_II._1614.jpg)
- **El rey de Hungría:** Frans Luycx, hacia 1637-1638; Kunsthistorisches Museum de Viena. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Frans_Luycx_002_-_Emperor_Ferdinand_III.jpg)
- **Wallenstein:** copia de Julius Schnorr von Carolsfeld, 1823, de un original de Van Dyck de 1629. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Albrecht_von_Wallenstein.jpeg)

</details>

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

### Revisión de la carta 1 que pidió Cyphersolver · 27 de diciembre de 2026

![Arriba, la cifra de la carta 2; debajo, tras una raya roja, el principio del descifrado de la época](docs/img/carta2_cifra_y_claro.jpg)

*Carta 2, f. 384r: la cifra y su descifrado de la época. Foto: Biblioteca Nacional de España, Mss/2361, CC BY 4.0; recortada y montada.*

- **Cinco grupos de la carta 1 estaban mal copiados.** Mirados otra vez en la foto, «51» es el signo «SL» (= c), «180» es «188» (= gente) y otro grupo es «73» (= ri). Se lee ahora «ocupe toda la gente» y «del Palatinado inferior será bien».
- **El signo `G` son al menos dos**, como sospechaba Cyphersolver: uno de ellos vale *r*.
- Grupos sin valor en la carta 1: de 28 a 23. Detalle en la [lectura](lectura_carta_aytona_1629.md).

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
python3 -I analisis/edicion_k6a_v2.py .
```

## Licencia y créditos

- **Fotos:** Biblioteca Nacional de España, Mss/2361, CC BY 4.0.
- **Clave:** Brice Dudout, Cyphersolver, `targets/santacruz1630`, MIT.
- **Este trabajo:** el código va con licencia MIT ([LICENSE](LICENSE)); textos, figuras y resultados, con CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- **Retratos:** Wikimedia Commons, cada uno con la licencia que se indica en [su apartado](#contexto-histórico-y-personajes).
