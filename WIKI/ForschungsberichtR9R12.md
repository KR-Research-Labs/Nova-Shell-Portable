# Vom Gegenbeispiel zur Dimensionsprüfung

Wissenschaftlicher Projektbericht zu Nova Shell Portable 0.8.32, R9 bis R12 · KR Research Labs · 14. Dezember 2026

[Versuchsdaten und Skripte](https://github.com/KR-Research-Labs/Nova-Shell-Portable/tree/v0.8.32-r12/Research-R9-R12) · [Software und Prüfsummen](./BuildAndRelease.md) · [R12-Anleitung](./PortableR12.md)

## Kurzfassung

Kann eine lokale Shell aus tabellarischen Beobachtungen prüfbare Zusammenhänge ableiten und erkennen, wo diese scheitern? Vier Entwicklungsstufen beantworten verschiedene Teile dieser Frage. R9 trennt durch eine gezielte Gegenprobe drei zunächst gleich gut passende Hypothesen. R10 schätzt aus 18 Mondbahnen einen Exponenten von 1,49924 und erreicht bei fünf weiteren Monden einen mittleren absoluten prozentualen Fehler von 0,1722 %. R11 trennt zwei Bahnsysteme und rekonstruiert drei synthetische Kennlinien. R12 verwirft bei der symbolischen Suche Rechenschritte, die bekannte Dimensionen verletzen.

Der stärkste Einwand gegen eine allgemeine Erfolgsquote kommt aus einer zusätzlichen Rauschstudie. Bei einer logarithmischen Standardabweichung von 0,006 gelang die vollständige Dreiteilung in 200 von 200 Läufen. Bei 0,020 gelang sie in 9 von 200. Die Einteilung ist empfindlicher als der einzelne erfolgreiche Blindversuch vermuten lässt. Die Ergebnisse beziehen sich auf die dokumentierten Daten, Suchräume und Toleranzen.

## 1. Fragestellungen und Versuchsdesign

| Revision | Prüfbare Frage | Erfolgskriterium |
|---|---|---|
| R9 und R9a | Reicht eine neue Beobachtung, um konkurrierende exakte Modelle zu trennen? | Widersprochene Gleichungen werden ausgewiesen, die Ausgangsdaten bleiben überprüfbar. |
| R10 | Sagt ein ausgewähltes Modell neue Zielwerte voraus? | Fehler und Intervallabdeckung werden auf zurückgehaltenen Zeilen gemessen. |
| R11 | Lassen sich gemischte Potenzfunktionen ohne bereitgestellte Klassenlabels rekonstruieren? | Die geschätzten Mengen entsprechen den Referenzmengen bis auf ihre Reihenfolge. |
| R12 | Kann die Suche physikalisch unzulässige Zwischenterme erkennen? | Bekannte Dimensionskonflikte werden ausgeschlossen. Unbekannte Einheiten bleiben offen. |

Atheria erfasst Objekte und Eigenschaften. Die über Atheria und Mycelia erreichbare Auswertung verwendet denselben mathematischen Code. Zwei Befehlsnamen liefern deshalb keine zwei unabhängigen Bestätigungen. Für diese Versuche war kein Sprachmodell erforderlich. Die Versuchsplanung gab die Spalten, Objektklassen und zulässigen Funktionsfamilien vor.

Wir unterscheiden drei Arten von Evidenz. Erstens prüfen automatisierte Tests das erwartete Verhalten des Programms. Zweitens vergleichen Modellversuche Vorhersagen oder Zuordnungen mit zuvor getrennten Daten. Drittens untersucht die Rauschstudie die Empfindlichkeit gegenüber einer kontrollierten Störung. Diese Fallzahlen haben verschiedene Nenner und werden nicht zu einer Gesamtgenauigkeit addiert.

## 2. R9 und R9a – Hypothesen durch Gegenbeispiele trennen

Im Webstuhlversuch wurden Längen in Meter und Leistungen in Watt umgerechnet. S bezeichnet die Spulenzahl, G den Garnverbrauch in Metern und P die Leistung in Watt. Der vierte Webstuhl kam erst nach dem Speichern der drei Ausgangsobjekte hinzu.

| Objekt | S | G in m | P in W | Rolle |
|---|---:|---:|---:|---|
| Atlas | 24 | 1.200 | 4.000 | Anpassung |
| Meridian | 48 | 2.400 | 6.500 | Anpassung |
| Phoenix | 72 | 3.600 | 9.000 | Anpassung |
| Titan | 100 | 4.200 | 10.250 | Gegenprobe |

Auf den ersten drei Zeilen gilt G = 50 S. Daher erzeugen beide linearen Leistungsmodelle genau dieselben Zahlen. Ein Korrelationskoeffizient von 1 löst diese Mehrdeutigkeit nicht auf. Titan durchbricht die Kopplung der Eingaben.

| Hypothese | Erwartung für Titan | Beobachtung | Befund |
|---|---:|---:|---|
| G / S = 50 | 50 m je Spule | 42 m je Spule | widerlegt |
| P = (625/6) S + 1.500 | 11.916,67 W | 10.250 W | widerlegt |
| P = (25/12) G + 1.500 | 10.250 W | 10.250 W | vereinbar |

Beim zweiten Modell beträgt das Residuum Beobachtung minus Vorhersage −1.666,67 W. Der in R9 ausgegebene Wert −500/3 ist der am Prüfpunkt implizierte Achsenabschnitt P − (625/6) S. Erst nach Abzug der erwarteten 1.500 W erhält man das Residuum. Diese Unterscheidung ist für die Auswertung alter Protokolle wichtig.

Das verbleibende Modell besteht eine gezielte Gegenprobe. Ein kausaler Einfluss des Garnverbrauchs folgt daraus nicht. Ein weiterer Versuch müsste S und G unabhängig variieren. R9a korrigierte außerdem das Einfügen gemischter Befehlsfolgen. Nach dem Neustart blieben im Windows-Versuch 19 Fakten und die gespeicherte Basis verfügbar.

## 3. R10 – Auswahl, Unsicherheit und Vorhersage

Die automatische Suche bewertet Modellfamilien durch vierfache Kreuzvalidierung. Die gezielte symbolische Suche mit `--target` teilt die Daten zusätzlich vorab in Entwicklungs- und Prüfzeilen auf. Die Entwicklungsdaten bestimmen die Kandidaten. Der interne Prüfsatz kann das ausgewählte Modell zurückweisen. Ein erneuter Versuch nach Einsicht in diese Ergebnisse ist methodisch von einer neuen externen Prüfung zu trennen.

Die Implementierung berechnet bedingte t-Intervalle aus der gewählten Regressionsmatrix. Ein Intervall für den geschätzten Mittelwert und ein Intervall für eine neue Beobachtung beantworten unterschiedliche Fragen. Bei logarithmierter Zielgröße erfolgt die Rücktransformation der Grenzen. Modellwahl, Abhängigkeiten zwischen Zeilen und mögliche systematische Messfehler bleiben zusätzliche Unsicherheiten. Das robuste MAD-Band hat keine garantierte Abdeckung von 95 %.

### 3.1 Symbolische Formel und absichtliche Störung

Für die bekannte Testfunktion fand die Suche `Z = 8 + 2 * (P * (Q + R))`. Die vier neuen Beobachtungen prüften die gespeicherte Gleichung ohne erneute Anpassung.

| Objekt | Prognose | Beobachtung | Residuum |
|---|---:|---:|---:|
| Nr32 | 5.030 | 5.030 | 0 |
| Nr33 | 6.488 | 6.488 | 0 |
| Nr34 | 1.256 | 1.256 | 0 |
| Nr35 | 2.998 | 3.148 | +150 |

Bei Nr35 ergibt sich 8 + 2 × 23 × (20 + 45) = 2.998. Die Abweichung wurde erkannt. Die extrem engen Intervalle der anderen Zeilen spiegeln die fast fehlerfreie synthetische Konstruktion wider. Sie messen keine reale Gerätepräzision.

Der historische R10-Belastungstest umfasste 200 Fälle in fünf Serien. Bei den 40 Geradenmischungen lagen die geschätzten Parameter innerhalb der vorgegebenen Toleranzen. In 39 Fällen ließen sich alle zurückgehaltenen Punkte einer oder mehreren Geraden zuordnen. Beim Startwert 1306 blieb Punkt 55 offen. Die vollständige Abdeckung ist damit ein strengeres Kriterium als die Parameterprüfung.

### 3.2 Versuch E mit Saturnmonden

Die Shell erhielt neutrale Kennungen, die große Halbachse X in km und die Periode Y in Tagen. Die Daten stammen aus mittleren Bahnelementen von JPL. Der Versuchsplan kannte die theoretische Beziehung. R10 wählte aus dem implementierten Suchraum die Funktion `Y = 1,190744741 × 10⁻⁸ × X^1,499244273`. Das bedingte 95-%-Intervall für den Exponenten reicht von 1,497229 bis 1,501260 und enthält 1,5.

| Prüfobjekt | JPL in Tagen | Modell in Tagen | Absoluter relativer Fehler |
|---|---:|---:|---:|
| Enceladus | 1,370218 | 1,373138 | 0,2131 % |
| Rhea | 4,517503 | 4,512919 | 0,1015 % |
| Titan | 15,945448 | 15,913732 | 0,1989 % |
| Iapetus | 79,331002 | 79,132231 | 0,2506 % |
| Aegaeon | 0,808115 | 0,808897 | 0,0967 % |

Der Mittelwert von 100 × |Prognose − Beobachtung| / Beobachtung beträgt 0,1722 %. Alle fünf Werte lagen im jeweiligen Vorhersageintervall. Iapetus liegt außerhalb des Trainingsbereichs. Der absolute Fehler beträgt dort etwa 4 Stunden und 46 Minuten. Nach Entfernen von Hyperion aus dem Training stieg der mittlere Fehler bei denselben fünf Prüfmonden auf 0,3150 %. Damit beeinflusst ein einzelner großer Bahnradius die Extrapolation merklich.

Anschließend wurde die Zweikörpernäherung `GM = 4π² X³ / (86400 Y)²` von Hand vorgegeben. Gegen den DE440-Wert von 37.940.584,8418 km³/s² für das Saturnsystem lag das geometrische Mittel der 18 Schätzungen um 0,1609 % höher. Die mittlere absolute Einzelabweichung betrug 0,4250 %. Die beiden Teilmengen SAT441 und SAT415 zeigten unterschiedliche Vorzeichen (+0,4350 % und −0,1125 %). Fehler heben sich teilweise auf. Unterschiedliche Monde, ähnliche Bahnen, Rundungen und die vereinfachte Dynamik verhindern eine eindeutige Ursachenzuordnung. JPL-Bahnelemente sind bereits modellierte Größen.

## 4. R11 – Gemeinsame und getrennte Potenzgesetze

Die Suche verwendet `ln(Y) = ln(c) + p ln(X)` für positive Messpaare. Sie bildet aus Punktpaaren Kandidaten, ordnet Punkte nach logarithmischem Abstand zu und schätzt die Geraden erneut. Bei ähnlichen Fehlern bevorzugt sie gemeinsame Steigungen. Die Suche unterstützt zwei bis fünf Gruppen. Sie verlangt mindestens fünf Punkte und vier unterschiedliche X-Werte je Gruppe, überlappende X-Bereiche und eine ausreichende Trennung. Das feste Zuordnungsband beträgt 0,035 im natürlichen Logarithmus. Die Prüfung einzelner ausgelassener Punkte hält die Gruppeneinteilung fest.

### 4.1 Versuch F mit zwei Planetensystemen

R10 trennte die ursprünglichen Messpaare nicht. Nach manueller Transformation mit dem Exponenten 1,5 gelang die Trennung. R11 erhielt die 16 ursprünglichen Zahlenpaare und schätzte einen gemeinsamen Exponenten von 1,500736676. Der relative Abstand zu 1,5 beträgt 0,0491 %.

| Gruppe | Vorfaktor für km und Tage | Referenzzuordnung | Neue passende Paare |
|---|---:|---:|---:|
| 1 | 6,3871500 × 10⁻⁹ | 8 von 8 Jupiter | Himalia, Elara |
| 2 | 1,1672611 × 10⁻⁸ | 8 von 8 Saturn | Methone, Phoebe |

Himalia, Elara und Phoebe lagen außerhalb des jeweiligen X-Bereichs. Ein künstliches Paar (400.000, 30) blieb außerhalb beider Gruppen. Die Namen der Planeten wurden erst beim Abgleich ergänzt. Für die Zuweisung eines neuen Paares waren beide Koordinaten bekannt. Die Aufgabe war damit eine Klassifikation anhand von X und Y. Eine Prognose von Y allein aus X würde zusätzlich die Gruppe oder mehrere mögliche Zielwerte erfordern.

### 4.2 Versuch G mit drei synthetischen Kennlinien

Drei idealisierte Audiokompressoren oberhalb ihrer jeweiligen Schwelle wurden durch `Y = c X^p exp(ε)` simuliert. ε ist normalverteilt mit Mittelwert null und Standardabweichung 0,006. Die Shell erhielt keine Gerätenamen. Die Auflösung war vor der Windows-Auswertung durch SHA-256 festgelegt. Die Versuchsplanung selbst kannte die Parameter. Die Daten stammen aus einer Modellfamilie, die R11 ausdrücklich unterstützt.

| Gruppe | c vorgegeben | c geschätzt | p vorgegeben | p geschätzt |
|---|---:|---:|---:|---:|
| 1 | 0,65 | 0,646956 | 0,28 | 0,281405 |
| 2 | 1,60 | 1,603498 | 0,62 | 0,616736 |
| 3 | 4,10 | 4,095898 | 0,93 | 0,932813 |

Alle sechs relativen Parameterfehler lagen unter 0,53 %. In der Anpassung wurden 36 reguläre Punkte richtig gruppiert und die Nummern 06, 11 und 18 ausgesondert. In der späteren Gegenprobe passten zwölf neue Punkte zur vorgesehenen Gruppe. Die Nummern 41 und 43 wurden abgewiesen. Nummer 46 war eine Extrapolation. Die Windows- und Linux-Zuordnungen stimmten überein. Geringe Unterschiede der letzten Gleitkommastellen beeinflussten diese Entscheidungen nicht.

Die Auflösung liegt in `Research-R9-R12/R11-G-Aufloesung.json`. SHA-256 der Originalbytes vor einer etwaigen Zeilenumwandlung durch Git:

```text
b7ee1fe24f3aa3a978448dd143649be42338f6b2e61100342ff9ed0ade24d542
```

Der Befund umfasst 39 Anpassungsentscheidungen und 14 neue Entscheidungen. Eine Aussage über 53 unabhängige Vorhersagen wäre falsch. Aus dem Kurvenverlauf allein lässt sich auch der Anwendungsbereich nicht erschließen. Dieselbe mathematische Form kann in mehreren Fachgebieten auftreten.

## 5. R12 – Dimensionsprüfung während der Suche

R12 zerlegt bekannte Einheiten in Exponenten der SI-Basisgrößen und eine zusätzliche Datenachse für Bytes. Ein Produkt addiert die Dimensionsvektoren, ein Quotient subtrahiert sie. Bei einer Potenz werden die Einträge mit dem Exponenten multipliziert. Summen und Differenzen erfordern gleiche Dimensionen. Die symbolische Suche prüft außerdem, ob die Skalen der Operanden vor der Addition zusammenpassen. Unbekannte Einheiten führen zu einer offenen Bewertung.

Die Dimensionsprüfung einer eingegebenen Gleichung und die Beurteilung einer Regression unterscheiden sich. Die geschriebene Gleichung Arbeit = Leistung scheitert. Ein Faktor der Dimension Zeit kann sie ergänzen. Ein frei geschätzter Koeffizient darf dagegen selbst Einheiten tragen. Bei Y = c X^p gilt für seine Dimension [c] = [Y] / [X]^p. Ein solcher Koeffizient allein beweist weder einen Mechanismus noch die Richtigkeit seines Werts.

### 5.1 Hubwerk und elektrischer Prüfstand

| Ausdruck | Ergebnis | Begründung |
|---|---|---|
| Arbeit = Kraft × Hub | verträglich | Newton mal Meter ergibt Joule. |
| Leistung = Arbeit / Zeit | verträglich | Joule pro Sekunde ergibt Watt. |
| Arbeit = Leistung + Zeit | Konflikt | Watt und Sekunde können nicht addiert werden. |
| Arbeit = Leistung | Konflikt | Der rechte Ausdruck braucht den Faktor Zeit. |
| Hub = sqrt(Hub^2) | dimensionsverträglich | Die Prüfung entscheidet nicht über das Vorzeichen. |
| P = U × I | verträglich | Volt mal Ampere ergibt Watt. |
| P = U + I | Konflikt | Spannung und Strom haben verschiedene Dimensionen. |

Für den idealisierten elektrischen Prüfstand enthielten 30 Zeilen Spannung, Strom und deren Produkt. Die interne Aufteilung verwendete 24 Entwicklungs- und sechs Prüfzeilen. Die symbolische Suche fand `P = −7,25 × 10⁻¹⁴ + 1 × (U × I)`. Der protokollierte Holdout-Fehler betrug 6,44 × 10⁻¹⁶. Der kleine Achsenabschnitt ist mit numerischer Rundung vereinbar. Der Generator enthielt keine Messstreuung.

Die Suche verwarf 168 Rechenschritte einschließlich mehrfach untersuchter Varianten. Diese Zahl zählt weder verschiedene Naturgesetze noch nachweislich falsche Endmodelle. Ein Vergleich desselben Prüfstands mit und ohne Filter wäre erforderlich, um eine Verbesserung der Vorhersagegüte oder Laufzeit zu quantifizieren.

### 5.2 Plattformvergleich mit dem Windows-Protokoll

Die beiden R12-Befehlsdateien wurden zusätzlich unter Windows ausgeführt. Alle sieben unterschiedlichen Dimensionsabfragen lieferten die erwartete Entscheidung. Die Zusammenfassung der Zielsuche enthält dieselben Prüfobjekte 29, 03, 19, 27, 25 und 20 in derselben Reihenfolge. Wiederholte Eingaben wurden nur einmal gezählt.

| Kennzahl | Linux | Windows |
|---|---:|---:|
| Beobachtungen | 30 | 30 |
| Verworfene Operationen | 168 | 168 |
| Betrachtete Ausdrucksbäume | 38 | 38 |
| Anpassungsversuche | 23 | 23 |
| Faktor vor U × I | 1 | 1 |
| Achsenabschnitt in W | −7,25 × 10⁻¹⁴ | +6,49 × 10⁻¹⁴ |
| Holdout-Fehler | 6,44 × 10⁻¹⁶ | 7,95 × 10⁻¹⁶ |

Beide Läufe meldeten `holdout_passed`. Das Vorzeichen des nahezu verschwindenden Achsenabschnitts wechselt. Für diesen Datensatz sind die Resultate numerisch konsistent, aber nicht bitidentisch. Die Datei Windows-R12.json enthält die extrahierten Funktionsausgaben ohne lokale Pfade. Beide Betriebssysteme verwendeten denselben Datensatz. Dies prüft die Reproduzierbarkeit der Berechnung, nicht die Übertragung auf reale Geräte.

### 5.3 Grenzen der Interpretation

Auch eine falsche Gleichung wie Arbeit = 2 × Kraft × Hub besteht dieselbe Dimensionsprüfung. Ohne Einheiten bleiben die anonymisierten Reihen E bis G fachlich mehrdeutig. Die Dimensionsanalyse kann diese fehlenden Angaben nicht nachträglich erzeugen. Für logarithmische und exponentielle Modelle mit Einheiten sind geeignete Referenzgrößen erforderlich. Celsius und Fahrenheit mit verschobenem Nullpunkt sind vom linearen Umrechnungsverfahren ausgeschlossen.

### 5.3 Vollständiger Selbsttest in der Windows Sandbox

Am 14. Dezember 2026 lief `START.cmd --check` mit der eingebetteten Python-Version 3.12.10 unter Windows x64. Der Abschluss lautete „Fehlgeschlagene Prüfungen: keine“. Alle 26 Prüfbereiche meldeten Erfolg. Darin enthalten sind zwölf Testsuiten mit 126 Einzeltests. Der Linux-Lauf umfasste ebenfalls 126 Tests. Diese Wiederholung auf einer zweiten Plattform prüft die Portabilität derselben Verfahren.

| Testsuite | Bestanden | Laufzeit in Sekunden |
|---|---:|---:|
| R3 Atheria und Mycelia | 5/5 | 2,624 |
| R4 Kontext und Feedback | 11/11 | 1,031 |
| R5 Kontext und Transfer | 17/17 | 2,241 |
| R6 Fakten und Eingabe | 20/20 | 3,527 |
| R7 Eigenschaften und Zeitvergleich | 8/8 | 1,015 |
| R8 Klassen, Mengen und Einheiten | 11/11 | 1,538 |
| R9 Ableitungen und Hypothesen | 11/11 | 1,431 |
| R9a Gemischte Eingabe | 2/2 | 0,220 |
| R10 Modellwahl und Gegenproben | 10/10 | 0,837 |
| R10 Abnahme 17 Ziele | 17/17 | 1,207 |
| R11 Potenzgruppen | 7/7 | 0,813 |
| R12 Dimensionsanalyse | 7/7 | 1,603 |

Die 14 weiteren Prüfbereiche umfassen Windows x64, Speicherpfade, Torch CPU 2.7.1, Atheria, Arrow, OpenCL-Import, C++20, C++20 nach WASI mit Wasmtime sowie die Module NumPy, YAML, psutil, wasmtime, pypdf und watchdog. Die einzelnen Zeitangaben betreffen nur die jeweilige Testsuite.

OpenCL meldete die Gerätenamen `gfx90c` und `gfx1034` jeweils zweimal. Der Import und die Geräteabfrage belegen weder vier physische GPUs noch einen erfolgreichen GPU-Rechenlauf. Ein Umzug auf einen physischen USB-Datenträger war ebenfalls kein Teil dieses Tests.

Das Protokoll enthält keine SHA-256 der installierten ZIP. Ein separater Bytevergleich der beiden vorliegenden R12-Pakete bestätigte die Übereinstimmung der gemeinsamen Python- und CMD-Dateien, der Runtime und der Toolchains. Die GitHub-Ausgabe enthält zusätzliche Forschungsdaten und Dokumentation. Der Selbsttest dokumentiert die getestete Installation. Eine Identifizierung der installierten ZIP anhand des Protokolls allein ist nicht möglich.

[Windows-Selbsttest](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r12/R12-Windows-Selbsttest.txt) · [Linux-Protokoll](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r12/R12-Tests.txt)

## 6. Neue Sensitivitätsstudie mit 3.200 Simulationen

Wie zuverlässig bleibt die vollständige Trennung bei zunehmendem Rauschen? Diese ergänzende Auswertung verwendet die in R12 enthaltene Potenzgruppensuche direkt. Sie prüft den Algorithmus getrennt von Shell, Speicher und Eingabeverarbeitung.

Pro Stufe wurden 200 Dreigruppenreihen und 200 Kontrollen mit nur einer Gruppe erzeugt. Jede Reihe enthält 36 Messpaare. Für die Mischungen wurden je zwölf geometrisch verteilte X-Werte von 1 bis 10 mit den drei Parametersätzen aus Versuch G kombiniert. Die Kontrolle verwendet den ersten Parametersatz und 36 verschiedene X-Werte. Es gibt keine zusätzlich eingesetzten Fremdpunkte. Die Seeds 0 bis 199 werden je Stufe erneut verwendet. Dadurch sind die Stufen paarweise vergleichbar und statistisch voneinander abhängig.

Eine Rekonstruktion zählt nur dann als vollständig, wenn alle drei Mengen von Zeilenindizes exakt stimmen. Ihre Reihenfolge spielt keine Rolle. „Abweichend“ umfasst auch Modelle mit ausgelassenen Punkten. „Kein Modell“ bedeutet, dass die Suche keine unterstützte Mischung ausgab. σ beschreibt die Standardabweichung des additiven Fehlers in ln(Y).

| σ | Vollständig | Abweichend | Kein Modell | Vollständig in % | Falsche Aufteilung der Kontrolle |
|---:|---:|---:|---:|---:|---:|
| 0 | 200 | 0 | 0 | 100 | 0/200 |
| 0,006 | 200 | 0 | 0 | 100 | 0/200 |
| 0,010 | 194 | 6 | 0 | 97 | 0/200 |
| 0,015 | 112 | 88 | 0 | 56 | 0/200 |
| 0,020 | 9 | 177 | 14 | 4,5 | 0/200 |
| 0,030 | 0 | 31 | 169 | 0 | 0/200 |
| 0,050 | 0 | 0 | 200 | 0 | 0/200 |
| 0,100 | 0 | 0 | 200 | 0 | 0/200 |

Bei σ = 0,020 meldet die Suche in 186 von 200 Fällen noch ein Modell. Nur neun rekonstruieren die gesamte Einteilung. Ein einzelner ausgelassener Punkt reicht aus, um dieses strenge Kriterium zu verfehlen. Daraus lässt sich keine Fehlerquote pro Punkt ableiten. Das feste Zuordnungsband bietet eine plausible Erklärung für den Rückgang, sein isolierter Einfluss wurde nicht untersucht.

Keine der 1.600 Einzelgruppen wurde aufgeteilt. Die Kontrollen decken nur eine Kurvenform und einen festgelegten X-Bereich ab. Das Ergebnis erlaubt keine Garantie für andere Daten. Ein Folgetest sollte Grenzwerte vorab festschreiben, die Abstände der Kurven variieren und Verwechslungen getrennt von Enthaltungen zählen.

## 7. Reproduktion und Softwarestand

| Stand | Nachweis | Reichweite |
|---|---|---|
| R9a | Webstuhlprotokoll nach Neustart unter Windows | Persistenz und Gegenprobe |
| R10 | 112 Linux-Tests, 200 zusätzliche synthetische Fälle | Modellwahl und Fehlerkontrollen |
| R11 | 119 Linux-Tests, 250 zusätzliche Läufe, Windows-Protokolle F und G | Zuordnung und plattformübergreifender Vergleich |
| R12 | je 126 Tests unter Linux und Windows, 250 Zusatzläufe, Rauschstudie | Dimensionsprüfung und Regressionsschutz |

Die Testsuiten bauen aufeinander auf. Die 17 Zielprüfungen von R10 sind bereits im jeweiligen Gesamtumfang enthalten. Die 250 Zusatzläufe umfassen 50 Einzelgruppen und 200 Mischungen aus zwei bis fünf Gruppen mit gemeinsamem Exponenten 0,62. Bei σ = 0,006 bestanden sämtliche Zuordnungskriterien. Diese einfachen Serien unterscheiden sich vom Dreigruppenversuch mit getrennten Exponenten.

Die R12-Versuche Hubwerk und Prüfstand bestanden unter Windows. Der vollständige Selbsttest in der Windows Sandbox bestand alle 26 Prüfbereiche, darunter 126 automatisierte Tests in zwölf Testsuiten. Das Paket enthält Python 3.12.10 für Windows x64. Die ergänzende Studie lief unter Linux mit Python 3.12.16 und NumPy 2.3.5. Ein projekteigener Bericht mit deterministischen Tests ersetzt keine unabhängige Replikation.

### Schritte für die Wiederholung

1. Die vollständige Windows-ZIP separat entpacken. In einem leeren Testprofil mit `START.cmd --check` beginnen. In der Shell die Revision mit `doctor json` kontrollieren.
2. Für R9a die Datei `Research-R9-R12/R9a-Weberei.txt` verwenden. Bei R10 zuerst 03 und danach 04 im Ordner `R10-Test` einlesen. Versuch E verwendet E-01 und E-02 im Forschungsordner.
3. Für F im Ordner `R11-Test` zuerst 01-Mix und dann 02-Pruefung ausführen. Für G die Dateien R11-G-01 und R11-G-02 im Forschungsordner nutzen. Den Schlüssel erst nach der Zuordnung öffnen.
4. Für R12 die beiden Textdateien unter `R12-Test` getrennt über `paste` ausführen. Vor jeder neuen Versuchsreihe gleichnamige Einträge ausschließen. Nach Einlesen der Prüfpunkte die gespeicherte Basis mit `validate` prüfen. Ein erneutes `discover` würde die Prüfpunkte einbeziehen.
5. Die folgende Sequenz in der Windows-Eingabeaufforderung im entpackten Ordner ausführen. Sie benötigt keine Netzverbindung. Die letzte Datei im Paket enthält die Vergleichswerte.

```text
runtime\python.exe Research-R9-R12\robustheit.py
runtime\python.exe R11-Test\Stresstest.py
type Research-R9-R12\robustheit.csv
```

Die mitgelieferten früheren Ergebnisse sind historische Vergleichswerte. Ein Durchlauf in R12 prüft die aktuelle Implementierung. Für eine versionsgetreue Reproduktion ist der jeweilige Originalstand erforderlich.

## 8. Schlussfolgerung

Die stärkste Aussage betrifft die gezielte Falsifikation. Bei exakt gekoppelten Eingaben können mehrere Modelle gleich überzeugend erscheinen. Der vierte Webstuhl trennte sie durch eine gezielte Änderung. Ein ähnliches Prinzip gilt für die Rauschstudie. Ein erfolgreiches Beispiel mit sauberen Gruppen hätte die rasche Abnahme der vollständigen Zuordnung verborgen. Für den praktischen Einsatz sollten Anwender deshalb neue Messpunkte gezielt dort aufnehmen, wo sich konkurrierende Modelle unterscheiden, und die zulässige Messunsicherheit vor der Auswertung bestimmen.

## Quellen und Artefakte

- [NASA/JPL – mittlere Bahnelemente der Monde](https://ssd.jpl.nasa.gov/sats/elem/). Tabellen JUP365, JUP347, SAT441 und SAT415. Der Datenausschnitt mit der Zuordnung für E liegt in E-Auswertung.md.
- [NASA/JPL – Gravitationsparameter DE440](https://ssd.jpl.nasa.gov/astro_par.html). Vergleichswert des Saturnsystems.
- [NASA – Grundlagen der Bahnbewegung](https://science.nasa.gov/learn/basics-of-space-flight/chapter3-3/). Physikalischer Bezugsrahmen für E und F.
- [Quellcode der R12-Auswertung](https://github.com/KR-Research-Labs/Nova-Shell-Portable/tree/v0.8.32-r12/nova). Maßgebend sind discovery.py, research.py, symbolic.py, power_groups.py und dimensions.py.
- [Reproduktionsmaterial](https://github.com/KR-Research-Labs/Nova-Shell-Portable/tree/v0.8.32-r12/Research-R9-R12) · [R10-Release](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/tag/v0.8.32-r10) · [R12-Testprotokoll](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r12/R12-Tests.txt)
