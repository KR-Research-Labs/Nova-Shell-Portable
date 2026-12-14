# Nova Shell Portable R10 · 0.8.32 für Windows x64

## Einstieg

Entpacke die vollständige R10-ZIP in einen neuen, beschreibbaren Ordner. Schließe vor einem Umzug alle Nova-Fenster und kopiere bei Bedarf den gesamten alten Ordner `userdata` neben die neue `START.cmd`. Behalte das Original als Sicherung. Die Sandbox verwirft beim Schließen alle nur dort gespeicherten Dateien.

Starte in der Windows-Eingabeaufforderung im Ordner Nova-shell zuerst `START.cmd --check`, danach `START.cmd`. Die folgenden Befehle gehören in die laufende Nova Shell. Die Laufnummern gelten nur als Beispiel.

```text
doctor json
atheria discover Messreihe | py basis = _
atheria summary Messreihe
py print(basis['research']['models'])
```

Entdecke Modelle zunächst nur mit Trainingsobjekten einer Klasse. Jedes Objekt braucht einen eigenen Namen, eine Eigenschaft Typ mit demselben Klassennamen und numerische Messwerte. Merke dir die ID. Ergänze danach neue Objekte. Mit der ID des ersten Laufs, hier beispielhaft 1, prüfst du genau diese Modelle.

```text
mycelia validate Messreihe 1 | py pruefung = _
mycelia summary Messreihe
py print(pruefung['research_checks'])
atheria summary Messreihe 1
```

Beide Befehlsnamen unterstützen discover, validate, history und summary. Ohne Nummer nutzt validate die jüngste Entdeckung der Klasse. summary liest den letzten Lauf oder die angegebene ID, ohne einen neuen Lauf zu erzeugen. history liefert alle Protokolle. Alte R9-Läufe bleiben als legacy lesbar. Für neue Modelltypen ist ein neuer Entdeckungslauf nötig.

## Messserie B wiederholen

Der Ordner R10-Test enthält zwei reine Befehlsdateien mit eigenen Objekt- und Klassennamen. Verwende ein Profil, in dem FeldtestR10 noch nicht existiert. Die Dateien ergänzen den lokalen Datenspeicher. Kopiere jeweils eine Datei und gib in Nova Shell `paste` ein. Kontrolliere die Vorschau und bestätige mit `alle`.

1. 01-MessserieB.txt umfasst 229 Befehle. Zwölf Objekte bilden die Basis. In der Zusammenfassung stehen unter anderem B02 = B01², B04 entsprechend 2 hoch B03, B06 = 11 + 3 B01 + 2 B05 und B08 ungefähr 3,95 B07. Zwei Gruppen zeigen die Verhältnisse 3 und 6. B15 und B16 sind ausgeschlossen.
2. 02-PruefungB.txt umfasst 77 Befehle mit vier weiteren Objekten. Der Quotient B12 / B11 scheitert, B14 / B13 besteht, B17 / B01 bleibt wegen einer Lücke offen. Die beiden Verhältnisgruppen decken alle vier vollständigen Paare ab.

Ein wiederholter Durchlauf mit bereits gespeicherten Prüfobjekten vermischt die Stichproben. Bei Bedarf die ursprüngliche Basis über ihre ID prüfen. Der Test ist eine synthetische Regression. Seine Messwerte waren während der Entwicklung bekannt.

## Zielsuche mit zurückgehaltenen Daten

Die gezielte Variante nimmt eine vollständige Zielspalte und eine bis fünf verschiedene Eingabespalten entgegen. Bei Leerzeichen Namen in Anführungszeichen setzen. Beispiel für eine eigene Messreihe mit 24 bis 1000 Objekten.

```text
atheria discover Messreihe --target Kosten Gewicht Strecke Zeit | py modell = _
atheria summary Messreihe
py print(modell['research'])
```

Der Zusatz --target aktiviert eine getrennte Auswertung im Feld research. Vor der Formelsuche reserviert R10 ein Fünftel der nach Namen sortierten Zeilen, mindestens sechs. Die zufällige Aufteilung mit Startwert 1729 bleibt reproduzierbar. Die klassische exakte Auswertung im separaten Feld models verwendet weiterhin alle Zeilen. Die Zielsuche liest daraus keine Modelle. Die Eignung und Vollständigkeit der Spalten wird vor dem Aufteilen geprüft. Für eine unabhängige Gegenprobe neue Objekte erst nach discover hinzufügen.

