# Two letters of Philip IV to the Marquis of Aytona, 1629: a reproducible study

**English** · [Español](README.es.md)

**Part of the series [Letters in cipher, 1524-1687](https://github.com/coforfe/cartas-cifradas/blob/main/README.md).** It lists all the letters in historical order, with [the context and people of this one](https://github.com/coforfe/cartas-cifradas#carta-1629).

> **Status:**
> - **The K6A key of Philip IV's "cipher A", reconstructed on [Cyphersolver](https://github.com/dbourdeau/cyphersolver), reads both letters unchanged.**
> - **Letter 1:** has no period decipherment, and we have found no earlier reading. About two thirds of its cipher reads with reasonable confidence.
> - **Letter 2:** reads in full and matches the period decipherment that comes with it.
> - **Still needed:** review by an expert.

**Go to:** [Context and people](#historical-context-and-people) · [What they say](#what-the-letters-say-in-spanish-and-english) · [The key and the system](#the-key-and-the-cipher-system) · [Recent changes](#recent-changes-and-conclusions) · [Tests](#all-tests-in-order) · [Limits](#limits) · [How to reproduce](#how-to-reproduce)

## Executive summary

*Last updated: 27 December 2026.*

On 26 July 1629 Philip IV wrote two letters to his ambassador, the Marquis of Aytona. Both survive in contemporary copies in the Biblioteca Nacional de España, Mss/2361, ff. 378r-379r and 384r-v, and both are partly in cipher.

This is a historical and linguistic study. "Cipher", "key" and "decipher" refer only to these 17th-century texts.

![Folio 378r: two lines in clear ending "del estado de Milán para aquellas materias", and below them eight lines of cipher with numbers and syllables such as "fan", "pon", "xer" and "ven 128"](docs/img/carta1_f378r.jpg)

*Letter 1, f. 378r. The clear text ends and the cipher begins. Photo: Biblioteca Nacional de España, Mss/2361, CC BY 4.0; cropped.*

### What we know

- **The key is Cyphersolver's, not ours.** It is Brice Dudout's K6A, learnt from fourteen letters of Philip IV to the Marquis of Santa Cruz (1629-1632). Here it has only been tested on these two letters, which were not used to build it.
- **Test 2.** Before copying letter 2 we sealed what had to come out. The result:
  - the key gives a value to 89 % of the groups of letter 1 and 94 % of letter 2;
  - in both, the output looks more like Spanish than with any of 200 shuffled keys.
- **The period decipherment of letter 2** matches our reading in 81 % of its letters (85 % with our editorial decisions). The best shuffled key reaches 33 %.
- **Our usual method is not enough here.** With a single letter of 474 groups, the row search we used for the 1624 letter does not find the table (test 1, calibration).

### What we don't know

- **A third of letter 1's cipher.** Some groups are not in the key, and we may have misread others.
- **Who "Bruneau" is.** The name appears twice in letter 1; the reading is inferred, and we have not checked who he was.
- **How many transcription errors there are.** A single reader, a Claude model, made it.

<!-- contexto -->
## Historical context and people

**Why it was written.** It was the Thirty Years' War. In 1629 the Dutch besieged Bois-le-Duc ('s-Hertogenbosch), and the Emperor, Philip IV's ally, sent troops to relieve it. In Italy, Spain was fighting France over the succession of Mantua. The Palatinate, conquered a few years earlier, was still held by Spanish and imperial troops.

**What was worrying them.** How to make the Emperor commit himself. The king wanted him to break with France and, in return for giving back the Palatinate, a perpetual offensive and defensive league of the Empire with Spain. Bois-le-Duc surrendered in September 1629.

**Who is who**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Retrato_de_Felipe_IV_en_Fraga_durante_la_Guerra_de_Catalu%C3%B1a_(Vel%C3%A1zquez).jpg"><img src="docs/img/retratos/1629_felipe_iv.jpg" width="110" alt="Portrait of Philip IV"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Philip_IV_of_Spain">Philip IV</a></b><br>writer</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Francisco_de_Moncada,_Marqu%C3%A9s_de_Aytona,_by_Anthonis_van_Dyck.jpg"><img src="docs/img/retratos/1629_marques_de_aytona.jpg" width="110" alt="Portrait of The Marquis of Aytona"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Francisco_de_Moncada,_3rd_Marquis_of_Aitona">The Marquis of Aytona</a></b><br>recipient</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Isabella_Rubens.jpg"><img src="docs/img/retratos/1629_isabel_clara_eugenia.jpg" width="110" alt="Portrait of Isabella Clara Eugenia"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Isabella_Clara_Eugenia">Isabella Clara Eugenia</a></b><br>governor of Flanders, “my aunt”</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Kaiser_Ferdinand_II._1614.jpg"><img src="docs/img/retratos/1632_fernando_ii.jpg" width="110" alt="Portrait of Ferdinand II"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Ferdinand_II,_Holy_Roman_Emperor">Ferdinand II</a></b><br>the Emperor, “my uncle”</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Frans_Luycx_002_-_Emperor_Ferdinand_III.jpg"><img src="docs/img/retratos/1629_fernando_iii.jpg" width="110" alt="Portrait of The King of Hungary"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Ferdinand_III,_Holy_Roman_Emperor">The King of Hungary</a></b><br>the future Ferdinand III</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Albrecht_von_Wallenstein.jpeg"><img src="docs/img/retratos/1629_wallenstein.jpg" width="110" alt="Portrait of Wallenstein"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Albrecht_von_Wallenstein">Wallenstein</a></b><br>“the Duke of Fritland”</sub></td>
</tr>
</table>

- *Writer:* **[Philip IV](https://en.wikipedia.org/wiki/Philip_IV_of_Spain)**, King of Spain.
- *Recipient:* the **[Marquis of Aytona](https://en.wikipedia.org/wiki/Francisco_de_Moncada,_3rd_Marquis_of_Aitona)**, Francisco de Moncada, ambassador extraordinary in Flanders.
- *Mentioned:* the **[Emperor Ferdinand II](https://en.wikipedia.org/wiki/Ferdinand_II,_Holy_Roman_Emperor)**, “my uncle”; his son the **[King of Hungary](https://en.wikipedia.org/wiki/Ferdinand_III,_Holy_Roman_Emperor)**, the future Ferdinand III; the Infanta **[Isabella Clara Eugenia](https://en.wikipedia.org/wiki/Isabella_Clara_Eugenia)**, governor of Flanders, “my aunt”; **[Wallenstein](https://en.wikipedia.org/wiki/Albrecht_von_Wallenstein)**, “the Duke of Fritland”; and a “Bruneau” who makes a proposal about the Palatinate (inferred reading).

*Each name leads to a biography, almost always on Wikipedia, and each portrait to its original. Names without a link are people for whom we have not found a biography we can be sure of.*

<details><summary><b>Portraits: artists, dates and licences</b></summary>

The portraits come from [Wikimedia Commons](https://commons.wikimedia.org/), cropped and reduced. Not all of them are from the time of the letter. Artist, date and identification are those given by Commons.

- **Philip IV:** Diego Velázquez, 1644; Frick Collection. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Retrato_de_Felipe_IV_en_Fraga_durante_la_Guerra_de_Catalu%C3%B1a_%28Vel%C3%A1zquez%29.jpg)
- **The Marquis of Aytona:** Anthony van Dyck, about 1633-1634; Kunsthistorisches Museum, Vienna. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Francisco_de_Moncada,_Marqu%C3%A9s_de_Aytona,_by_Anthonis_van_Dyck.jpg)
- **Isabella Clara Eugenia:** workshop of Rubens, about 1615; National Gallery, London. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Isabella_Rubens.jpg)
- **Ferdinand II:** anonymous, 1614. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Kaiser_Ferdinand_II._1614.jpg)
- **The King of Hungary:** Frans Luycx, about 1637-1638; Kunsthistorisches Museum, Vienna. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Frans_Luycx_002_-_Emperor_Ferdinand_III.jpg)
- **Wallenstein:** copy by Julius Schnorr von Carolsfeld, 1823, of an original by Van Dyck of 1629. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Albrecht_von_Wallenstein.jpeg)

