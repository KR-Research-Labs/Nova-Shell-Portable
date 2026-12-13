## Windows x64 · Portable Edition R2

Für eine Neuinstallation **Nova-shell-0.8.32-Windows-x64-Portable-R2.zip** herunterladen, vollständig entpacken und START.cmd doppelklicken. Python 3.12.10, Torch 2.7.1 CPU, GCC und Zig/WASI sind enthalten. GitHubs Source-Code-Archive enthalten nur den Quellcode.

### Was sich in R2 ändert

- Atheria, Vektordatenbank, Mycelia und Verlauf werden unter `userdata` gespeichert.
- `doctor` zeigt den aktiven Datenordner und die Trainingsdatei.
- `IMPORT.cmd` übernimmt auf Wunsch den bisherigen Speicher aus dem Windows-Profil. Vor dem ersten Start ausführen.
- Der Selbsttest kontrolliert zusätzlich die Speicherpfade.

### Weitere Downloads

- **Nova-shell-0.8.32-R2-Patch.zip** aktualisiert ausschließlich die vorherige Windows Portable 0.8.32. Nova schließen, sichern und den Inhalt des enthaltenen Nova-shell-Ordners über die Installation kopieren.
- **Nova-Sandbox-Test-R2.zip** enthält die Offline-Testumgebung mit Anleitung.
- **SHA256SUMS.txt** enthält die Prüfsummen aller drei ZIP-Dateien.

Die lokalen CPU-Funktionen wurden in einer Windows Sandbox ohne Netzwerk getestet. OpenCL-Hardware und ein physischer Laufwerkswechsel bleiben ungeprüft. Online-Dienste und externe Modelle sind separat einzurichten.
