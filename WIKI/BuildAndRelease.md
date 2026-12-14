# Nova Shell Portable 0.8.32 R12 für Windows x64

[Desktop 0.9.4 für Windows – MSI, Netzwerkmodi und Updates](./Desktop.md)

[Release auf GitHub](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/tag/v0.8.32-r12) · [Installation](./Installation.md) · [Dimensionsanalyse](./PortableR12.md)

## Downloads

| Datei | Verwendung |
| --- | --- |
| [Windows x64 Portable R12](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r12/Nova-shell-0.8.32-Windows-x64-Portable-R12.zip) | Vollständiges Paket mit Python 3.12.10, Torch CPU, GCC und Zig/WASI |
| [Sandbox-Starter](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r12/Nova-Shell-R12-Sandbox.zip) | Start mit oder ohne gemeinsame Zwischenablage |
| [SHA256SUMS-R12.txt](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r12/SHA256SUMS-R12.txt) | SHA-256 der Release-Dateien |
| [Testprotokoll](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r12/R12-Tests.txt) | Linux-Prüfungen und Grenzen |

Die automatisch erzeugten Quellcodearchive enthalten keine Windows-Runtime. Für den Umzug von R2 bis R11 das neue Paket separat entpacken und nach dem Schließen aller Nova-Prozesse den vollständigen Ordner `userdata` kopieren. Die alte Installation als Sicherung behalten.

## Prüfsumme

Öffne PowerShell im Downloadordner. Vergleiche die Ausgabe mit der Zeile für denselben Dateinamen im aktuellen Prüfsummenverzeichnis.

```powershell
Get-FileHash -Algorithm SHA256 .\Nova-shell-0.8.32-Windows-x64-Portable-R12.zip
```

Starte die ZIP bei abweichender Prüfsumme nicht. Verwende den Sandbox-Starter und die ZIP aus demselben Release.

## Windows Sandbox

Entpacke nur das Starterarchiv in einen leeren Ordner. Lege die unveränderte vollständige ZIP daneben. `R12-Offline.cmd` startet ohne Netzwerk und ohne gemeinsame Zwischenablage. `R12-Offline-Zwischenablage.cmd` erlaubt das Kopieren der Befehle zwischen Host und Gast. Beide Varianten prüfen die Prüfsumme und starten den Selbsttest. Sichere benötigte Ergebnisse außerhalb der Sandbox, bevor du sie schließt.

## Versuche und Forschungsbericht

[Forschungsbericht R9 bis R12](./ForschungsberichtR9R12.md) · [Dimensionsanalyse](./PortableR12.md) · [Potenzgruppen](./PortableR11.md)

- [Bericht mit Windows-Abnahme](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r12/ForschungsberichtR9R12-Windows.md) · [Windows-Selbsttest](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r12/R12-Windows-Selbsttest.txt) · [SHA-256 der Ergänzungen](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r12/SHA256SUMS-R12-Nachtrag.txt)
- [Versuchsdaten mit Skript](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r12/Research-R9-R12.zip)
- [Hubwerk](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r12/Hubwerk.txt) und [elektrischer Prüfstand](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r12/Pruefstand.txt) sind auch im Unterordner R12-Test enthalten.
- R11-Test enthält zwei aufeinanderfolgende Blöcke für die Potenzgruppen. R10-Test enthält die Versuche zur statistischen und symbolischen Modellwahl.

## Prüfstand

Unter Linux bestanden 126 automatisierte Tests. Das Skript robustheit.py untersucht zusätzlich 3.200 simulierte Reihen. Die R12-Versuche Hubwerk und Prüfstand bestanden unter Windows. Der vollständige Selbsttest in der Windows Sandbox bestand alle 26 Prüfbereiche, darunter 126 automatisierte Tests in zwölf Testsuiten. Die Windows-Versuche F und G stammen aus R11. Nur ein frisches Testprofil verwenden, da die Trainingsbefehle Fakten speichern.

[Archiv R10](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/tag/v0.8.32-r10) · [Archiv R2](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/tag/v0.8.32-r2)