- Alle Teilmengen der gewählten Eingaben konkurrieren in linearen Modellen. Einzeleingaben erlauben auch Polynome bis Grad fünf. Genauere Details zu den Funktionen und zur Fehlerberechnung stehen weiter unten.
- Die symbolische Regression baut Ausdrucksbäume aus Addition, Subtraktion, Multiplikation und Division auf. Sie kombiniert Teilbäume bis zu drei Rechenoperationen, hält bis zu 60 Zwischenformen pro Größe und passt Steigung und Achsenabschnitt an. Sie wertet nur definierte Operationen aus. Sie führt keine Formel als Programmcode aus. Der Filter für neue Ausdrücke verlangt einen absoluten Korrelationsbetrag von mindestens 0,988 auf den Entwicklungsdaten. Die Suche ist begrenzt und unvollständig.
- Nach der internen Kreuzvalidierung gewinnt das einfachste konkurrenzfähige Modell. Die Bewertungsgröße selection_error ist durchgängig der normierte quadratische Vorhersagefehler mit gezogener Wurzel. Die robuste Vorauswahl hat zusätzlich ein eigenes Median-Kriterium. Nur der Sieger wird an den zurückgehaltenen Zeilen bewertet. Bis 0,20 normiertem Fehler gilt holdout_passed, sonst holdout_failed. Für robuste Modelle zählt hier der skalierte Medianfehler. Eine gescheiterte Prüfung führt zu keiner Nachanpassung. Die Fehlermaße sind keine Wahrscheinlichkeiten.
- Bei einer Eingabe ohne passenden Einzelkandidaten sucht R10 zwei oder drei Geraden mit eigenen Achsenabschnitten und Steigungen. Nach der Initialisierung durch Geraden aus Punktepaaren wechseln Zuordnung und Ausgleichsrechnung. Jede Gruppe braucht mindestens vier Entwicklungswerte und mindestens 15 Prozent der Entwicklungsdaten. Die Zuordnung prüft die Streuung je Gruppe mit einer heuristischen Obergrenze. Mehrdeutige Zuordnungen bleiben sichtbar. Die interne Gegenprobe setzt voraus, dass jeder Prüfpunkt zu mindestens einer Gruppe passt. Andernfalls bleiben die Geraden als unbestätigt sichtbar. Die Prüfung verwendet beide Messwerte. Sie ist keine Vorhersage einer unbekannten Gruppenzugehörigkeit.
- Für reguläre Regressionen enthält fitted_ci95 das bedingte Konfidenzintervall des angepassten Funktionswerts. interval gilt für eine einzelne neue Beobachtung. Bei logarithmiertem Ziel ist der rücktransformierte Funktionswert der geschätzte Median unter der Lognormalannahme. Die Intervalle berücksichtigen keine Unsicherheit über die Wahl der Modellfamilie.

### Formelsuche direkt ausprobieren

03-Formelsuche.txt legt 32 neue Objekte der Klasse FormeltestR10 an. 162 Befehle ergeben eine verschachtelte Formel. 04-Gegenprobe.txt ergänzt vier Objekte in 22 Befehlen. Beim letzten Messwert wurde gezielt eine Abweichung von 150 eingefügt. Mit `py print(gegen['research_checks'])` sind die einzelnen Vorhersagen sichtbar. Beide Dateien lassen sich unabhängig vom ersten Testpaar verwenden.

### Testumfang

START.cmd --check enthält die 17 Zielprüfungen in portable_goals_test.py. Der zusätzliche Belastungstest mit 200 synthetischen Fällen läuft unter Windows im entpackten Ordner in der normalen Eingabeaufforderung mit `runtime\python.exe portable_stress_r10.py`. Er verwendet keinen Benutzerspeicher. Bei einem der 40 Versuche mit zwei verrauschten Populationen blieb ein Prüfpunkt außerhalb beider Bänder. Die Geraden wurden geschätzt und als unbestätigt markiert.

## Automatische Suche ohne Zielvorgabe

Die bisherige exakte Suche rechnet mit Brüchen und bleibt in models und checks erhalten. Vollständige Spalten werden in kompatible Basiseinheiten überführt. Eine fehlende oder widersprüchliche Beobachtung schließt die ganze betroffene Spalte aus. Unter skipped steht der Grund. Numerische Eingaben akzeptieren bis zu 15 Nachkommastellen.

Ohne --target verwendet das Feld research explorative Gleitkomma-Schätzungen. Pro Ziel und Eingabemenge konkurrieren proportionale und lineare Modelle, Polynome bis Grad drei, Logarithmus, Exponential- und Potenzfunktionen sowie eine robuste Gerade nach Theil-Sen. Die begrenzte symbolische Suche verknüpft zwei Eingaben über eine gewichtete Summe, Produkt oder Quotient mit Skalierung und Offset. Es gibt keine freie Formelerzeugung. Bekannte exakte Paare werden bei der direkten Suche übersprungen. Umkehrungen und algebraisch abhängige Formeln können gleichzeitig erscheinen. Keine Formel belegt Kausalität.

