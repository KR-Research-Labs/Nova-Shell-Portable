# Nova Shell Portable 0.8.32 R10 für Windows x64

[Release auf GitHub](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/tag/v0.8.32-r10) · [Installation](./Installation.md) · [Forschung mit R10](./PortableR10.md)

## Downloads

| Datei | Verwendung |
| --- | --- |
| [Windows x64 Portable R10](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r10/Nova-shell-0.8.32-Windows-x64-Portable-R10.zip) | Vollständiges Paket mit Python 3.12.10, Torch CPU, GCC und Zig/WASI |
| [Sandbox-Starter](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r10/Nova-Shell-R10-Sandbox.zip) | Start mit oder ohne gemeinsame Zwischenablage |
| [SHA256SUMS-R10.txt](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r10/SHA256SUMS-R10.txt) | SHA-256 aller sieben Nutzdateien |
| [Testprotokoll](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r10/R10-Testprotokoll.txt) | Linux-Prüfungen und Grenzen |

Die automatisch erzeugten Quellcodearchive enthalten keine Windows-Runtime. Für den Umzug von R2 bis R9a das neue Paket separat entpacken und nach dem Schließen aller Nova-Prozesse den vollständigen Ordner `userdata` kopieren. Die alte Installation als Sicherung behalten.

## Prüfsumme

Öffne PowerShell im Downloadordner. Vergleiche die Ausgabe mit der Zeile für denselben Dateinamen im aktuellen Prüfsummenverzeichnis.

```powershell
Get-FileHash -Algorithm SHA256 .\Nova-shell-0.8.32-Windows-x64-Portable-R10.zip
```

Starte die ZIP bei abweichender Prüfsumme nicht. Verwende den Sandbox-Starter und die ZIP aus demselben Release.

## Windows Sandbox

Entpacke nur das Starterarchiv in einen leeren Ordner. Lege die unveränderte vollständige ZIP daneben. `R10-Offline.cmd` startet ohne Netzwerk und ohne gemeinsame Zwischenablage. `R10-Offline-Zwischenablage.cmd` erlaubt das Kopieren der Befehle zwischen Host und Gast. Beide Varianten prüfen die Prüfsumme und starten den Selbsttest. Sichere benötigte Ergebnisse außerhalb der Sandbox, bevor du sie schließt.

## Reproduzierbare Versuche

1. [Messserie B](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r10/R10-01-MessserieB.txt) und [Gegenprobe B](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r10/R10-02-PruefungB.txt)
2. [Symbolische Suche](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r10/R10-03-Formelsuche.txt) und [Neue Beobachtungen](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r10/R10-04-Gegenprobe.txt)

Die Testdaten sind auch im Unterordner R10-Test enthalten. Die Beispiele verändern den lokalen Wissensbestand. Verwende jede Versuchsreihe einmal in einem frischen Testprofil.

## Teststand

Der veröffentlichte Zwischenstand wurde unter Linux mit Python 3.12 geprüft. 112 Tests schlossen die 17 Zielprüfungen ein. Weitere 200 synthetische Fälle prüften unter anderem Rauschen und Populationen. Bei einem der 40 Geradenpaare blieb die Zuordnung eines Prüfpunkts offen. Der native Windows-Test ist noch ausstehend.

[Frühere Ausgabe R2](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/tag/v0.8.32-r2)
