# Release 0.8.32 R2 für Windows x64

[Alle Dateien auf GitHub](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/tag/v0.8.32-r2)

| Download | Verwendung |
| --- | --- |
| `Nova-shell-0.8.32-Windows-x64-Portable-R2.zip` | Vollständige Neuinstallation mit Runtime |
| `Nova-shell-0.8.32-R2-Patch.zip` | Update der vorherigen Windows Portable 0.8.32 |
| `Nova-Sandbox-Test-R2.zip` | Separater Test mit Windows Sandbox |
| `SHA256SUMS.txt` | SHA-256 der drei ZIP-Dateien |

## Download prüfen

Öffne PowerShell im Downloadordner und vergleiche die Ausgabe mit dem Eintrag für dieselbe Datei in `SHA256SUMS.txt`.

```powershell
Get-FileHash -Algorithm SHA256 .\Nova-shell-0.8.32-Windows-x64-Portable-R2.zip
```

Bei einer Abweichung die Datei nicht starten. Das Sandbox-Skript muss zur ZIP-Version passen. Umbenennen ändert den Hash nicht.

## Update

Für eine Neuinstallation genügt die vollständige ZIP. Für den Patch alle Nova-Fenster schließen, die bisherige Installation sichern und den Inhalt des Patch-Unterordners `Nova-shell` über den bisherigen Programmordner kopieren. Für Daten aus dem alten Profil vor dem ersten Start [IMPORT.cmd verwenden](./Installation.md).

## Qualität prüfen

Starte `SELBSTTEST.cmd` für Speicherpfade, Windows x64, Torch CPU, Atheria-Import, Arrow, OpenCL-Import, C++ und WASI. Der separate Sandbox-Test prüft zusätzlich die ZIP, die aktiven Netzwerkadapter und die Herkunft der im Testprozess geladenen Python-Module und DLLs. Er liest seine Dateien aus der schreibgeschützten Freigabe und schreibt Protokolle in `C:\NovaTest` im Gast.

## Quellcode

Der Tag `v0.8.32-r2` gehört zum [Portable-Repository](https://github.com/KR-Research-Labs/Nova-Shell-Portable). Die GitHub-Quellcodearchive und die allgemeinen Build-Skripte ersetzen das Windows-Paket mit Runtime und Toolchains nicht. Die Drittkomponenten sind in `OFFLINE-PACKAGES.txt`, `OFFLINE-SOURCES.sha256` und `OFFLINE-LICENSES.txt` dokumentiert.
