# Life-Reserve-Interest

Untersuchung des Einflusses verschiedener **Rechnungszinssätze** auf die **Netto-Deckungsrückstellung** (DR) einer einzelnen Risikolebensversicherung auf Basis der Sterbetafel DAV 2008 T.

Das Projekt umfasst die Berechnung der Nettoprämie nach dem Äquivalenzprinzip sowie die Ermittlung und grafische Gegenüberstellung der prospektiven DR für Rechnungszinssätze von 0,5 % bis 5 % in Schritten von 0,5 Prozentpunkten.

<br>

## Situation

**Wie ändern sich Verlauf und Höhe einer Netto-Deckungsrückstellung bei verändertem Zinssatz?**

Untersucht wird eine Risikolebensversicherung mit folgenden Vertragsparametern:

- Eintrittsalter: 40 Jahre
- Versicherungsdauer: 30 Jahre
- Versicherungssumme: 100.000 EUR
- Sterbetafel: DAV 2008 T (Quelle: [DAV](https://werde-aktuar.de/content/DGVFM/PDF/Schulmaterialien/DGVFM_Band_4_Lebensversicherung.pdf))
- Rechnungszinssätze: 0,5 % bis 5 % in Schritten von 0,5 Prozentpunkten

Die Berechnung erfolgt auf Nettobasis nach dem Äquivalenzprinzip. Abschluss- und Verwaltungskosten sowie Risiko- und Gewinnzuschläge bleiben unberücksichtigt.

<br>
<br>

## Ergebnisse

- Ein höherer Rechnungszins führt zu einer niedrigeren Nettoprämie.
- Ein höherer Rechnungszins führt zu einer niedrigeren maximalen Netto-Deckungsrückstellung.
- In den letzten Versicherungsjahren führt ein höherer Rechnungszins dagegen zu einer höheren Netto-Deckungsrückstellung.


<br>

## Detailergebnisse

### (1) Ein höherer Rechnungszins führt zu einer niedrigeren Nettoprämie.

Die Nettoprämie sinkt, da ein höherer Rechnungszins den Barwert der spät anfallenden Leistungen stärker senkt als den der gleichmäßig gezahlten Prämien.

| Rechnungszins | Nettoprämie p.a. |
|---------------|-----------------:|
| 0,50 %        | 664,25 EUR       |
| 1,00 %        | 638,39 EUR       |
| 1,50 %        | 613,39 EUR       |
| 2,00 %        | 589,28 EUR       |
| 2,50 %        | 566,07 EUR       |
| 3,00 %        | 543,75 EUR       |
| 3,50 %        | 522,32 EUR       |
| 4,00 %        | 501,78 EUR       |
| 4,50 %        | 482,12 EUR       |
| 5,00 %        | 463,32 EUR       |

<br>

### (2) Ein höherer Rechnungszins führt zu einer niedrigeren maximalen Netto-Deckungsrückstellung.

Verglichen werden ausgewählte Rechnungszinssätze zwischen 0,5 % und 5 %.

| Rechnungszins | Maximale DR | Jahr des Maximums |
|---------------|------------:|------------------:|
| 0,50 %        | 7.164,00 EUR | 20               |
| 1,00 %        | 7.116,96 EUR | 20               |
| 1,50 %        | 7.064,88 EUR | 20               |
| 2,00 %        | 7.007,99 EUR | 20               |
| 2,50 %        | 6.946,57 EUR | 20               |
| 3,00 %        | 6.889,09 EUR | 21               |
| 3,50 %        | 6.831,53 EUR | 21               |
| 4,00 %        | 6.770,19 EUR | 21               |
| 4,50 %        | 6.705,34 EUR | 21               |
| 5,00 %        | 6.637,28 EUR | 21               |

<br>

<p align="left">
  <img src="img/max_reserve.png" width="600">
</p>

- **Maximale DR:** Die höchste Deckungsrückstellung über die Vertragslaufzeit sinkt mit steigendem Zins streng monoton, von 7.164,00 € (0,5 %) auf 6.637,28 € (5 %), aber nicht linear: im Mittel um etwa 109 € je Prozentpunkt zwischen 0,5 % und 2,5 % und um etwa 124 € zwischen 2,5 % und 5 %. Dafür gibt es zwei Gründe:

1. Nichtlinearer Zinseinfluss: Der Zins geht über Potenzen von v = 1/(1+i) ein. Die Rückstellung Vₖ(i) ist die Differenz aus dem Barwert der Leistungen und dem Produkt aus Prämie P(i) und Rentenbarwert, die alle von i abhängen. Eine perfekte Gerade ist daher nicht zu erwarten. Für k = 20 wächst der Rückgang pro 0,5-Prozentpunkt-Schritt von 47 € auf 80 €.
2. Maximum über mehrere Jahre: Die maximale DR ist die obere Einhüllende der Kurven Vₖ(i). Ab 3 % liegt das Maximum im Jahr 21, nicht mehr im Jahr 20. Die k = 20-Kurve würde von 2,5 % auf 3 % um 65,7 € fallen, das Maximum fällt nur um 57,5 €, weil Jahr 21 bei 3 % um 8,2 € darüber liegt. Das erzeugt den Knick.

<br>

### (3) In den letzten Jahren führt ein höherer Rechnungszins dagegen zu einer höheren Netto-Deckungsrückstellung.

Die Grafik zeigt für jeden Rechnungszins die Deckungsrückstellung über die Laufzeit.

<p align="left">
  <img src="img/reserve_over_time.png" width="600">
</p>

<br>

- **Kurvenform der DR:** Durch das Äquivalenzprinzip sind die Barwerte der zukünftigen Prämieneinnahmen und Versicherungsleistungen zum Vertragsbeginn ausgeglichen. Die anfängliche Deckungsrückstellung beträgt daher bei allen Rechnungszinssätzen null. Die Deckungsrückstellung wächst zunächst, da die gleichbleibende Nettoprämie die anfänglichen Risikokosten übersteigt. Mit zunehmendem Alter steigen die Sterbewahrscheinlichkeiten und damit die erwarteten Todesfallleistungen. Die Rückstellung wird schließlich abgebaut und beträgt am Vertragsende null.

<br>

Eine weitere Tabelle zeigt die Deckungsrückstellung zu ausgewählten Versicherungsjahren. Zu Beginn der Laufzeit sinkt die DR mit steigendem Zins. In den letzten Versicherungsjahren ist sie bei höherem Zins größer. Dazwischen (Jahr 25) ist der Zusammenhang nicht monoton:


| k  | 0,50 %   | 1,00 %   | 1,50 %   | 2,00 %   | 2,50 %   | 3,00 %   | 3,50 %   | 4,00 %   | 4,50 %   | 5,00 %   |
|----|----------|----------|----------|----------|----------|----------|----------|----------|----------|----------|
| 10 | 4.942,06 | 4.823,20 | 4.703,43 | 4.583,15 | 4.462,73 | 4.342,53 | 4.222,90 | 4.104,16 | 3.986,61 | 3.870,52 |
| 20 | 7.164,00 | 7.116,96 | 7.064,88 | 7.007,99 | 6.946,57 | 6.880,90 | 6.811,30 | 6.738,08 | 6.661,55 | 6.582,04 |
| 25 | 5.915,12 | 5.924,50 | 5.930,23 | 5.932,36 | 5.930,96 | 5.926,10 | 5.917,88 | 5.906,41 | 5.891,82 | 5.874,25 |
| 27 | 4.359,44 | 4.379,84 | 4.397,93 | 4.413,71 | 4.427,17 | 4.438,35 | 4.447,28 | 4.453,99 | 4.458,55 | 4.461,00 |
| 29 | 1.781,22 | 1.794,98 | 1.807,99 | 1.820,23 | 1.831,69 | 1.842,37 | 1.852,27 | 1.861,39 | 1.869,75 | 1.877,34 |

<br>

- **Umkehrung gegen Laufzeitende:** Die Nettoprämie ist ein gewichteter Mittelwert der (abgezinsten) Sterbewahrscheinlichkeiten über die Laufzeit. Ein höherer Rechnungszins verlagert das Gewicht auf die frühen Jahre mit niedriger Sterblichkeit, sodass die Prämie deutlich sinkt. In den letzten Versicherungsjahren wirkt der niedrigere Prämienbedarf stärker als die zusätzliche Abzinsung der Leistung. Die Deckungsrückstellung ist dort deshalb bei höherem Zins größer.

<br>
<br>


## Ausblick und mögliche Erweiterungen

- Bruttorechnung: Berücksichtigung von Abschluss- und Verwaltungskosten sowie Risiko- und Gewinnzuschlägen.
- Bestandsbetrachtung: Untersuchung unterschiedlicher Rechnungszinsgenerationen innerhalb eines Versicherungsbestands.

<br>