</details>

<!-- /contexto -->

## What the letters say, in Spanish and English

Full annotated reading: [in English](lectura_carta_aytona_1629.en.md) · [en español](lectura_carta_aytona_1629.md).

### Letter 1 · thanks for the help in Italy, and the Palatinate

- **The clear text before.** The king asks Aytona to thank the Emperor, "my uncle", and the King of Hungary for their help in relieving Italy.
- **The cipher** (inferred):
  - nothing can be achieved in Italy unless the Emperor breaks with France;
  - Aytona must always press for some advantage from the Lower Palatinate, "without taking no for an answer";
  - what Bruneau proposes might do, if a perpetual offensive and defensive league of the Empire is obtained;
  - once that is secured, handing over the Palatinate "one will still be winning".
- **The clear text after.** It deals with paying the pensions of the Electors and princes of Germany. Signed: *Madrid, 26 July 1629. I the King. Don Juan de Billela.*

Passages that read with reasonable confidence:

> «a la diversión de Francia, me ha parecido deciros que [es] imposible que se obre en Italia con efecto» · «si el Emperador no rompe con ejército» · «del Palatinado inferior … será bien que insistáis siempre» · «sin daros por despedido, por lo que importa que del Palatinado se saque alguna utilidad» · «si se sacase una liga defensiva y ofensiva del Imperio» · «lo que se debe desear es … la unión con el Imperio» · «entregando el Palatinado se quedará ganando»

