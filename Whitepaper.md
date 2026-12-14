# Nova Shell Portable 0.8.32 R12

**Eine lokale Laufzeit für Berechnungen, persistentes Wissen und kontinuierliche Signalauswertung**

Ralf Krümmel · KR Research Labs · 14. Dezember 2026  
Windows x64 · Release `v0.8.32-r12` · Dokumentationsstand R12

[Projekt](https://github.com/KR-Research-Labs/Nova-Shell-Portable) · [Release mit Prüfsummen](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/tag/v0.8.32-r12) · [Installation](https://kr-research-labs.github.io/Nova-Shell-Portable/Installation.html) · [ALS-Tutorial](https://kr-research-labs.github.io/Nova-Shell-Portable/TutorialAtheriaALS.html)

## Ergebnisse bis R12

R11 trennt gemischte Potenzgesetze. R12 überprüft bekannte Dimensionen in der symbolischen Suche. Der [Forschungsbericht R9 bis R12](https://kr-research-labs.github.io/Nova-Shell-Portable/ForschungsberichtR9R12.html) beschreibt die Gegenproben, die Grenzen der Zuordnung bei Messrauschen und die Reproduktion mit den mitgelieferten Daten.

## Forschungszwischenstand R10

R10 untersucht exakte Beziehungen und statistische Kandidaten getrennt. Für jede Entdeckung speichert Nova Shell die Trainingsobjekte und ihre Messwerte. Neue Beobachtungen prüft die Laufzeit gegen die gespeicherte Basis. Bei einer gezielten Suche reserviert sie vor der Modellwahl eine interne Prüfmenge. Umkehrungen derselben Formel können als getrennte Kandidaten erscheinen. Ein statistischer Zusammenhang allein belegt keine Kausalität.

Die Linux-Prüfung umfasste 112 Tests und 200 zusätzliche synthetische Fälle. Bei 39 von 40 Geradenpaaren waren alle zurückgehaltenen Messpunkte mit mindestens einer Gruppe vereinbar. Im verbleibenden Fall blieb eine Beobachtung offen. Für R10 liegen Windows-Einzelversuche vor.

[Methoden und Grenzen](https://kr-research-labs.github.io/Nova-Shell-Portable/PortableR10.html) · [Testprotokoll R10](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r10/R10-Testprotokoll.txt)

## Kurzfassung der Ausgangsversion R2

Zwei Kopien derselben Software können auf dieselbe Frage unterschiedliche Antworten geben. Bei Nova Shell hängt das unter anderem davon ab, welche Ereignisse Atheria bereits verarbeitet hat. Wer einen Versuch auf einen anderen Rechner übertragen will, muss deshalb entscheiden, ob er nur die Software oder auch den bisherigen Wissensstand übertragen möchte.

Die Portable Edition R2 bündelt Python, PyTorch CPU und Compilerwerkzeuge für Windows x64. Sie speichert den persönlichen Zustand unter `userdata` im entpackten Programmordner. Eine frische ZIP ermöglicht einen leeren Start. Eine geschlossene, vollständig kopierte Installation nimmt die dort gespeicherte Historie mit.

Dieses Whitepaper untersucht drei Fragen. Welche Berechnungen sind ohne Installation möglich? Wie lässt sich ein Wissensbestand übertragen? Und woran erkennt man, ob eine gespeicherte Rückmeldung die nächste Antwort tatsächlich verändert? Für die letzte Frage zeigt ein kontrollierter Versuch, wie zwei aufeinanderfolgende Suchvorgänge zu unterschiedlichen Rangfolgen führen.

## 1. Systemgrenze und Architektur

Nova Shell bietet zwei Einstiegspunkte. In der interaktiven Shell führt ein Nutzer einzelne Befehle aus und kann Variablen zwischen Python-Befehlen weiterverwenden. Eine Datei mit der Endung `.ns` beschreibt einen Ablauf, dessen Struktur sich vor der Ausführung prüfen lässt. Beide Wege greifen auf lokale und gegebenenfalls konfigurierte externe Komponenten zu.

| Schicht | Aufgabe | Beobachtbares Ergebnis |
| --- | --- | --- |
| Shell und CLI | Befehle auswerten, Eingaben weiterreichen, Laufzeit diagnostizieren | Ausgabe von `doctor`, Daten und Fehler pro Befehl |
| Nova Language | Deklarationen, Abhängigkeiten und Abläufe analysieren | Strukturprüfung und Ausführungsgraph |
| Rechenmodule | Python, C++20, WebAssembly und optional OpenCL ausführen | Berechnungsergebnis oder Fehler des jeweiligen Moduls |
| Wissen und Dialog | Atheria-Einträge suchen, Vektoren verwalten, Agenten und Werkzeuge aufrufen | Treffer, Antwort und gegebenenfalls Werkzeugergebnis |
| Ereignisse und ALS | Eingänge bewerten, zeitlichen Verlauf fortschreiben, Auslöser prüfen | Ereignisprotokoll, Zustand und Chronik |
| Nova Lens | Verarbeitungsstufen mit gespeicherten Inhalten verknüpfen | Snapshots, Hashes und Verweise auf frühere Stufen |
| Mesh und Control Plane | Aufgaben verteilen und den Zustand von Diensten verwalten | Worker-, Dienst- und Ausführungsstatus |

Ein erfolgreich erstellter Graph bestätigt die analysierte Struktur. Ob die Ausführung gelingt, hängt zusätzlich von Eingabedateien, Werkzeugen, Modellen und erreichbaren Diensten ab. Diese Unterscheidung ist für die Planung eines Offline-Versuchs wesentlich.

## 2. Die portable Rechenumgebung

Die vollständige Windows-ZIP enthält CPython 3.12.10 x64, PyTorch 2.7.1 CPU, NumPy, PyArrow, Wasmtime sowie GCC aus w64devkit und Zig mit WASI-Komponenten. Die automatisch von GitHub erzeugten Quellcodearchive enthalten diese Windows-Laufzeit nicht.

`START.cmd` wechselt in den eigenen Ordner, entfernt vorgegebene Werte für `PYTHONHOME` und `PYTHONPATH` aus der Startumgebung, deaktiviert die Python-Benutzerpakete und ruft `runtime\python.exe` direkt auf. Die Änderungen gelten für den gestarteten Prozess und seine Kindprozesse. Eigene Skripte und ausdrücklich eingebundene Werkzeuge können weitere Pfade verwenden.

### 2.1 Lokaler Kontrollversuch

Die folgenden Zeilen werden nach dem Doppelklick auf `START.cmd` einzeln in Nova Shell eingegeben.

```text
doctor
py import torch
py print(torch.__file__)
py print(torch.tensor([6, 7], device="cpu").prod().item())
ns.check morning_briefing.ns
ns.graph examples/market_radar.ns
```

Der Modulpfad sollte unter `runtime\Lib\site-packages\torch` liegen. Die Multiplikation der beiden Tensorwerte ergibt `42`. Die letzten beiden Befehle prüfen das mitgelieferte Skript und zeigen den Graphen des zweiten Beispiels. Sie führen keine aktuelle Marktanalyse aus.

### 2.2 Welche Funktionen offline verfügbar sind

| Aufgabe | Voraussetzung |
| --- | --- |
| Python, Torch CPU, Arrow | Vollständig entpackte Windows-ZIP und beschreibbarer Arbeitsbereich |
| Natives C++20 | Mitgelieferter GCC und Platz für temporäre Dateien |
| C++ nach WebAssembly | Zig, WASI-Bibliotheken und Wasmtime aus dem Paket |
| OpenCL-Kernel | Passende Plattform und Gerätetreiber auf dem Zielrechner |
| Atheria-Frageabruf | Lokaler Trainingsbestand oder ein neu angelegter Eintrag |
| Lokale Sprachmodellanalyse | Separat bereitgestelltes Modell und konfigurierter Anbieter |
| Live-Feeds, Websuche, entfernte Worker | Zugriff auf die jeweiligen Quellen oder Dienste |

Ein fehlendes `emcc` oder `cl` in der Diagnose ist mit einem funktionierenden GCC- und Zig-Pfad vereinbar. Der Import von PyOpenCL allein belegt keine Berechnung auf einem physischen Gerät.

## 3. Was bei einem Umzug erhalten bleibt

Die frühere Ausgabe legte Atherias Trainingsdatei unter dem Benutzerprofil ab. Ein Verschieben des Programmordners innerhalb desselben Kontos konnte deshalb erfolgreich aussehen, obwohl der Datensatz am alten Ort verblieb. R2 bestimmt das Datenverzeichnis aus dem Speicherort von `portable_data.py`.

| Relativer Pfad | Inhalt |
| --- | --- |
| `userdata/.nova_shell_memory/atheria_training.json` | Fragen, Kategorien, Antworten und zugehörige Vektoren |
| `userdata/.nova_shell_memory/atheria_evolution_state.json` | Gespeicherter Evolutionszustand |
| `userdata/.nova_shell_memory/vector_memory.db` | Getrennter Vektorspeicher von Nova Memory |
| `userdata/.nova_shell_memory/atheria_als/` | ALS-Konfiguration, Zustandsdateien und Protokolle |
| `userdata/.nova_lens/` | SQLite-Index und inhaltsadressierter Speicher |
| `userdata/.nova_shell_history` | Befehlsverlauf |
| `userdata/config/.env` | Optionale lokale Konfiguration |
| `userdata/logs/Selbsttest.log` | Ausgabe von `SELBSTTEST.cmd` |

Einige Dateien entstehen erst bei Nutzung. `doctor` zeigt mit `userdata` und `training_file` die tatsächlich aktiven Pfade. Ein Atheria-Eintrag bei gleichzeitig null Einträgen in Nova Memory ist möglich, weil die beiden Zähler verschiedene Speicher betreffen.

### 3.1 Migration und Sicherung

Für die Übernahme eines alten Profils alle Nova-Prozesse beenden und in einer frisch entpackten R2-Kopie vor dem ersten normalen Start `IMPORT.cmd` ausführen. Nach Bestätigung kopiert das Skript den bisherigen Ordner `%USERPROFILE%\.nova_shell_memory`. Es erhält die Quelle und verweigert das Zusammenführen mit einem belegten Ziel. Ein früherer, separat gespeicherter Lens-Verlauf und die alte Shell-Historie gehören nicht zu diesem Import.

Für einen späteren Umzug einer R2-Installation den residenten ALS-Prozess mit `atheria als stop` beenden, weitere Nova-Prozesse schließen und den vollständigen Ordner kopieren. Projektbezogene Dateien wie `.nova`, externe Modelle und ausdrücklich gewählte Ausgabeziele können außerhalb von `userdata` liegen. Eine laufende Datenbank sollte vor der Dateikopie geschlossen sein.

### 3.2 Kontrollfrage für den Abruf

```text
atheria init
atheria train qa --question "Wie lautet der Testcode?" --answer "Komet-7319"
atheria search Wie lautet der Testcode?
atheria chat Wie lautet der Testcode?
```

Nach dem Neustart nur Initialisierung und Abfrage wiederholen. Die erwartete Antwort lautet `Komet-7319`. Für eine Gegenprobe dieselbe Frage in einer frischen Kopie ohne Import stellen. Ein erfolgreicher Abruf nach dem Umzug ist besonders aussagekräftig, wenn der frühere Profilordner unerreichbar ist und die Kontrollkopie keinen trainierten Eintrag enthält.

## 4. Wie Atheria einen Treffer auswählt

Die lokale Atheria-Suche zerlegt Text in Merkmale. Dazu gehören Wortbestandteile, Paare und Zeichenfolgen. Der Code bildet aus SHA-256-Werten gewichtete Vektorkomponenten und projiziert sie in die Poincaré-Kugel. Der Standardwert beträgt sechs Dimensionen. Konfiguration und Kernmodul können die Dimension vorgeben.

Für zwei projizierte Vektoren u und v berechnet die Implementierung eine hyperbolische Distanz. Die folgende Darstellung lässt die numerischen Schutzgrenzen der Implementierung aus.

```text
d(u,v) = acosh(1 + 2 ||u-v||² / ((1-||u||²)(1-||v||²)))
H      = 1 / (1 + d(u,v))
Score  = 0,82 × H + 0,18 × L
```

Der lexikalische Anteil L berücksichtigt unter anderem gemeinsame Wörter, enthaltene Zeichenfolgen, Kategorie und Antwortlänge. Beide Anteile beeinflussen die Reihenfolge. Eine hohe Wortübereinstimmung garantiert daher keinen ersten Platz. Der Score ist ein Sortierwert. Für eine Interpretation als Wahrscheinlichkeit einer richtigen Antwort fehlt eine Kalibrierung.

Bei `atheria train qa` speichert der gezeigte Pfad ein Frage-Antwort-Paar mit seiner Repräsentation. Der Versuch belegt die Aufnahme und den späteren Abruf dieses Eintrags. Daraus folgt keine Änderung der Gewichte eines Sprachmodells.

## 5. Atheria ALS im kontinuierlichen Betrieb

ALS verarbeitet Informationen in Zyklen. Ein einzelner Zyklus lässt sich gezielt auslösen. Im residenten Betrieb arbeitet ein Hintergrundprozess weiter, während der Nutzer in der Shell den Verlauf abfragt. Die Trennung von Eingangsdaten, Messwerten, Entscheidungen und Antworten ermöglicht es, eine auffällige Ausgabe bis zum betreffenden Ereignis zurückzuverfolgen.

### 5.1 Vom Eingang zum Ereignis

1. ALS liest die konfigurierten Quellen oder erhält über die Python-Schnittstelle vorgegebene Datensätze.
2. Aus URL, Titel und Zusammenfassung bildet es einen Inhaltsfingerabdruck. Geänderte Texte können trotz identischer URL als neu gelten.
3. Liegen neue Einträge vor, bilden diese den Fokus. Andernfalls kann ALS die bereits bekannten Eingänge erneut bewerten.
4. Die Bewertung vergleicht fünf aktuelle Kennwerte mit den Mittelwerten aus höchstens 24 vorherigen Zyklen.
5. Die Auslöselogik prüft, ob ein Referenzverlauf und frische Daten vorliegen, ein Schwellenwert erreicht ist und die Wiederholungssperre einen Alarm zulässt.
6. ALS protokolliert das Ereignis. Auch ein Zyklus ohne Alarm kann eine Zusammenfassung im Atheria-Speicher und einen Lens-Snapshot erzeugen.

### 5.2 Messgrößen und Schwellenwerte

| Kennwert | Wesentliche Eingaben |
| --- | --- |
| Signalstärke | Zahl der Beiträge und Häufigkeit agentenbezogener Merkmale |
| Systemtemperatur | Beitragszahl, Quellenvielfalt und Forschungsbegriffe |
| Ressourcendruck | Infrastruktur- und Betriebsbegriffe |
| Strukturelle Spannung | Merkmale zu Agenten, Infrastruktur und Risiken |
| Entropieindex | Neuheitsmaß, Risikobegriffe und Quellenvielfalt |

Die Kennwerte sind heuristische Größen. Systemtemperatur bezeichnet hier eine berechnete Texteigenschaft. Der Entropieindex kombiniert mehrere Merkmale. Beide Bezeichnungen erlauben keine unmittelbare physikalische Interpretation.

Für jede Größe berechnet ALS die Differenz zum bisherigen Mittelwert. Das 1,6-Fache der größten absoluten Differenz, begrenzt auf den Bereich von null bis eins, ergibt den Anomaliewert. Die Trendbeschleunigung ist die Änderung eines gewichteten Trendwerts gegenüber dem letzten Zyklus. Sie hängt damit auch vom gewählten Zeitintervall ab.

Die Standardkonfiguration verwendet 90 Sekunden pro Zyklus, eine Schwelle von 0,80 für Trendbeschleunigung und 0,72 für Anomalien. Bei gleicher Alarmsignatur gilt standardmäßig eine Sperrfrist von 900 Sekunden. Die Prüfung auf neue Eingänge greift unabhängig davon.

### 5.3 Kontrollierter Versuch mit drei Zyklen

Der Test verwendet eine ruhige Eingangsmeldung, anschließend vier Meldungen über Infrastruktur, Betrieb, Forschung und Investitionen und zuletzt dieselben vier Meldungen erneut. Die Eingänge wurden direkt an `run_cycle(rows=...)` übergeben. So bleiben die Inhalte unabhängig von wechselnden Nachrichtenquellen.

| Zyklus | Neue Eingänge | Anomaliewert | Alarm | Erklärung |
| --- | --- | --- | --- | --- |
| 1 · Ausgangslage | Ja | 1,0000 | Nein | Es fehlt noch der Referenzverlauf |
| 2 · Geänderte Lage | Ja | 1,0000 | Ja | Der Anomalieschwellenwert ist erreicht |
| 3 · Wiederholung | Nein | 0,6847 | Nein | Bekannte Eingänge und Wert unter der Schwelle |

Die erste und zweite Zeile zeigen, warum ein isolierter Messwert für die Entscheidung nicht ausreicht. Im dritten Zyklus fehlen neue Eingänge und zugleich liegt der Anomaliewert unter der Schwelle. Der Versuch isoliert daher die Wirkung der Sperrfrist nicht. Dafür wäre ein eigener Versuch mit frischen Eingängen, gleicher Alarmsignatur und erneut überschrittener Schwelle nötig.

### 5.4 Dialog, Sprache und Chronik

Für einen Live-Versuch mit entsprechend erreichbaren Quellen eignet sich folgende Sequenz. Die Konfiguration bleibt im persönlichen Datenordner erhalten.

```text
atheria als configure --topic "AI infrastructure agent runtime" --interval 90 --trigger 0.80 --anomaly-threshold 0.72
atheria als cycle
atheria als stream tail --limit 3
atheria als start
atheria als status
atheria als ask "Welche Quellen bestimmen die aktuelle Einschätzung?"
atheria als voice last
atheria als stop
```

`events.jsonl` enthält Ereignisse und `state.json` den fortgeschriebenen Zustand. Die Dateien `dialog.jsonl` und `voice.jsonl` dokumentieren Dialog und Sprachakte. Ein protokollierter Sprachakt belegt noch keine hörbare Wiedergabe. Die Ausgabe benötigt eine geeignete Stimme und aktiviertes Audio.

Die HTML-Datei `aion_chronik.html` führt Ereignisse und Dialogbeiträge zusammen. Eine optionale zusätzliche Modelleinschätzung kann in `interpretations.jsonl` erscheinen. Für die spätere Prüfung sollten Originalquelle, rechnerische Bewertung und generierter Kommentar getrennt betrachtet werden.

## 6. Experiment zum Einfluss von Feedback

Ein Nutzer möchte, dass Atheria eine bestimmte Beobachtung künftig berücksichtigt. Dafür müssen drei Dinge gelingen. Die Rückmeldung muss gespeichert werden, bei einer späteren Suche unter den Treffern erscheinen und bei der Antwortauswahl genügend Gewicht erhalten. R2 erlaubt es, diese Schritte getrennt zu untersuchen.

### 6.1 Versuchsaufbau

Zwei getrennte Kopien des Quellstands `2f88313` starteten unter Linux mit Python 3.12.16 und zunächst leerem Datenordner. In Kopie A wurde direkt der Dialog getestet. Kopie B durchlief zuerst die drei Zyklen aus Abschnitt 5.3. Beide Versuche verwendeten die gleiche Anfrage und dieselbe Rückmeldung.

```text
atheria als ask "omega_gpu_sentinel_zt9"
atheria als feedback "Fuer omega_gpu_sentinel_zt9 gilt: GPU-Laufzeitdruck ist das zentrale Risiko."
atheria als ask "omega_gpu_sentinel_zt9"
```

Die Befehle zeigen die Dialogfolge. Für den kontrollierten Vergleich wurden die entsprechenden Python-Methoden direkt aufgerufen. Wie im mitgelieferten Feedback-Test lieferte `_build_dialog_probe_event` dabei ein leeres Objekt. So konnten frische Suchergebnisse die beiden Fragen nicht unterschiedlich beeinflussen. Die Rangfolgen wurden durch Protokollierung der Aufrufe von `search_training` erfasst. Eine interaktive Sitzung mit aktiven Quellen kann andere Ergebnisse liefern.

### 6.2 Beobachtung

| Messung nach der Rückmeldung | A · Leerer Ausgangszustand | B · Drei vorherige Zyklen |
| --- | --- | --- |
| Neu gespeicherte Feedback-Einträge | 1 | 1 |
| Treffer zur Frage | 1 | 4 |
| Rang des Feedbacks bei Suche mit der Frage | 1 | 2 |
| Rang des Feedbacks bei Suche mit dem gesamten Kontext | 1 | 4 |
| Antwort gegenüber der ersten Frage verändert | Ja | Nein |
| Aussage zum GPU-Laufzeitdruck sichtbar | Ja | Nein |

Die Werte stammen aus einem protokollierten Versuchspaar. In weiteren Läufen variierte die Trefferreihenfolge. Ereigniskennungen und Zeitangaben fließen in gespeicherte Texte ein. Die Rangwerte sind daher Beobachtungen eines konkreten Laufs und keine garantierten Resultate.

### 6.3 Warum die Antwort gleich bleiben kann

`ask` fragt zunächst mit der ursprünglichen Nutzerfrage bis zu vier Trainingstreffer ab. Anschließend bündelt ALS die Frage, Messwerte, jüngste Ereignisse, Treffer und Lens-Verweise in einem JSON-Dokument. Im untersuchten lokalen Atheria-Pfad sucht `complete_prompt` mit diesem gesamten Dokument erneut im Trainingsbestand. Die erste gefundene Antwort bildet den Haupttext.

Im zweiten Versuch bestand die ursprüngliche Anfrage aus 22 Zeichen. Das an den lokalen Anbieter übergebene Dokument umfasste 19.125 Zeichen. Die Rückmeldung erreichte bei der direkten Suche einen Score von 0,396844 und bei der zweiten Suche 0,375474. Eine frühere Ereigniszusammenfassung lag bei der zweiten Suche mit 0,554807 vorn. Damit erklärt sich, warum in diesem Lauf die bereits bekannte Zusammenfassung sichtbar blieb.

Für die Praxis sind `inserted_rows`, Rangfolge und sichtbare Antwort drei getrennte Prüfpunkte. Das Feedback wird unter `architect_feedback` als Text gespeichert. Im untersuchten Pfad verändert es die Gewichte der Anomalieberechnung nicht automatisch. Eine Bitte wie „Achte stärker auf Infrastruktur“ garantiert daher keine geänderte Alarmschwelle.

### 6.4 Offene Forschungsfrage

Ein Folgetest könnte die ursprüngliche Frage als festen Suchschlüssel beibehalten und den Ereigniskontext erst bei der Antwortbildung hinzufügen. Für einen fairen Vergleich müssten beide Varianten mit identischen gespeicherten Zuständen, Zeitangaben, Ereigniskennungen und Fragen arbeiten. Geeignete Messgrößen sind der Rang des gewünschten Eintrags, der Anteil korrekter Antworten und die Häufigkeit, mit der ältere Rückmeldungen eine aktuellere Quelle verdrängen. Diese Variante ist ein Versuchsvorschlag für eine spätere Version.

## 7. Ausführung, Automatisierung und Verteilung

Die folgenden Komponenten gehören zur weiterführenden Architektur. Der Windows-Test der portablen CPU-Ausgabe deckt davon nur einen Teil ab.

### 7.1 Ereignisse, Agenten und Projektüberwachung

Ein Watch-Prozess kann Dateiänderungen erfassen und Folgeaktionen starten. Ein Projekt kann beispielsweise bei einer Änderung Tests ausführen, Ergebnisse speichern und eine Zusammenfassung erstellen. Ein Agent kann für einzelne Schritte ein Werkzeug oder ein konfiguriertes Modell verwenden. Für die spätere Auswertung sollten Rohdaten und Interpretation getrennt gespeichert werden, damit sich eine geänderte Bewertung vom ursprünglichen Testergebnis unterscheiden lässt.

### 7.2 Nova Lens und Ausführungshistorie

Nova Lens verknüpft Snapshots in `lineage.db` mit Inhalten im Verzeichnis `cas`. Gleiche Inhalte können über denselben Hash referenziert werden. Das erleichtert es, eine frühere Stufe zu untersuchen oder einen alternativen Ablauf von dort aus zu beginnen.

Die Aussagekraft eines Replay hängt vom erfassten Zustand ab. Veränderte Webinhalte, Zufallsquellen, externe Modelle und Uhrzeiten können einen zweiten Lauf beeinflussen. Für ein reproduzierbares Experiment sollten zusätzlich die Eingaben, Konfiguration, Versionsstände und gegebenenfalls Zufallsstarts archiviert werden.

### 7.3 Blob-Transport, Mesh und Dienste

Ein Nova-Blob kann Text oder Binärdaten komprimiert mit Prüfsummen und Metadaten transportieren. Ein Empfänger kann so die Übereinstimmung der übertragenen Daten mit dem angegebenen Hash prüfen. Für die Vertrauenswürdigkeit einer Quelle und die Erlaubnis zur Ausführung sind eigene Prüfungen erforderlich.

Nova Mesh stellt Worker für verteilte Aufgaben bereit. Die föderierte Schicht kann signierte Wissensaktualisierungen übertragen. Auf demselben Rechner können Prozesse Daten über gemeinsam genutzten Speicher referenzieren. Für den Transport zwischen Rechnern fallen weiterhin Übertragungskosten an. Eine Aussage über Skalierung oder Durchsatz erfordert Messungen mit realen Workern.

Service Fabric und Control Plane verwalten unter anderem Dienste, Ausführungszustände und Wiederanläufe. Ein produktiver Verbund benötigt eine eigene Konfiguration für Identitäten, Berechtigungen und erreichbare Endpunkte.

### 7.4 Auswahl von Rechenpfaden und Mycelia

Der Predictive Engine Shifter verarbeitet Telemetrie und kann eine Ausführungsumgebung empfehlen. Die Befehle `synth forecast` und `synth shift suggest` machen Prognose und Empfehlung zugänglich. Ob der vorgeschlagene Wechsel vorteilhaft ist, sollte anhand identischer Eingaben, gleicher Rechengenauigkeit und einschließlich der Transferkosten geprüft werden.

Bei der Kopplung von Mycelia und Atheria bewertet eine populationsbasierte Suche Kandidaten anhand definierter Kriterien. Die Bewertung kann Atheria-Metriken, Werkzeugerfolg und Prognosesignale einbeziehen. Ein höherer interner Fitnesswert ist zunächst ein Ergebnis für die gewählte Zielfunktion. Die Übertragbarkeit auf neue Aufgaben bleibt gesondert zu messen.

## 8. Historische Prüfung der Windows-Distribution R2

Die Versuche zur Paketverteilung und zum ALS-Dialog beantworten unterschiedliche Fragen. Die Windows-Versuche betreffen die Herkunft der Laufzeit und den Datentransfer. Die detaillierte Untersuchung der Dialograngfolge erfolgte mit dem Python-Quellcode unter Linux.

| Kontrolle | Beobachtung | Reichweite |
| --- | --- | --- |
| Windows Sandbox mit deaktiviertem Netz | Lokaler Start, Torch-CPU-Rechnung, Arrow, C++20 und WASI erfolgreich | Geprüfte lokale Funktionen und verwendetes Windows-Abbild |
| Importprüfung | Python und Torch aus der entpackten Runtime, Benutzerpakete deaktiviert | Geladene Module und DLLs zum Messzeitpunkt |
| Migration des Testeintrags | Nach Umbenennen des früheren Profilordners blieb `Komet-7319` abrufbar. Am alten Pfad entstand kein neuer Speicherordner. | Unabhängigkeit dieses Abrufs vom früheren Standardpfad |
| Ordner mit Leerzeichen und Laufwerksalias | Start über `R:` mit `subst` gelang. Aufgelöste Pfade konnten weiterhin auf `C:` zeigen. | Geprüfter Alias auf demselben Datenträger |
| OpenCL | Import erfolgreich, keine nutzbare Plattform im Gast | Keine Aussage zur GPU-Leistung |

Der Migrationstest verwendete die aktualisierte Vorgängerversion. Der anschließende Test der vollständigen R2-ZIP in einer frischen Sandbox wurde vom Betreiber als erfolgreich gemeldet. Ein physischer USB-Umzug, Langzeitbetrieb unter Last sowie unabhängige Messungen von Durchsatz, Erkennungsqualität und Fehlalarmrate stehen aus.

### 8.1 Archiv der R2-Artefakte

| Datei | Zweck |
| --- | --- |
| `Nova-shell-0.8.32-Windows-x64-Portable-R2.zip` | Vollständige Windows-Ausgabe |
| `Nova-shell-0.8.32-R2-Patch.zip` | Aktualisierung der früheren Portable-Ausgabe 0.8.32 |
| `Nova-Sandbox-Test-R2.zip` | Passende Sandbox-Konfiguration und Prüfskripte |
| `SHA256SUMS.txt` | Referenzwerte der drei ZIP-Dateien |

Die vollständige R2-ZIP umfasst 468.226.014 Bytes. Der SHA-256-Wert lautet

```text
af7e0bf4a4b31e2b0443dbfbf8c57ad51094424e4bb96c81bac48fa6b6702d87
```

Zum Vergleich in PowerShell im Downloadordner ausführen.

```powershell
Get-FileHash -Algorithm SHA256 .\Nova-shell-0.8.32-Windows-x64-Portable-R2.zip
```

Das Testskript prüft einen versionsgebundenen Hash. Nach einem Paketwechsel müssen Prüfsummen und Testskript zur selben Ausgabe gehören. Die Dokumentation auf dem Hauptzweig kann nach dem Release aktualisiert werden. Der Inhalt einer bereits heruntergeladenen ZIP bleibt dabei unverändert.

### 8.2 Betrieb und Vertraulichkeit

Portabilität ist keine Zugriffsbeschränkung. Nova Shell kann lokale Programme aufrufen und mit konfigurierten Diensten kommunizieren. Wer einen Betrieb ohne Netz nachweisen will, muss die Verbindung in der Testumgebung unterbinden. Für die Weitergabe an Dritte eignet sich die unveränderte Release-ZIP. Eine benutzte Kopie kann Trainingsdaten, Protokolle, Dialoge, Dateiinhalte und Zugangsdaten enthalten.

## 9. Schlussfolgerung für R2

R2 bringt eine lokale Rechenumgebung und einen übertragbaren Wissensbestand in denselben Programmordner. Der praktisch wichtigste Unterschied zeigt sich bei der Wiederholung eines Versuchs. Eine leere Kopie prüft das Verhalten des ausgelieferten Systems. Eine Kopie mit gesicherter Historie prüft, wie frühere Ereignisse die nächste Entscheidung beeinflussen.

Der ALS-Versuch zeigt, warum beides benötigt wird. Eine Rückmeldung kann korrekt gespeichert und gefunden werden, während im Dialog eine andere Quelle Vorrang erhält. Für die Bewertung eines kontinuierlich lernenden Systems sind deshalb auch die Auswahl der Evidenz und ihre Wirkung auf die Antwort zu dokumentieren.

## 10. Technische Quellen

- [Portable Speicherverwaltung](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/2f883137b35e098f0cdfff4e359430aea94e6961/portable_data.py) und [Windows-Startskript](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/2f883137b35e098f0cdfff4e359430aea94e6961/START.cmd)
- [Atheria-Suche und Berechnung der Ähnlichkeit](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/2f883137b35e098f0cdfff4e359430aea94e6961/nova_shell.py#L3152-L3438)
- [Lokale Antwortauswahl im Atheria-Provider](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/2f883137b35e098f0cdfff4e359430aea94e6961/nova_shell.py#L4000-L4035)
- [ALS-Metriken](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/2f883137b35e098f0cdfff4e359430aea94e6961/nova/runtime/atheria_als.py#L853-L905), [Zyklus](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/2f883137b35e098f0cdfff4e359430aea94e6961/nova/runtime/atheria_als.py#L1349-L1455) und [Dialog mit Feedback](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/2f883137b35e098f0cdfff4e359430aea94e6961/nova/runtime/atheria_als.py#L1794-L2004)
- [Testdaten für wiederholte Signale](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/2f883137b35e098f0cdfff4e359430aea94e6961/tests/test_nova_shell.py#L2450-L2498) und [isolierter Feedback-Test](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/2f883137b35e098f0cdfff4e359430aea94e6961/tests/test_nova_shell.py#L2637-L2649)
- [Paketstände](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/OFFLINE-PACKAGES.txt) und [Lizenzhinweise der mitgelieferten Komponenten](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/OFFLINE-LICENSES.txt)
