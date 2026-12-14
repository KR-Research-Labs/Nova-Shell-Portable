# Nova Memory

## Neue Versuche in R12

[Forschungsbericht R9 bis R12](./ForschungsberichtR9R12.md) · [Dimensionsanalyse](./PortableR12.md) · [Potenzgruppen](./PortableR11.md)

Mit `atheria dimension` prüfst du eine Gleichung. Die automatische Suche mit `--target` filtert Dimensionskonflikte. Für den Einstieg die Befehle in `R12-Test/Hubwerk.txt` über `paste` einlesen. Die Ergebnisse von R11 lassen sich mit `R11-Test/01-Mix.txt` und anschließend `02-Pruefung.txt` wiederholen.

## Modellprüfung seit R10

[Modellwahl, Grenzen und Befehlsdateien](./PortableR10.md) · [Download und Prüfstand](./BuildAndRelease.md)

Mit `atheria discover` speicherst du einen Ausgangslauf. Ergänze danach neue Objekte. Mit `mycelia validate` prüfst du die gespeicherten Modelle. `atheria summary` fasst den letzten Lauf zusammen. Die Befehle erwarten jeweils den Klassennamen.

Die Dateien im Ordner R10-Test bilden zwei getrennte Versuche. Verwende zuerst 01 und dann 02 für Messserie B oder zuerst 03 und dann 04 für die symbolische Suche. Öffne jede Textdatei einzeln, kopiere ihren Inhalt und tippe in Nova Shell `paste`. Kontrolliere die Vorschau und bestätige mit `alle`. Die Tests ergänzen dein Profil um synthetische Fakten.

R12 speichert den Vektorindex unter `userdata\.nova_shell_memory\vector_memory.db`. Die Frage-Antwort-Einträge von Atheria liegen getrennt in `atheria_training.json` im selben Ordner. Daher kann `doctor` einen Atheria-Eintrag und zugleich null Memory-Einträge anzeigen.

## Zweck

Nova Memory ist die semantische Speicherschicht fuer Shell- und Agentpfade. Die Seite erklaert Scope, Embedding und Retrieval im Projektkontext.

## Kernpunkte

- Memory ist in Namespace und Projekt gegliedert.
- Eintraege koennen explizit, aus Dateien oder indirekt aus Agentlaeufen entstehen.
- Die Memory-Schicht ist lokal und leichtgewichtig genug fuer schnelle Iteration.
- Agenten und Atheria koennen Memory als Kontextquelle verwenden.

## Praktische Nutzung

- Setze Namespace und Projekt bewusst, bevor du Inhalte schreibst.
- Nutze `--file` und `--meta` fuer nachvollziehbare Einbettungen aus echten Artefakten.
- Nutze `memory status`, wenn du Scope-Fehler vermutest.

## Testbare Einstiege

### Scope und Retrieval pruefen

```text
memory namespace docs
memory project wiki
memory embed --id intro "Nova-shell ist eine deklarative Runtime mit CLI und Mesh."
memory search "Mesh Runtime"
```

Erwartung:

- Der Eintrag wird im aktiven Scope gespeichert.
- Die Suche liefert einen semantisch passenden Treffer.

## Typische Fragen und Fehler

### Treffer liegen im falschen Projekt

- Namespace oder Projekt wurden vor dem Embed nicht gesetzt.
- Es wurde mit `--all` oder in einem anderen Scope gesucht.

## Verwandte Seiten

- [AgentsAndKnowledge](./AgentsAndKnowledge.md)
- [NovaAgents](./NovaAgents.md)
- [ExamplesAndRecipes](./ExamplesAndRecipes.md)
- [ProgrammingWithNovaShell](./ProgrammingWithNovaShell.md)
