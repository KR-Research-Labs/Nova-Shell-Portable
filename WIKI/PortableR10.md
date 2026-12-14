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