*En español.* El rey encarga a Aytona que dé las gracias al Emperador y al rey de Hungría por su ayuda en Italia. La cifra (inferido) dice tres cosas:
- no se puede obrar en Italia si el Emperador no rompe con Francia;
- Aytona debe insistir siempre en sacar alguna utilidad del Palatinado inferior;
- una liga perpetua, ofensiva y defensiva, con el Imperio haría que entregar el Palatinado mereciera la pena.

### Letter 2 · thanks to the Emperor for the relief of Bois-le-Duc

![Top, two lines of cipher after "he sabido que": "ven 128 D 11 …", "188 tra 194 sal 11 ven nun tra …"; below a red line, the period decipherment: "El Emperador ha embiado gente de guerra para el socorro de Bolduque"](docs/img/carta2_cifra_y_claro.jpg)

*Letter 2, f. 384r. Top, the beginning of the cipher; below, the beginning of the period decipherment, on the same page. Photo: Biblioteca Nacional de España, Mss/2361, CC BY 4.0; cropped and assembled.*

The period decipherment says:
- the Emperor had sent troops to relieve Bois-le-Duc ('s-Hertogenbosch), and Wallenstein, "the Duke of Fritland", had too;
- the king writes to thank him, and asks him to send more troops if "my aunt" (the Infanta Isabella Clara Eugenia) needs them;
- Aytona is to deliver the letter and lose no time "when the case arises".

The K6A key, unchanged, reproduces that decipherment. The cipher also has one more sentence, which the decipherment summarises.

*En español.* La carta 2 da las gracias al Emperador por enviar gente al socorro de Bolduque, sitiada por los holandeses; Wallenstein también envió gente. El rey pide que se mande más a la infanta Isabel si la necesita. La clave K6A, sin cambios, reproduce el descifrado de la época.

<!-- clave -->
## The key and the cipher system

**Origin.** This is Cyphersolver's K6A key, [`targets/santacruz1630`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/santacruz1630), by Brice Dudout, under the MIT licence. It is used unchanged, as of commit 55ad7a9: `key_K6A.tsv` and its two additions files.

**The system** is Philip IV's "cipher A" (1627-1632), a homophonic syllabary with a nomenclator:
- **Numbers 1-99** for letters and syllables: 9 = n, 65 = la, 97 = pa.
- **Numbers 100-260** for whole words: 128 = Emperador, 222 = Italia, 194 = guerra, 188 = gente.
- **Letter groups** standing for another syllable, usually with a different vowel: fan = que, pon = co, far = da, ven = el.
- **Single signs** for letters, words and nulls: Δ = g, V = muy, S = carta, P = caso.

**The most frequent groups in these two letters** (K6A value):

| Group | Value | Group | Value | Group | Value |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 9 | n | fan | que | v | s |
| 4 | a | 65 | la | for | do |
| 11 | a | ed | se | ven | el |
| id | si | 40 | i | pon | co |
| 18 | o | 72 | re | far | da |
| fer | de | xer | me | tra | de |
| 77 | es | ho | to | 68 | lo |
| 128 | Emperador | 188 | gente | 222 | Italia |

**Our editorial decisions.** They are not part of the test; details in [`analisis/edicion_k6a.py`](analisis/edicion_k6a.py).

| What we copied | What we think it is | Reason |
|:---:|:---:|:---|
| crossed t | T = r | letter 2: "acudir", "encargo" |
| R with s | en | letter 2: "pidiendo", "en razón", "en que" |
| bra, bre, gan | tra, tre, pan | t/b and g/p are easily confused in this hand |
| small circle | 0 = d | "sin daros por despedido", "del Palatinado" |
| theta | p | "la proposición", "lo que propone" |
<!-- /clave -->

## Recent changes and conclusions

### The review of letter 1 asked for by Cyphersolver · 27 December 2026

![Above, the cipher of letter 2; below, after a red line, the start of the period decipherment](docs/img/carta2_cifra_y_claro.jpg)

*Letter 2, f. 384r: the cipher and its period decipherment. Image: Biblioteca Nacional de España, Mss/2361, CC BY 4.0; cropped and combined.*

- **Five groups of letter 1 had been miscopied.** Looked at again on the image, "51" is the sign "SL" (= c), "180" is "188" (= gente) and another group is "73" (= ri). It now reads "ocupe toda la gente" and "del Palatinado inferior será bien".
- **The sign `G` is at least two signs**, as Cyphersolver suspected: one of them is *r*.
- Groups without a value in letter 1: from 28 to 23. Details in the [reading](lectura_carta_aytona_1629.en.md).

### The K6A key reads both letters of 1629 · 27 December 2026

![Top, the cipher of letter 2; below a red line, the beginning of the period decipherment](docs/img/carta2_cifra_y_claro.jpg)

*Letter 2, f. 384r: the cipher and its period decipherment. Photo: Biblioteca Nacional de España, Mss/2361, CC BY 4.0; cropped and assembled.*

- **The same key, unchanged, reads both letters.** They date from July 1629, among the earliest in "cipher A".
- **Letter 2 was the held-out part.** It was copied after the prediction was sealed, and the key passed there too.
- **The period decipherment confirms it.** That gives weight to the reading of letter 1, which has no decipherment.

## All tests, in order

| Test | Question | Result | Measure | Threshold |
|:---:|:---|:---:|:---:|:---:|
| 1 | Can the row table be found from letter 1 alone? | Not run (calibration too weak) | seen in 8 % of controls | — |
| 2 | Does the K6A key read both letters? | Passed | coverage 0.89 and 0.94; score above best shuffled | coverage ≥ 0.60 and score > best shuffled |

Details, sealed predictions and limits in [`informe_carta_aytona_1629.md`](informe_carta_aytona_1629.md) (in Spanish).

## Limits

- **A single reader.** One reader, a Claude model, made the transcription from the images in the BNE PDF.
- **Readings from the sense.** In letter 1 some signs and words are supplied from the sense; they are marked in the [annotated reading](lectura_carta_aytona_1629.en.md).
- **The comparison with the period decipherment was not sealed.** We did not know it existed until we saw the page.
- **Search for earlier readings.** We have found none for letter 1, without exhausting the search.

## How to reproduce

The programs only read the transcriptions of these letters and the text of *Don Quixote*. The photos and the key are not in the repository: they are downloaded from the BNE and from Cyphersolver, as [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) explains.

```bash
python3 -I analisis/prueba_k6a.py . comprobar 1
python3 -I analisis/prueba_k6a.py . comprobar 2
python3 -I analisis/comparar_descifrado_carta2.py .
python3 -I analisis/edicion_k6a.py .
python3 -I analisis/edicion_k6a_v2.py .
```

## Licence and credits

- **Photos:** Biblioteca Nacional de España, Mss/2361, CC BY 4.0.
- **Key:** Brice Dudout, Cyphersolver, `targets/santacruz1630`, MIT.
- **This work:** code under the MIT licence ([LICENSE](LICENSE)); texts, figures and results under CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- **Portraits:** Wikimedia Commons, each under the licence given in [its section](#historical-context-and-people).
