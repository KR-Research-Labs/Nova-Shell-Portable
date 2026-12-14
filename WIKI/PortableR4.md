# Nova Shell Portable 0.8.32 R4 für Windows x64

## Start und Update

Entpacke R4 vollständig in einen neuen, beschreibbaren Ordner. Schließe für ein Update alle Nova-Prozesse und kopiere vor dem ersten Start nur den kompletten Ordner `userdata` aus R2 oder R3 neben die neue `START.cmd`. Behalte den alten Ordner als Sicherung. Übertrage eigene Skripte und Projektdateien separat. Für einen unabhängigen Vergleich der Fitness verwende eine neue Mycelia-Population.

Starte `SELBSTTEST.cmd` oder führe in der Windows-Eingabeaufforderung `START.cmd --check` aus. Die R3- und R4-Prüfungen arbeiten mit temporären Testprofilen. Starte die Shell mit `START.cmd`. Der Befehl `doctor json` zeigt `portable_revision` mit dem Wert `R4`. Ältere Wiki-Seiten verweisen auf historische Downloads.

## Was hat sich geändert?

Atheria prüft zusätzlich, ob die übrigen Begriffe einer Anfrage zum Fachgebiet der Erinnerung passen. Dazu nutzt es lokal gespeicherte englische GloVe-Wortvektoren, deutsch-englische Begriffsgruppen und verwandte Trainingseinträge. Quellen und Prüfsummen stehen in THIRD_PARTY_NOTICES.md. Es gibt keinen Modell-Download beim Start.

Bei regulären Kandidaten gewichtet R4 Wortübereinstimmung mit 45 %, Kontext mit 35 % und hyperbolische Ähnlichkeit mit 20 %. Eine Kontextprüfung kann auch einen hoch bewerteten Kandidaten ausschließen. Der Score ist keine Wahrscheinlichkeit. Bei widersprüchlichen Antworten kann Atheria auf eine Auswahl verzichten. Mycelia wertet abgelehnte Atheria-Treffer nicht als passende Erinnerung.

Die lokale ALS-Suche verwendet die Frage als Suchtext. Zugriffe auf den Speicher innerhalb eines Prozesses sind synchronisiert. Beschädigte Trainingsdaten werden beim Laden gemeldet und vor versehentlichem Überschreiben geschützt. Verwende pro Profil nur eine laufende Shell.

## Vergleich mit R3

Für den folgenden Versuch eine frische Kopie ohne altes Profil verwenden. Die Befehle einzeln in Nova Shell ausführen. Das manuelle Training bleibt im Profil erhalten.

```text
atheria init
atheria train qa --question "edge inference pressure rises" --answer "Reduce inference latency through local caching and adaptive workload distribution." --category edge
atheria train qa --question "How to maintain stability under computational pressure?" --answer "Preserve stable invariants and dynamically redistribute computational resources." --category stability
atheria train qa --question "How to improve distributed inference?" --answer "Balance workloads across available nodes and minimize communication overhead." --category inference
atheria search How can we maintain stability during server overload?
atheria search Wie kann ich die Stabilität bei einer Überlastung erhalten?
atheria search How do oak trees maintain stability during strong winds?
atheria search How does the human body maintain stability under blood pressure changes?
atheria explain How does the human body maintain stability under blood pressure changes?
```

Die ersten beiden Suchanfragen sollten je einen Treffer der Kategorie `stability` ergeben. Für die beiden anderen wird jeweils `[]` erwartet. `explain` zeigt auch abgelehnte Kandidaten mit `accepted` und `reason`.

## Zuordnungen korrigieren

Bei unbekannten Formulierungen kann R4 auch passende Antworten zurückhalten. Besonders deutsche Zusammensetzungen sind nur teilweise abgedeckt. Im obigen Beispiel lässt sich eine solche Formulierung gezielt bestätigen und wieder zurücknehmen.

```text
atheria feedback accept "Wie können wir bei Überlastung die Stabilität im Rechenzentrum erhalten?" "How to maintain stability under computational pressure?"
atheria search Wie können wir bei Überlastung die Stabilität im Rechenzentrum erhalten?
atheria feedback clear "Wie können wir bei Überlastung die Stabilität im Rechenzentrum erhalten?" "How to maintain stability under computational pressure?"
```

Mit `reject` statt `accept` sperrst du eine Zuordnung. Beide Argumente in Anführungszeichen setzen. Das zweite muss die gespeicherte Frage bezeichnen. Die Korrektur kann auch gleich normalisierte Varianten betreffen. Sie bleibt unter `userdata\.nova_shell_memory\atheria_feedback.json` erhalten. `clear` entfernt die Korrektur, die ursprüngliche Antwort bleibt gespeichert. Die Wortvektoren ändern sich dabei nicht.
