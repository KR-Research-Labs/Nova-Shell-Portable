# Installation und Umzug

[Desktop 0.9.4 für Windows – MSI, Netzwerkmodi und Updates](./Desktop.md)

[Forschungsbericht R9 bis R12](./ForschungsberichtR9R12.md) · [Dimensionsanalyse](./PortableR12.md) · [Potenzgruppen](./PortableR11.md)

## Windows x64 Portable R12

[Windows-ZIP R12](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r12/Nova-shell-0.8.32-Windows-x64-Portable-R12.zip) · [Schnellstart](./QuickStart.md) · [Installation und Umzug](./Installation.md) · [Release und Prüfsummen](./BuildAndRelease.md)

Entpacke die Windows-ZIP und öffne `START.cmd` per Doppelklick. Für die lokalen Beispiele sind Python, Torch CPU, GCC und Zig/WASI enthalten. Befehle wie `doctor`, `py`, `atheria` und `ns.graph` gibst du in Nova Shell ein. PowerShell-Beispiele mit `.\START.cmd` starten im entpackten Ordner.

## Erststart

1. Verwende die vollständige Datei `Nova-shell-0.8.32-Windows-x64-Portable-R12.zip`. Die GitHub-Quellcodearchive enthalten keine Windows-Runtime.
2. Entpacke die ZIP vollständig in einen kurzen, beschreibbaren Pfad. Für Programm und Compiler-Cache empfehlen wir mindestens 4 GB freien Speicher. Leerzeichen sind möglich.
3. Öffne den Unterordner `Nova-shell`. Für die Übernahme eines alten Profils lies zuerst den nächsten Abschnitt. Für eine leere Installation starte direkt `START.cmd`.
4. Gib in Nova Shell `doctor` ein. Prüfe `executable`, `userdata` und `training_file`. Mit `exit` beendest du Nova Shell.

Die Portable Edition benötigt für diesen Ablauf weder ein systemweites Python noch pip, MSI oder Administratorrechte. Der Ordner muss beschreibbar sein.

## Von Portable R2 bis R11 umziehen

Schließe alle Nova-Fenster und kopiere den gesamten Ordner `userdata` neben die neue START.cmd. Behalte das Original als Sicherung.

## Altes Windows-Benutzerprofil importieren

Beende alle Nova-Prozesse. Starte im selben Windows-Konto vor dem ersten normalen Start der frischen R12-Kopie `IMPORT.cmd`. Prüfe Quelle und Ziel und bestätige mit `JA`. Das Skript kopiert den Ordner `%USERPROFILE%\.nova_shell_memory` nach `userdata\.nova_shell_memory`. Es lässt die Quelle unverändert und lehnt einen belegten Zielspeicher ab. Der frühere Shell-Verlauf und der getrennte Lens-Ordner gehören nicht zu diesem Import.

## R12 sichern oder verschieben

Beende Nova Shell und kopiere den gesamten Programmordner einschließlich `userdata`. Für eine Sicherung der persönlichen Nova-Daten kopiere `userdata` vollständig. Projektbezogene Dateien wie `.nova`, eigene Skripte und ausdrücklich gewählte Ausgabepfade separat sichern. Verteile nur eine saubere ZIP ohne eigene Daten, Protokolle oder Zugangsdaten.

| Inhalt | Pfad relativ zum entpackten Ordner |
| --- | --- |
| Python | `runtime\python.exe` |
| Atheria-Fragen und Antworten | `userdata\.nova_shell_memory\atheria_training.json` |
| Evolutionszustand | `userdata\.nova_shell_memory\atheria_evolution_state.json` |
| Forschungsläufe | `userdata\.nova_shell_memory\discovery.sqlite3` |
| Vektorspeicher | `userdata\.nova_shell_memory\vector_memory.db` |
| Lens | `userdata\.nova_lens` |
| Optionale Konfiguration | `userdata\config\.env` |
| Selbsttest per Doppelklick | `userdata\logs\Selbsttest.log` |

Einige Dateien entstehen erst bei Nutzung. Eigene Skripte, temporäre Dateien und Drittsoftware können andere Orte verwenden.

## Offline-Funktionen und Grenzen

Python 3.12.10, PyTorch 2.7.1 CPU, Atheria-Frageabruf und lokale C++20- und WASI-Tests funktionieren ohne Netz. Ein Sprachmodell und ein Modellserver sind separat einzurichten. Cloud-Provider, Live-RSS und entfernte Worker erfordern die jeweilige Verbindung. Für OpenCL-Berechnungen braucht Windows einen passenden Hardwaretreiber.

[Fehlersuche](./Troubleshooting.md) · [Downloads und Update](./BuildAndRelease.md)
