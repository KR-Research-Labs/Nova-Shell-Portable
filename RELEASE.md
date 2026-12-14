# Nova Shell 0.8.32 Portable R3 · Windows x64

Die Revisionsnummer bezieht sich auf die portable Ausgabe. Die Basisversion bleibt 0.8.32. START.cmd und doctor zeigen R3 an. In doctor json heißt das Feld portable_revision.

## Start und Update

Die vollständige ZIP in einen kurzen, beschreibbaren Pfad entpacken und START.cmd doppelklicken. Python 3.12.10, Torch 2.7.1 CPU, GCC und Zig/WASI stammen aus dem R2-Paket. Kein Download beim lokalen Start. SELBSTTEST.cmd führt die lokalen Prüfungen aus und protokolliert sie in userdata/logs/Selbsttest.log.

Für ein Update alle Nova-Prozesse schließen und den R2-Ordner sichern. Wahlweise den Inhalt des Patch-Ordners Nova-shell in eine Kopie der unveränderten R2-Installation übertragen und gleichnamige Dateien ersetzen. Der Patch enthält kein userdata. Alternativ die vollständige R3-ZIP separat entpacken und vor dem ersten Start das bisherige userdata hineinkopieren. IMPORT.cmd dient ausschließlich dem älteren Windows-Profil. Eigene Quellcodeänderungen vorher abgleichen.

Für Vergleichsläufe eine neue Population verwenden. Gespeicherte R2-Fitnesshistorien werden nicht umgerechnet und können sonst in den Durchschnitt einfließen. Die frühere R2-Sandbox-Prüfsumme gilt ausschließlich für R2.

## Atheria

Exakte Fragen erhalten Vorrang. Die Suche prüft zuerst inhaltliche Begriffe, entfernt häufige Funktionswörter und berücksichtigt eine kleine Liste deutscher und englischer Begriffsgruppen in nova/relevance.py. Je nach Anzahl der Suchbegriffe sind eine, zwei oder drei Übereinstimmungen erforderlich. Treffer nur im Antworttext brauchen mindestens zwei Begriffe. Anschließend ordnen Poincaré-Ähnlichkeit (82 %) und Begriffsübereinstimmung (18 %) die Kandidaten. Antwortlänge gibt keine Punkte. Vorhandene R2-Vektoren bleiben verwendbar.

Die Regeln wurden an den dokumentierten Prüfbeispielen und zusätzlichen Kontrollfragen geprüft. Es handelt sich um Heuristiken. Freie Paraphrasen können abgewiesen werden und ähnliche Begriffe können Fehlzuordnungen verursachen. Scores sind keine Wahrscheinlichkeiten. Bei fehlender Evidenz liefert die Suche eine leere Liste und der Chat kennzeichnet fehlendes Wissen. Die Testfragen sind keine eingebauten Ausnahmen.

## Mycelia

Im lokalen Atheria-Pfad steuert die Aufgabe die QA-Suche. Expliziter Aufgabentext hat Vorrang vor ergänzendem Kontext. Mycelia vergleicht die Hauptantwort mit der Aufgabe und passenden gespeicherten Antworten. Zusatzerinnerungen und Statuszeilen fließen dort nicht in die Textbewertung ein. Die interne Systemanweisung wird nicht mehr als Antwort ausgegeben.

success protokolliert die Ausführung. abstained kennzeichnet kontrolliertes Nichtwissen. eligible zeigt die Zulassung zur fachlichen Wertung. Bei Fehlern, Enthaltung oder fehlender Übereinstimmung beträgt die Fitness null. Wiederholungen fließen in die Diversität ein. Der Atheria-Trefferwert erhöht keine Invariantenmetrik mehr. Technische Zuverlässigkeit wird separat gemeldet. Die Punktzahl misst Textübereinstimmung und liefert keinen Beweis für Verständnis oder Richtigkeit. Spezies-Champions können die Zielgröße überschreiten.

## Offline-Test

SELBSTTEST.cmd enthält fünf R3-Testfälle mit temporären Profilen. Darin werden ein leerer Speicher, Neustart des Speichers, drei Trainingspaare, alternative Formulierungen, die Eichenfrage, Zufallszeichen, Diversität und eine Population über 25 Zyklen geprüft. Die Anzahl der Bewertungen kann je nach Nachkommen variieren. Die eigenen Trainingsdaten werden nicht als Testdaten benutzt.

Für einen separaten R3-Test in der Windows-Eingabeaufforderung aus dem Paketordner ausführen.

```cmd
runtime\python.exe -s -B -X utf8 portable_r3_test.py
```

Der integrierte Test ist lokal unter Python 3.12 mit Torch 2.7.1 CPU geprüft. Der native Start der R3-Ausgabe unter Windows steht aus. Die mitgelieferten WIKI- und HTML-Seiten beschreiben den R2-Stand. Für die geänderten Funktionen gilt dieses Dokument.