Vier deterministische Faltungen teilen die nach Namen sortierten Objekte mit Startwert 103 auf. Jeder Teil wird einmal vorhergesagt. cv_rmse ist der Fehler in der Zieleinheit. cv_error teilt ihn durch die Standardabweichung des Ziels. Die robuste Variante verwendet stattdessen den Median der absoluten Fehler relativ zur Medianabweichung. Beide dienen der Zulassung. Beim Vergleich konkurrierender Modelle gilt für alle derselbe normierte RMSE. Die Suche lässt Werte bis 0,15 zu, mit zwei Eingaben bis 0,05. Bei praktisch exaktem Treffer gilt eine Grenze von 1e-9. Sonst bevorzugt sie im Bereich bis zum 1,4-fachen des besten Fehlers weniger Parameter. Eine zweite Eingabe muss bei vorhandenem Einzelmodell den Fehler mehr als halbieren. Die Grenzwerte sind Heuristiken. Modellauswahl und Fehlerangabe verwenden dieselben Faltungen. Getrennte Prüfdaten sind entscheidend.

Die Suche umfasst 8 bis 5000 Objekte und höchstens 32 vollständige Spalten. Je Parameter sind mindestens drei Zeilen nötig. Bis zu 18 variable Spalten und 1000 Objekte erlauben die Zweieingangssuche. Theil-Sen ist auf 256 Zeilen begrenzt. Konstante und betragsmäßig über 1e30 liegende Spalten sind ausgeschlossen. Ungültige Logarithmen, Division durch null und Rangmängel führen zum Verwerfen des jeweiligen Fits. Ein leerer Bericht schließt andere Zusammenhänge nicht aus.

## Unsicherheit und Gegenproben

- Die Prüfung verwendet gespeicherte Koeffizienten mit voller Genauigkeit. Die Formeln in der Anzeige sind gerundet. Bei Potenz- und Exponentialmodellen beziehen sich die Koeffizienten auf den logarithmierten Zielwert. Rücktransformation liefert eine Schätzung des bedingten Medians bei normalverteilten Log-Fehlern.
- coefficient_ci95 und interval verwenden gerundete konservative t-Quantile für Koeffizienten und einzelne neue Beobachtungen. Die nominellen 95 % setzen ein vorab festgelegtes, richtig spezifiziertes Modell mit unabhängigen normalverteilten Fehlern gleicher Varianz auf der Anpassungsskala voraus. Die Suche über viele Formeln und die Auswahl am selben Datensatz schränken diese Interpretation ein. Es gibt keine Korrektur für multiples Testen.
- Bei robusten Geraden kennzeichnet outliers auffällige Residuen oberhalb von fünf skalierten Medianabweichungen. MAD_band ist ein heuristischer Bereich von drei skalierten Medianabweichungen. Er enthält keine 95-Prozent-Garantie.
- within_band und outside_band beschreiben die Lage neuer Beobachtungen. Eine einzelne Überschreitung widerlegt kein statistisches Gesetz. extrapolated zeigt Eingaben außerhalb der einzelnen Trainingsbereiche an. Unvollständige oder geänderte Daten führen bei Schätzungen zu inconclusive.
- regimes trennt zwei klar getrennte Gruppen von Quotienten anhand der größten Lücke. Jede Gruppe braucht mindestens drei verschiedene Eingangswerte und mindestens drei Beobachtungen. regime_checks prüft die Verträglichkeit neuer vollständiger Paare mit den Gruppen. Die Klasse lässt sich daraus vorab nicht bestimmen.
- independent_validation bleibt false. Herkunft, zeitliche Abhängigkeit und Unabhängigkeit neuer Daten muss der Versuchsaufbau klären.


## Archiv älterer Revisionen

# Nova Shell Portable 0.8.32 R9a für Windows x64

R9a enthält den Eingabefix. START.cmd --check testet auch gemischte Blöcke mit chat und derive. R9a-Weberei.txt enthält nur Befehle für ein frisches Testprofil. Die Trainingsbefehle ändern den Wissensspeicher.

## R9a – Beziehungen entdecken und prüfen

R9a vergleicht numerische Eigenschaften innerhalb einer expliziten Klasse. Die Befehle funktionieren offline. Atheria stellt die Fakten bereit. Die Mycelia-Laufzeit verwendet eine deterministische mathematische Auswertung. Die Fitness einer Agentenpopulation entscheidet dabei nicht über die Gültigkeit einer Gleichung. Die Befehle `discover`, `validate` und `history` sind über beide Namen verfügbar.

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
* Neue Namen allein garantieren keine unabhängige Stichprobe. Deshalb bleibt `independent_validation` auf false. Dokumentiere die Herkunft neuer Daten separat. R9a fügt abgeleitete Aussagen nicht automatisch dem Training hinzu.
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

