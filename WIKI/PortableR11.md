# R11 · Potenzgesetze in gemischten Messreihen

[Forschungsbericht R9 bis R12](./ForschungsberichtR9R12.md) · [Installation](./Installation.md) · [Prüfsummen](./BuildAndRelease.md)

## Einstieg

Entpacke das vollständige Paket in einen neuen Ordner. Schließe vor einem Umzug alle Nova-Fenster und kopiere bei Bedarf den alten Ordner userdata neben die neue START.cmd. Behalte das Original als Sicherung. Starte zuerst START.cmd --check in der Windows-Eingabeaufforderung.

Für die erste Messreihe nutze eine frische Kopie ohne alte MixF-Einträge. Kopiere R11-Test/01-Mix.txt vollständig und gib in Nova Shell paste ein. Prüfe die Vorschau und bestätige mit alle. Wiederhole das mit 02-Pruefung.txt. Der erste Block schreibt 16 Objekte, der zweite fünf weitere. Die Dateien stehen im Ordner Nova-shell/R11-Test.

## Befehle

```text
atheria discover MixF
atheria summary MixF
atheria discover MixF --power Y X
mycelia validate MixF
atheria history MixF
```

discover speichert einen neuen Ausgangslauf. Führe diesen Befehl für eine saubere Gegenprobe vor dem Einspielen der zweiten Datei aus. validate nutzt den jüngsten Ausgangslauf oder eine angehängte Laufnummer. Die Suche mit --power erwartet zuerst die Zielgröße Y und danach die Eingabe X. Die ältere symbolische Suche mit --target ist ein separates Verfahren.

## Methode und Grenzen

R11 sucht im Logarithmus der positiven Werte nach Geraden log(Y) = log(c) + p log(X). Ein deterministisch begrenzter Vergleich von Punktpaaren liefert Startgruppen. Anschließend wechseln Neuzuordnung und lineare Anpassung. R11 bevorzugt einen gemeinsamen Exponenten, wenn dessen logarithmischer RMS-Fehler höchstens 0,003 oder höchstens das 1,15-Fache des Fehlers mit getrennten Exponenten beträgt.

Die automatische Suche prüft bei höchstens acht verwendbaren numerischen Spalten die Paare in alphabetischer Richtung. Mit --power lässt sich die Richtung festlegen. Pro Paar gelten 10 bis 1500 Messungen, zwei bis fünf Gruppen, mindestens fünf Beobachtungen und vier verschiedene X-Werte je Gruppe. Die X-Bereiche müssen sich überlappen. Eng benachbarte, stark verrauschte oder schlecht besetzte Gruppen können unentdeckt bleiben. Ein leeres Ergebnis lässt die Gruppenzahl offen.

In research.regimes kennzeichnet family power_mixture das neue Verfahren. Die Komponenten sind ab 1 aufsteigend nach c nummeriert. members enthält die zugeordneten Objekte, unassigned die übrigen. loo_log_rmse prüft das Weglassen einzelner Punkte bei festgehaltener Einteilung. Das Verfahren ist explorativ. Die Grenzen sind Heuristiken, keine statistischen Konfidenzintervalle.

Die Prüfung neuer Paare verwendet die gespeicherten Koeffizienten. Eine Zuordnung verlangt einen absoluten Log-Fehler bis 0,035. matched, ambiguous und outside unterscheiden eindeutige, mehrdeutige und fehlende Zuordnungen. extrapolated markiert eindeutige Treffer außerhalb des beobachteten X-Bereichs. changed und unavailable weisen auf veränderte oder fehlende Daten hin. Die Prüfung benötigt X und Y. Sie prognostiziert die Klasse eines Objekts nicht allein aus X.

## Experiment F

Quelle der mittleren Bahnelemente in km und Tagen ist https://ssd.jpl.nasa.gov/sats/elem/ . In die Suche gehen ausschließlich neutrale IDs, X und Y ein. Die Zuordnung zu den Planeten erfolgt beim Abgleich mit der Referenz.

Jupiter umfasst 01, 03, 04, 09, 10, 13, 15 und 16. Saturn umfasst 02, 05, 06, 07, 08, 11, 12 und 14. Der gemeinsame Exponent beträgt im Linux-Test rund 1,500737. Die Gegenprobe enthält Himalia (17), Methone (18), Elara (19), Phoebe (20) und einen künstlichen Fremdpunkt (21). Erwartet werden zwei Treffer je Gruppe und ein Fremdpunkt. Diese Prüfdaten sind Teil der Regressionstests.

## Testumfang

119 Linux-Tests, 250 zusätzliche Läufe und Windows-Sandbox-Protokolle der Versuche F und G. Die dort gemessenen Grenzen sind im Forschungsbericht dokumentiert.
