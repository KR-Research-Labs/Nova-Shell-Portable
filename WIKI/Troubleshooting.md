# Troubleshooting

## Zweck

Diese Seite sammelt typische Stoerungsbilder in Nova-shell und nennt die ersten sinnvollen Diagnosekommandos.

## Start und Diagnose

Öffne `START.cmd` im entpackten Programmordner. Gib dort `doctor` ein. In PowerShell im selben Ordner funktioniert auch `.\START.cmd -c "doctor"`.

## START.cmd fehlt oder bricht ab

Prüfe, ob du die [vollständige Windows-ZIP](./BuildAndRelease.md) geladen und vollständig entpackt hast. Im Ordner müssen `runtime\python.exe`, `toolchains` und `portable_data.py` vorhanden sein. Verwende einen kurzen, beschreibbaren Pfad. Starte `SELBSTTEST.cmd` und prüfe `userdata\logs\Selbsttest.log`.

## Atheria findet alte Einträge nicht

Prüfe `training_file` mit `doctor`. Für ein altes Benutzerprofil gilt die [Importanleitung](./Installation.md). Ein leerer Speicher ist bei einer frischen Kopie normal.

## `.ns`-Datei laedt nicht

- Syntax pruefen
- Imports pruefen
- Namen von Flows und Ressourcen pruefen
- mit `ns.graph` den kompilierten Graph kontrollieren

## API antwortet nicht

- Host und Port pruefen
- Auth-Token pruefen
- Runtime- und Control-Plane-Status mit `ns.status` pruefen

## Mesh-Task laeuft nicht

- Worker-Registrierung pruefen
- Capability-Match pruefen
- Trust- und TLS-Anforderungen pruefen
- verifizieren, ob der Task lokal funktioniert, bevor er verteilt wird

## `cpp.sandbox` oder WASM-Pfade scheitern

- `doctor` auf `wasm_cpp` und `wasmtime` prüfen. Für den gebündelten Zig/WASI-Pfad ist `emcc` optional.
- minimalen Test mit `cpp.sandbox int main(){ return 0; }` ausfuehren

## Wiki-Befehle funktionieren nicht

- pruefen, ob der installierte Build das `wiki`-Kommando bereits enthaelt
- `wiki build` im Projektroot ausfuehren
- Schreibrechte für `userdata` prüfen und `wiki open Home` in Nova Shell ausführen

## Watch Monitor zeigt keine Aenderungen oder keine AI-Bewertung

Fuer den projektbezogenen Beobachter gibt es eine eigene Detailseite:

- [WatchMonitorTroubleshooting](./WatchMonitorTroubleshooting.md)

## Lens zeigt leere Replays oder fragwuerdige Hash-Dateien

Fuer `userdata/.nova_lens`, `lineage.db`, `cas/`, fehlende Hash-Referenzen und sichere
Cleanup-Regeln gibt es eine eigene Detailseite:

- [LensTroubleshooting](./LensTroubleshooting.md)

## Verwandte Seiten

- [Testing](./Testing.md)
- [OperationsAndObservability](./OperationsAndObservability.md)
- [NovaCLI](./NovaCLI.md)
- [WatchMonitorTroubleshooting](./WatchMonitorTroubleshooting.md)
- [LensTroubleshooting](./LensTroubleshooting.md)
