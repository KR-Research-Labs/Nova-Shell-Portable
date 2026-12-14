# Nova Shell Portable 0.8.32 R9 für Windows x64

## R9 – Beziehungen entdecken und prüfen

R9 vergleicht numerische Eigenschaften innerhalb einer expliziten Klasse. Die Befehle funktionieren offline. Atheria stellt die Fakten bereit. Die Mycelia-Laufzeit verwendet eine deterministische mathematische Auswertung. Die Fitness einer Agentenpopulation entscheidet dabei nicht über die Gültigkeit einer Gleichung. Die Befehle `discover`, `validate` und `history` sind über beide Namen verfügbar.

Die Testblöcke in R9-Test.txt rekonstruieren die Weberei und die Gegenprobe auf einem frischen Profil. Wer die drei Webstühle aus R8 schon besitzt, überspringt das Training. Eine Gegenprobe mit neuen Objekten erst nach dem ersten Aufruf von `discover` einfügen. Am besten dafür ein Testprofil verwenden.

### Eigene Daten untersuchen

```text
atheria train fact "Sand" "Typ" "Charge"
atheria train fact "Sand" "Stückzahl" "5"
atheria train fact "Sand" "Masse" "1 kg"
atheria train fact "Ton" "Typ" "Charge"
atheria train fact "Ton" "Stückzahl" "10"
atheria train fact "Ton" "Masse" "2000 g"
atheria train fact "Kalk" "Typ" "Charge"
atheria train fact "Kalk" "Stückzahl" "15"
atheria train fact "Kalk" "Masse" "3 kg"
atheria derive Sand Masse / Stückzahl
atheria chat Masse pro Stückzahl von Sand
atheria discover Charge
```

Der Quotient ist 200 Gramm je Stück. Der Lauf erhält eine Nummer in `id`. Die Ergebnisse stehen unter `models`. Mit folgenden Anweisungen lässt sich die ursprüngliche Hypothese prüfen.

```text
atheria train fact "Ziegel" "Typ" "Charge"
atheria train fact "Ziegel" "Stückzahl" "20"
atheria train fact "Ziegel" "Masse" "3900 g"
mycelia validate Charge
atheria history Charge
```

Der neue Quotient beträgt 195 Gramm je Stück. Damit ist die Aussage für alle vier Chargen widerlegt. Ohne Nummer prüft `validate` den letzten Entdeckungslauf dieser Klasse. Mit `atheria validate Charge 1` prüft man gezielt Lauf 1, sofern er zur Klasse gehört. Für frühere Läufe die jeweilige Nummer aus `history` einsetzen. Die Klassenschreibweise beim Abruf beibehalten.

### Wie die Suche arbeitet

* Mindestens drei Objekte einer Klasse werden benötigt. Die Suche prüft Paare aus vollständigen numerischen Spalten. Fehlende, mehrdeutige, ungefähre oder inkompatible Spalten erscheinen unter `skipped`. Jahreszahlen bleiben der Zeitlogik vorbehalten. Die Suche betrachtet pro Paar eine feste Orientierung. Einheitenlose Spalten stehen zuerst, dann entscheidet der Eigenschaftsname.
* `models` dokumentiert konstante Quotienten und Produkte, bei gleichen Einheiten auch Differenzen und Summen. Findet die Suche dafür keine exakte Regel, prüft sie eine affine Gleichung mit mindestens drei unterschiedlichen x-Werten. Bei linearen Modellen bezeichnet `value` den Achsenabschnitt. Die Zahlen beziehen sich auf die in `measurements` angegebenen Einheiten. Alle Vergleiche dieser Art rechnen mit exakten Brüchen.
* `candidate` gilt für eine exakte Übereinstimmung innerhalb der erfassten Stichprobe. `counterexamples` markiert abweichende Objekte bei einer strikten Mehrheit mit mindestens drei verschiedenen x-Werten. Die automatische Suche prüft keine beliebigen Formeln. Bei Messrauschen können exakte Regeln fehlen.
* `associations` zeigt den Pearson-Korrelationskoeffizienten sowie die Ordnung von y und, bei Nennern ungleich null, von y/x nach steigendem x. Korrelation und monotone Verläufe beschreiben die Stichprobe. Sie belegen keine Kausalität.
* `validate` bewertet die gespeicherten Kandidaten ohne erneutes Anpassen. `no_new_data` meldet fehlende neue Objekte, `supported_on_new_data` eine Übereinstimmung und `falsified` eine Widerlegung. Geänderte Ausgangsdaten, unvollständige Angaben und undefinierte Quotienten können `inconclusive` ergeben. Ein beobachteter Gegenbeleg hat Vorrang. Bei linearen Modellen stehen Vorhersage und Messung unter `predictions`.
* Neue Namen allein garantieren keine unabhängige Stichprobe. Deshalb bleibt `independent_validation` auf false. Dokumentiere die Herkunft neuer Daten separat. R9 fügt abgeleitete Aussagen nicht automatisch dem Training hinzu.
* Die lokale Datei `userdata/.nova_shell_memory/discovery.sqlite3` enthält die Laufhistorie mit Messwerten, Namen und UTC-Zeitstempeln. Sie gehört zusammen mit dem Trainingsprofil in die Sicherung. Jede Entdeckung und jede Prüfung erzeugt einen neuen Eintrag.

