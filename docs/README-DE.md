# CONQUEST — Projekt einfach erklärt

Wenn du nur fünf Minuten Zeit hast, lies diese Seite. Die englische [README](../README.md) ist die Projektübersicht für Bewerbungen; hier erklären wir die Arbeit ohne unnötigen Fachjargon.

## Das Projekt in 30 Sekunden

Wir wollten herausfinden, ob historische militärische Erfolge berühmter Feldherren wirklich so einfach vergleichbar sind. Dafür haben wir öffentlich verfügbare Datensätze miteinander verbunden, ihre Qualität geprüft und historische Karten ausgewertet. Das Ergebnis ist eine Datenanalyse über **Quellenzuverlässigkeit, historische Ergebniszahlen und politische Entwicklung**. Das Dashboard wird diese Ergebnisse präsentieren, ist aber noch nicht veröffentlicht.

## Welche Daten stammen woher?

| Quelle | Was ist darin? | Warum verwenden wir sie? |
| --- | --- | --- |
| Historical Generals | Historische Ereignisse, beteiligte Feldherren und erfasste Ergebnisse | Ausgangspunkt; wir können die publizierten Statistiken neu berechnen. |
| Every Battle in History | Weitere historische Ereignisse als Wikidata-Katalog | Wir prüfen, ob Ereignisse in einem zweiten Katalog auffindbar sind. |
| Historical Basemaps | Historische Grenzen als GeoJSON-Kartenflächen | Wir berechnen näherungsweise Flächen historischer politischer Einheiten. |
| Historische Referenzen | Einordnungen von Universitäten und Museen | Wir trennen militärische Ergebniszahlen von politischer Geschichte. |

**Wichtig:** Die beiden Ereignis-Kataloge basieren auf Wikipedia bzw. Wikidata und sind deshalb keine vollständig unabhängigen historischen Belege. Cliopatria ist noch nicht integriert; dessen große Datei konnte nicht über den aktuellen GitHub-Zugang geladen werden.

[Alle Datenquellen mit exakten Versionen](../sources.json) · [Kartendatenquellen](../geo_sources.json)

## Was genau wurde gemacht?

### Schritt 1: Daten einlesen und Feldherren vergleichen

Drei öffentlich zugängliche CSV-Dateien wurden eingelesen. Zehn Feldherren wurden ausgewählt: Alexander, Hannibal, Scipio, Caesar, Pompeius, Aurelian, Belisar, Khalid ibn al-Walid, Dschingis Khan und Subutai.

Die Ergebnisse wurden aus den einzelnen Quelleneinträgen neu berechnet und mit der ursprünglichen Übersicht verglichen. Bei allen zehn stimmen die Summen.

- **188 unterschiedliche historische Ereignisse** im Ausgangsdatensatz für diese Auswahl.
- **202 Feldherr–Ereignis-Zuordnungen**, weil mehrere Personen einem Ereignis zugeordnet sein können.

Das ist nicht dasselbe: Wenn zwei Feldherren an demselben Ereignis beteiligt sind, entstehen zwei Zuordnungen, aber nur ein Ereignis.

### Schritt 2: Datenqualität durch Quellenabgleich prüfen

Beide Kataloge wurden auf gleiche Schreibweisen und Jahreskonventionen gebracht. Wir haben zunächst nur eindeutige Treffer mit übereinstimmendem Titel und Jahr gezählt.

**85 von 202 Zuordnungen (42,1 %) sind so verknüpfbar.** Das entspricht 83 von 188 unterschiedlichen Ereignissen. Alle anderen sind mit der strengen Regel nicht eindeutig verknüpft. Daraus folgt nicht, dass sie erfunden oder falsch sind.

Dann haben wir für die 105 noch ungeklärten unterschiedlichen Ereignisse eine Ähnlichkeitssuche nach möglichen Alternativen getestet. Ein niedriger Grenzwert gibt mehr Vorschläge, kann aber auch mehr falsche Treffer zulassen.

| Ähnlichkeits-Grenzwert | Mögliche Ereignis-Treffer zur Prüfung |
| --- | ---: |
| 0,70 | 22 |
| 0,80 | 12 |
| 0,90 | 6 |

