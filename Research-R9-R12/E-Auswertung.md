# Versuch E · Saturnmonde und das dritte Keplersche Gesetz

## Reproduktion in Nova Shell Portable R10

Eine frische Klasse RealR10E verwenden. Die beiden Befehlsdateien ergänzen das aktive Profil. Zuerst E-01-Training.txt kopieren, in der Nova Shell paste eingeben und die 56 Befehle nach Kontrolle mit alle ausführen. Erst danach E-02-Pruefung.txt mit 18 Befehlen auf dieselbe Weise ausführen. Nach dem Eintragen der Prüfdaten keine neue Modellwahl für diesen Vergleich starten.

## Daten und Aussagekraft

Quelle [NASA/JPL, Planetary Satellite Mean Elements](https://ssd.jpl.nasa.gov/sats/elem/), Saturn, Ephemeriden SAT441 und SAT415. X ist die große Halbachse in Kilometern, Y die siderische Umlaufzeit in Tagen. Die Tabelle gibt mittlere Bahnelemente aus Ephemeriden an. Die beiden Spalten sind keine unabhängig erhobenen Rohmessungen. Die Umlaufzeiten wurden unverändert übernommen. Die Versuchsplanung kannte das [dritte Keplersche Gesetz](https://science.nasa.gov/learn/basics-of-space-flight/chapter3-3/). Die Shell erhielt nur Objektkennung, Klasse, X und Y.

Alle 23 benutzten Wertepaare wurden gegen die Tabelle geprüft. Einige Bahnen haben fast gleiche Radien. Die Aufteilung wurde vor dem ersten Lauf festgelegt. Die Prüfung neuer Tabellenzeilen zeigt die Vorhersageleistung innerhalb dieses Datensatzes. Sie ist kein unabhängiger physikalischer Beweis.

## Ergebnis für Y aus X

Der unveränderte Python-Code der veröffentlichten R10 lief unter Linux in einem temporären Profil. Das Potenzmodell mit 18 Trainingsobjekten ergibt Y = 1,190744741 · 10⁻⁸ · X^1,499244273. Der theoretische Vergleichswert 1,5 liegt im bedingten 95-%-Intervall von 1,497229 bis 1,501260. Die Modellwahl sowie Abhängigkeiten zwischen Bahnelementen sind darin nicht berücksichtigt.

| Prüfmond | X in km | JPL in Tagen | R10 in Tagen | Absoluter relativer Fehler |
|---|---:|---:|---:|---:|
| Enceladus | 238400 | 1.370218 | 1.373138 | 0.2131 % |
| Rhea | 527200 | 4.517503 | 4.512919 | 0.1015 % |
| Titan | 1221900 | 15.945448 | 15.913732 | 0.1989 % |
| Iapetus | 3561700 | 79.331002 | 79.132231 | 0.2506 % |
| Aegaeon | 167500 | 0.808115 | 0.808897 | 0.0967 % |

Alle fünf Perioden liegen im jeweiligen Vorhersageintervall. Der mittlere absolute prozentuale Fehler beträgt 0,1722 %. Iapetus liegt mit 3.561.700 km außerhalb der bis 1.481.500 km reichenden Trainingsdaten. Seine vorhergesagte Periode liegt rund 4 Stunden und 46 Minuten unter dem Tabellenwert.

## Empfindlichkeit gegenüber Hyperion

In einem zweiten leeren Profil entfielen nur die drei Trainingsbefehle für R10ENr07. Die fünf Prüfobjekte blieben gleich. Mit 17 Trainingsobjekten ergab sich ein Exponent von 1,497986584 und ein mittlerer absoluter prozentualer Fehler von 0,3150 %. Alle fünf Werte lagen erneut im jeweiligen Intervall. Der größte Trainingsradius betrug jetzt 377.700 km. Die Extrapolation ist damit erheblich weiter. Der zweite Lauf ist eine Sensitivitätsanalyse an denselben Prüfdaten.

## Zuordnung der anonymisierten Eingaben

| Kennung | Mond | JPL-Code | Ephemeride | Teilmenge |
|---|---|---:|---|---|
| R10ENr01 | Mimas | 601 | SAT441 | Training |
| R10ENr02 | Enceladus | 602 | SAT441 | Prüfung |
| R10ENr03 | Tethys | 603 | SAT441 | Training |
| R10ENr04 | Dione | 604 | SAT441 | Training |
| R10ENr05 | Rhea | 605 | SAT441 | Prüfung |
| R10ENr06 | Titan | 606 | SAT441 | Prüfung |
| R10ENr07 | Hyperion | 607 | SAT441 | Training |
| R10ENr08 | Iapetus | 608 | SAT441 | Prüfung |
| R10ENr09 | Helene | 612 | SAT441 | Training |
| R10ENr10 | Telesto | 613 | SAT441 | Training |
| R10ENr11 | Calypso | 614 | SAT441 | Training |
| R10ENr12 | Methone | 632 | SAT441 | Training |
| R10ENr13 | Polydeuces | 634 | SAT441 | Training |
| R10ENr14 | Janus | 610 | SAT415 | Training |
| R10ENr15 | Epimetheus | 611 | SAT415 | Training |
| R10ENr16 | Atlas | 615 | SAT415 | Training |
| R10ENr17 | Prometheus | 616 | SAT415 | Training |
| R10ENr18 | Pandora | 617 | SAT415 | Training |
| R10ENr19 | Pan | 618 | SAT415 | Training |
| R10ENr20 | Pallene | 633 | SAT415 | Training |
| R10ENr21 | Daphnis | 635 | SAT415 | Training |
| R10ENr22 | Anthe | 649 | SAT415 | Training |
| R10ENr23 | Aegaeon | 653 | SAT415 | Prüfung |