### Rechnungen und Einheiten

`atheria derive "Objekt" "Eigenschaft A" / "Eigenschaft B"` unterstützt die Operatoren +, -, * und /. Addition und Subtraktion erfordern übereinstimmende normalisierte Einheiten. Die fachliche Bedeutung der Rechenoperation legt der Anwender fest. Die Einheitenberechnung ist begrenzt. Ein Produkt aus Watt und Sekunden ergibt Joule. Energieberechnungen in der Chat-Abfrage setzen eine konstante Leistung während der gesamten angegebenen Zeit voraus.


## Gruppen, Vergleiche und Einheiten

Der Test in R8-Test.txt verwendet fiktive Planeten. Die drei Typangaben in Block 4 sind für ein vorhandenes R7-Profil neu. Auch bei anderen Wissensgebieten bestimmt der Anwender, welche Objekte zu einer Klasse gehören. Ein Objekt mit dem Merkmal „Durchmesser“ könnte zum Beispiel ein Rad sein.

```text
atheria train fact "Puffer" "Typ" "Speicher"
atheria train fact "Zelle" "Typ" "Speicher"
atheria train fact "Puffer" "Energie" "0.5 kWh"
atheria train fact "Zelle" "Energie" "3600000 J"
atheria chat Wie viele Speicher gibt es?
atheria explain Summe der Energie aller Speicher
atheria chat Mittelwert der Energie aller Speicher
atheria chat Welcher Speicher hat die höchste Energie?
atheria chat Verhältnis der Energie von Zelle zu Puffer
atheria explain Ist die Energie von Puffer 500 Wh?
```

Die Gruppe enthält zwei Einträge. Zusammen speichern sie 1,5 kWh, im Mittel 0,75 kWh. Zelle hat den doppelten Wert von Puffer. Umrechnungen verwenden rationale Zahlen, damit ein Rundungsfehler keine Widerlegung auslöst. Nicht endliche Dezimalbrüche können als Brüche erscheinen.

* **Gruppen** nutzen die Eigenschaften Typ, Klasse oder Objekttyp. Verwende möglichst den Singular. R9 erkennt eine Auswahl regelmäßiger deutscher Pluralformen. Bei einem fehlenden Messwert, konkurrierenden Werten oder einer abweichenden Gruppengröße bleibt das Ergebnis offen. Gleichstände bei Minima und Maxima zeigen alle Gewinner.
* **Abfragen** unterstützen unter anderem „Summe“, „Mittelwert“, „Minimum“, „Maximum“, „Verhältnis“ und „Wie viele“. Ausgeschriebene ganze Zahlen von null bis neunundneunzig werden in Mengenfragen mit „Hat …?“ erkannt. Die Grammatik hat Grenzen. Bei eigenen Merkmalen sind explizite Eigenschaftsnamen am zuverlässigsten.
* **Einheiten** unterscheiden Groß- und Kleinschreibung. Längen, Massen, Zeiten, Frequenzen, Flächen, Energie und weitere lineare Größen sind in nova/quantities.py hinterlegt. Bei Differenzen gilt die Einheit des zuerst genannten Objekts, in Gruppen die des alphabetisch ersten Mitglieds. Unbekannte Einheiten sind nur bei identischer Schreibweise vergleichbar. Temperaturumrechnung und beliebige zusammengesetzte Einheiten fehlen.
* **Grenzen** betreffen den erfassten Datenbestand. Das System prüft weder Vollständigkeit noch Richtigkeit der Trainingsdaten. Ein bestätigter Wert gilt für die gespeicherten Angaben. Ein Größenvergleich benötigt eine eindeutige Eigenschaft. Bei mehrdeutigen Angaben präzisiere die Frage.

