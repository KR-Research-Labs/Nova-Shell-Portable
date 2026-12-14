# Nova Shell Portable R12 · Dimensionsanalyse

[Forschungsbericht R9 bis R12](./ForschungsberichtR9R12.md) · [Installation](./Installation.md) · [Prüfsummen](./BuildAndRelease.md)

## Start und Übernahme

Entpacke die Vollversion in einen neuen beschreibbaren Ordner. Schließe vor einem Umzug alle Nova-Fenster und kopiere bei Bedarf den bisherigen Ordner userdata neben die neue START.cmd. Behalte das Original als Sicherung. Starte in der Windows-Eingabeaufforderung START.cmd --check und anschließend START.cmd. Prüfe mit doctor json die Revision R12.

## Erster Versuch

Kopiere den gesamten Inhalt von R12-Test/Hubwerk.txt und gib paste in Nova Shell ein. Prüfe die Vorschau und bestätige mit alle. Dieser Versuch legt drei synthetische Objekte an. Die letzten fünf Befehle kannst du anschließend einzeln wiederholen.

```text
atheria dimension Hubwerk Arbeit = Kraft * Hub
mycelia dimension Hubwerk Leistung = Arbeit / Zeit
atheria dimension Hubwerk Arbeit = Leistung + Zeit
atheria dimension Hubwerk Arbeit = Leistung
atheria dimension Hubwerk Hub = sqrt(Hub^2)
```

Die erste, zweite und fünfte Formel sind dimensionsverträglich. Die dritte addiert Leistung und Zeit. Die vierte benötigt einen zusätzlichen Faktor der Dimension Zeit. required_factor zeigt dafür s. Der Befehl überprüft die Dimensionsgleichheit der angegebenen Formel. Er führt keine numerische Prüfung der Messwerte durch. Eine dimensionsrichtige Formel kann empirisch falsch sein.

## Automatische Suche

Kopiere R12-Test/Pruefstand.txt in einer frischen Testgruppe über paste. Die 30 synthetischen Messpunkte beschreiben ein ideales elektrisches Beispiel. R12 reserviert sechs Punkte zur Prüfung. Kleine numerische Abweichungen von null sind möglich.

```text
atheria discover Pruefstand --target P U I | py audit12 = _
atheria summary Pruefstand
atheria dimension Pruefstand P = U * I
atheria dimension Pruefstand P = U + I
```

Die symbolische Suche prüft Zwischenausdrücke vor der Bewertung. Sie verwirft Summen und Differenzen bekannter ungleicher Dimensionen sowie nicht umgerechnete Summanden mit unterschiedlicher Skala. rejected_operations zählt verworfene Rechenschritte einschließlich mehrfach untersuchter Varianten. Die Suche ist begrenzt und liefert keinen Vollständigkeitsbeweis.

## Ausgaben lesen

compatible bedeutet Dimensionsgleichheit. incompatible bedeutet einen Konflikt in der geschriebenen Formel. unknown kennzeichnet fehlende oder unbekannte Einheiten. Regressionen dürfen dimensionsbehaftete Faktoren haben. requires_units weist darauf hin. factor_dimensions enthält die Dimensionen der multiplikativen Faktoren, offset_dimension die eines additiven Grundwerts. Bei Potenzmodellen gilt die Angabe für den geschätzten Exponenten. Die Einheit eines Koeffizienten ist keine Aussage über seine physikalische Ursache. reference_required weist auf eine notwendige Normierung bei logarithmischen oder exponentiellen Modellen hin.

## Schreibweise und Grenzen

Verwende Feldnamen ohne Leerzeichen und mit passender Großschreibung. Unterstützt sind Klammern, +, -, *, /, ^ mit festem Zahlenexponenten, sqrt, log, ln, exp, sin und cos. Einheiten gehören an die Zahlenwerte der Trainingsdaten. Eingaben ohne Einheit bleiben unbekannt. Für ausdrücklich dimensionslose Werte eignet sich ratio. Prozent ist dimensionslos mit Skala 0,01.

Beispiele sind kg, m, s, A, K, mol, cd, Hz, N, Pa, J, W, V, Ω, Ohm, F, C, m/s², kg/m^3 und kWh. In Einheiten werden Multiplikation und Division von links nach rechts gelesen. Schreibe Produkte ohne Leerzeichen und mit Stern. Für negative Potenzen etwa s^-2 verwenden. C ist Coulomb. Celsius und Fahrenheit mit verschobenem Nullpunkt werden nicht umgerechnet. Die Dimensionen werden in SI-Basen und einer zusätzlichen Datenachse B angezeigt. Messwerte und Fitkoeffizienten beziehen sich weiterhin auf die Spalteneinheiten, etwa g für Masse. Prüfe dazu measurements und units.

Die Linux-Prüfung erfolgte mit Python 3.12. Die R12-Versuche Hubwerk und Prüfstand bestanden unter Windows. Der vollständige Selbsttest in der Windows Sandbox bestand alle 26 Prüfbereiche, darunter 126 automatisierte Tests in zwölf Testsuiten.

[Windows-Selbsttest](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r12/R12-Windows-Selbsttest.txt)