* **Gruppen** nutzen die Eigenschaften Typ, Klasse oder Objekttyp. Verwende möglichst den Singular. R9a erkennt eine Auswahl regelmäßiger deutscher Pluralformen. Bei einem fehlenden Messwert, konkurrierenden Werten oder einer abweichenden Gruppengröße bleibt das Ergebnis offen. Gleichstände bei Minima und Maxima zeigen alle Gewinner.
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

Entpacke die Vollversion in einen neuen, beschreibbaren Ordner. Schließe vor dem Umzug alle Nova-Prozesse. Kopiere den vollständigen Ordner `userdata` aus R8 neben die neue `START.cmd`. Behalte den alten Ordner als Sicherung. Übertrage eigene Projektdateien separat. Starte `START.cmd --check` in der Windows-Eingabeaufforderung, danach `START.cmd`. In Nova Shell zeigt `doctor json` die Revision R9a an.


## Mehrere Befehle einfügen

Kopiere den gesamten Block im Browser. Tippe danach in Nova Shell von Hand `paste` und drücke Enter. Windows muss die Zwischenablage in der jeweiligen Sitzung bereitstellen. R9a liest nur auf diese ausdrückliche Eingabe hin den Unicode-Text aus. Prüfe die nummerierte Vorschau. Die Befehle können Code ausführen.

- Enter führt den jeweils nächsten Befehl aus.
- `alle` führt den Rest nacheinander aus. Ein gemeldeter Shell-Fehler verwirft den verbliebenen Block.
- `q` oder Strg+C verwirft den Rest.
- `paste text` sammelt manuell eingefügte Zeilen bis zu einer eigenen Zeile mit `.end`. Leere Zeilen werden übersprungen. Eingerückte Fortsetzungen von Python-Befehlen bleiben zusammen.
- Bei normalem Einfügen per Strg+V entscheidet der Konsolenhost über Zeilenumbrüche. R9a kann direkt aneinandergeklebte, einfache Fragen wie `atheria chat A?atheria chat B?` erkennen. Für gemischte Befehle und Zitate verwende `paste`.

Im separaten Sandbox-Paket startet `R9a-Offline.cmd` ohne Netzwerk und ohne Umleitung der Zwischenablage. `R9a-Offline-Zwischenablage.cmd` erlaubt Host und Gast den Austausch über die Zwischenablage, lässt das Netzwerk abgeschaltet und bindet den Eingabeordner schreibgeschützt ein.

## Fakten anzeigen und abfragen

`atheria facts` listet die erkannten Fakten mit Entität, Eigenschaft, Wert, Typ und Quellfrage. `atheria facts Jikji` grenzt die Anzeige ein. R9a bildet den Index beim Laden und nach dem Training aus den QA-Daten. Er benötigt keine separate Datenbank. Die allgemeine assoziative Suche aus R5 bleibt für andere Fragen aktiv.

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

Die Differenz beträgt 55 MHz. R9a kann auch zwischen MHz und kHz umrechnen. Widersprüchliche Werte für dieselbe Eigenschaft erfordern eine Klärung.

```text
atheria train qa --question "Wann wurde Aster gegründet?" --answer "1942"
atheria train qa --question "Wann wurde Vega gegründet?" --answer "1999"
atheria chat Was wurde früher gegründet, Aster oder Vega?
atheria explain Wie viele Jahre liegen zwischen der Gründung von Aster und Vega?
```

Die beiden Namen und Jahreszahlen sind fiktive Testdaten. Die Differenz beträgt 57 Jahre. Unterstützt werden unter anderem Muster für Gründungen, Eröffnungen, Entdeckungen, Geburt, Bau, Druck und Komposition. Für eigene Eigenschaften eignen sich die Formen `Welches Merkmal hat Name?` und `Was ist das Merkmal von Name?`.

## Ergebnisse richtig lesen

Bei der Faktensuche steht `retrieval_mode` auf `fact_graph`. Unter `evidence` zeigt `atheria explain` die verwendeten Einträge. `calculation` enthält gegebenenfalls den Rechenweg. Der Wert `score` kennzeichnet bei Fakten die Annahme der Antwort. Er ist kein Maß für die historische Wahrheit. Ein Widerspruch bezieht sich auf den lokalen Wissensbestand. Die Daten werden nicht im Internet überprüft.

Die Spracherkennung beruht auf begrenzten Satzmustern, vor allem auf Deutsch. Freie Formulierungen, mehrdeutige Namen, zusammengesetzte Fragen und nicht erfasste Beziehungen können scheitern. Ein Vergleich ohne ausdrücklich genannte Werke gilt nur innerhalb der erfassten Gruppe. Aus einem Stadtnamen leitet R9a ohne passenden Eintrag kein Land ab. Jahresrechnungen beziehen sich auf Jahreszahlen, nicht auf exakte Tagesabstände. Das Paket enthält kein generatives Sprachmodell.