## Jahreszahlen und Herkunft


Atheria ordnet bei Zeitvergleichen jedem Objekt sein eigenes Ereignis zu. Bei zwei verschiedenen Jahreseigenschaften funktioniert die Differenz, wenn beide Ereignisse eindeutig sind. Bei mehreren Jahresangaben gib das Ereignis an. Vergleiche mit „vor“ und „nach“ richten sich nach der Reihenfolge in der Frage. Ein Gleichstand der Jahre legt keine Reihenfolge innerhalb des Jahres fest.

„Woher kommt …?“ und „Aus welchem Land stammt …?“ greifen auf Herkunftsland, Herkunftsstaat oder Ursprungsland zu. Eigene Merkmale können mit `atheria train fact` hinterlegt werden. Eine neue Bezeichnung auf „jahr“ akzeptiert eine Jahreszahl zwischen 1 und 9999. Sie lässt sich direkt als Eigenschaft ansprechen. Neue Verben benötigen weiterhin passende Sprachmuster.

`atheria explain` zeigt bei Aussagen `verdict` als TRUE, FALSE oder UNKNOWN. Bei reinen Wertabfragen ist es null. `accepted` bedeutet, dass eine Antwort vorliegt, auch bei einer Widerlegung. Ungefähre Zeitangaben erlauben eine entsprechend gekennzeichnete Schätzung, keine sichere Reihenfolge. Zahlenvergleiche verlangen kompatible Einheiten und dieselbe Eigenschaft. Jahreszahlen lassen auch unterschiedliche Ereignisse zu.

Beispiel mit fiktiven Daten

```text
atheria train fact "Nordbogen" "Baujahr" "1874"
atheria train fact "Nordbogen" "Eröffnungsjahr" "1890"
atheria train fact "Archiv" "Gründungsjahr" "1919"
atheria explain Wie viele Jahre liegen zwischen der Eröffnung von Nordbogen und der Gründung von Archiv?
atheria explain Wurde Archiv nach der Eröffnung von Nordbogen gegründet?
```

Der Abstand beträgt 29 Kalenderjahre. Die letzte Aussage wird bestätigt. Ohne Angabe des Ereignisses wäre bei Nordbogen auch 1874 möglich. Der Zeitvergleich steht in R7-Test.txt.

## Start und Update

Entpacke die Vollversion in einen neuen, beschreibbaren Ordner. Schließe vor dem Umzug alle Nova-Prozesse. Kopiere den vollständigen Ordner `userdata` aus R8 neben die neue `START.cmd`. Behalte den alten Ordner als Sicherung. Übertrage eigene Projektdateien separat. Starte `START.cmd --check` in der Windows-Eingabeaufforderung, danach `START.cmd`. In Nova Shell zeigt `doctor json` die Revision R9 an.

Alternativ kannst du den Patch auf eine Kopie der unveränderten R8 anwenden. Entpacke die Patch-ZIP in den übergeordneten Ordner von `Nova-shell`. Die vorhandenen Programmdateien ersetzen. `userdata` ist im Patch nicht enthalten. Bei einem eigenen Test in der Windows Sandbox die Daten vor dem Schließen sichern.

## Mehrere Befehle einfügen

Kopiere den gesamten Block im Browser. Tippe danach in Nova Shell von Hand `paste` und drücke Enter. Windows muss die Zwischenablage in der jeweiligen Sitzung bereitstellen. R9 liest nur auf diese ausdrückliche Eingabe hin den Unicode-Text aus. Prüfe die nummerierte Vorschau. Die Befehle können Code ausführen.