Wichtig: Das sind Kandidaten, keine bestätigten Treffer. Der Grenzwert 0,80 ist **keine 80-prozentige Wahrscheinlichkeit**.

### Schritt 3: Warum eine Siegquote allein nicht ausreicht

Hannibals Ergebnisquote im ersten Datensatz beträgt 17/27 = rund 63 %. Wenn wir nur die streng verknüpfbaren Einträge betrachten, sind es 9/12 = 75 %. Derselbe Feldherr, unterschiedliche Auswahlregeln, unterschiedliche Quote.

Das ist eine **Sensitivitätsanalyse**: Wir prüfen, wie sich ein Ergebnis verändert, wenn wir die Berechnungsgrundlage ändern. Das Teilset ist keine Zufallsstichprobe und weder die eine noch die andere Quote muss die historische Gesamtkarriere vollständig abbilden.

### Schritt 4: Politische Entwicklung aus Kartendaten berechnen

GeoJSON enthält geografische Formen als Koordinaten. Ein Python-Skript berechnet daraus näherungsweise die Fläche in Quadratkilometern. Neun verschiedene historische Kartenstände wurden eingelesen; 30 ausgewählte Kombinationen aus politischer Einheit und Jahr wurden berechnet.

Beispiel: Die Kartendaten zeigen für Rom und Karthago stark unterschiedliche politische Entwicklungen über die betrachteten Jahrhunderte. Hannibals erfasste Erfolge bedeuten nicht, dass Karthago langfristig politisch erfolgreich war.

Ein weiteres Ergebnis: Drei von vier betrachteten mongolischen Nachfolgestaaten haben in zwei Kartenständen dieselben Koordinaten. Das ist ein Hinweis auf die Auflösung der Daten, nicht auf tatsächlichen historischen Stillstand. Alle 30 Grenzen sind in der Quelle als ungefähr gekennzeichnet.

[Ausführliche historische Fallstudien](territorial-analysis.md)

### Schritt 5: Das Dashboard vorbereiten

Die Ergebnisse sind in einer einzigen Datei [dashboard-data.json](../results/dashboard-data.json) gebündelt. Damit muss Lovable keine Zahlen erfinden oder neu berechnen. Der Frontend-Auftrag ist in [lovable-prompt.md](lovable-prompt.md) enthalten.

## Was wurde geprüft?

16 Softwaretests wurden lokal erfolgreich ausgeführt. Sie prüfen unter anderem Jahresumrechnung, Datenabgleich, Ähnlichkeitsschwellen, Flächenberechnung und Konsistenz des Dashboard-Exports. Die historischen Daten selbst wurden nicht vollständig historisch verifiziert; unabhängige Quellenprüfung und der vollständige Wiederholungsdownload sind noch offen.

## So kannst du das in einem Bewerbungsgespräch erklären

> Mein Portfolio-Projekt ist eine KI-unterstützte, reproduzierbare Datenanalyse historischer Feldherren. Es untersucht nicht einfach Siegquoten, sondern vergleicht unterschiedliche Datenquellen, prüft Datenqualität und zeigt, wie stark Auswahlregeln Ergebnisse verändern können. Zusätzlich verbindet es die Ergebnisanalyse mit näherungsweisen historischen Reichsflächen. Die Berechnungen sind mit Python dokumentiert und als JSON für ein interaktives Dashboard vorbereitet.

**Drei Dinge, die du verstehen solltest:**
1. Unterschied zwischen Ereignis und Zuordnung.
2. Warum 63 % und 75 % beide aus demselben Ausgangsdatensatz entstehen können.
3. Warum eine unveränderte Kartenform nicht automatisch eine unveränderte politische Situation beweist.

Wenn du gefragt wirst, welche Arbeit du selbst bzw. mit KI-Unterstützung durchgeführt hast, beschreibe das ehrlich. Das Repository dokumentiert die tatsächlichen Berechnungen und deren Grenzen. Nutze die reproduzierbaren Schritte, prüfe die Ergebnisse und mache das Projekt zu deinem eigenen, indem du es nachvollziehst und bei Bedarf eine Fragestellung selbst ergänzst.