- Enter führt den jeweils nächsten Befehl aus.
- `alle` führt den Rest nacheinander aus. Ein gemeldeter Shell-Fehler verwirft den verbliebenen Block.
- `q` oder Strg+C verwirft den Rest.
- `paste text` sammelt manuell eingefügte Zeilen bis zu einer eigenen Zeile mit `.end`. Leere Zeilen werden übersprungen. Eingerückte Fortsetzungen von Python-Befehlen bleiben zusammen.
- Bei normalem Einfügen per Strg+V entscheidet der Konsolenhost über Zeilenumbrüche. R9 kann direkt aneinandergeklebte, einfache Fragen wie `atheria chat A?atheria chat B?` erkennen. Für gemischte Befehle und Zitate verwende `paste`.

Im separaten Sandbox-Paket startet `R9-Offline.cmd` ohne Netzwerk und ohne Umleitung der Zwischenablage. `R9-Offline-Zwischenablage.cmd` erlaubt Host und Gast den Austausch über die Zwischenablage, lässt das Netzwerk abgeschaltet und bindet den Eingabeordner schreibgeschützt ein.

## Fakten anzeigen und abfragen

`atheria facts` listet die erkannten Fakten mit Entität, Eigenschaft, Wert, Typ und Quellfrage. `atheria facts Jikji` grenzt die Anzeige ein. R9 bildet den Index beim Laden und nach dem Training aus den QA-Daten. Er benötigt keine separate Datenbank. Die allgemeine assoziative Suche aus R5 bleibt für andere Fragen aktiv.

Die Datei `R6-Test.txt` enthält den historischen Test. Bei einem übernommenen Profil mit den sechs Buchdruck-Einträgen den Trainingsblock überspringen. Im Beispiel ist das Datum der Gutenberg-Bibel nur ungefähr angegeben. Bei der Differenz bleibt diese Unsicherheit erhalten. Angaben zur Zusammenstellung eines Textes belegen nicht, wer ihn gedruckt hat.

## Eigene Wissensgebiete

Ein einzelner Fakt besteht aus drei durch Anführungszeichen abgegrenzten Angaben, nämlich Gegenstand, Eigenschaft und Wert.

```text
atheria train fact "Pylon" "Takt" "25 MHz"
atheria train fact "Esker" "Takt" "80 MHz"
atheria facts Pylon
atheria chat Welchen Takt hat Pylon?
atheria explain Differenz im Takt zwischen Pylon und Esker
atheria chat Ist der Takt von Pylon 40 MHz?
```

Die Differenz beträgt 55 MHz. R9 kann auch zwischen MHz und kHz umrechnen. Widersprüchliche Werte für dieselbe Eigenschaft erfordern eine Klärung.

```text
atheria train qa --question "Wann wurde Aster gegründet?" --answer "1942"
atheria train qa --question "Wann wurde Vega gegründet?" --answer "1999"
atheria chat Was wurde früher gegründet, Aster oder Vega?
atheria explain Wie viele Jahre liegen zwischen der Gründung von Aster und Vega?
```

Die beiden Namen und Jahreszahlen sind fiktive Testdaten. Die Differenz beträgt 57 Jahre. Unterstützt werden unter anderem Muster für Gründungen, Eröffnungen, Entdeckungen, Geburt, Bau, Druck und Komposition. Für eigene Eigenschaften eignen sich die Formen `Welches Merkmal hat Name?` und `Was ist das Merkmal von Name?`.

## Ergebnisse richtig lesen

Bei der Faktensuche steht `retrieval_mode` auf `fact_graph`. Unter `evidence` zeigt `atheria explain` die verwendeten Einträge. `calculation` enthält gegebenenfalls den Rechenweg. Der Wert `score` kennzeichnet bei Fakten die Annahme der Antwort. Er ist kein Maß für die historische Wahrheit. Ein Widerspruch bezieht sich auf den lokalen Wissensbestand. Die Daten werden nicht im Internet überprüft.

Die Spracherkennung beruht auf begrenzten Satzmustern, vor allem auf Deutsch. Freie Formulierungen, mehrdeutige Namen, zusammengesetzte Fragen und nicht erfasste Beziehungen können scheitern. Ein Vergleich ohne ausdrücklich genannte Werke gilt nur innerhalb der erfassten Gruppe. Aus einem Stadtnamen leitet R9 ohne passenden Eintrag kein Land ab. Jahresrechnungen beziehen sich auf Jahreszahlen, nicht auf exakte Tagesabstände. Das Paket enthält kein generatives Sprachmodell.
