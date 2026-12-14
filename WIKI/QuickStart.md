# Schnellstart für Windows x64

[Desktop 0.9.4 für Windows – MSI, Netzwerkmodi und Updates](./Desktop.md)

[Forschungsbericht R9 bis R12](./ForschungsberichtR9R12.md) · [Dimensionsanalyse](./PortableR12.md) · [Potenzgruppen](./PortableR11.md)

[Windows-ZIP R12](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r12/Nova-shell-0.8.32-Windows-x64-Portable-R12.zip) · [Schnellstart](./QuickStart.md) · [Installation und Umzug](./Installation.md) · [Release und Prüfsummen](./BuildAndRelease.md)

## Neue Versuche in R12

Mit `atheria dimension` prüfst du eine Gleichung. Die automatische Suche mit `--target` filtert Dimensionskonflikte. Für den Einstieg die Befehle in `R12-Test/Hubwerk.txt` über `paste` einlesen. Die Ergebnisse von R11 lassen sich mit `R11-Test/01-Mix.txt` und anschließend `02-Pruefung.txt` wiederholen.

## Modellprüfung seit R10

[Modellwahl, Grenzen und Befehlsdateien](./PortableR10.md) · [Download und Prüfstand](./BuildAndRelease.md)

Mit `atheria discover` speicherst du einen Ausgangslauf. Ergänze danach neue Objekte. Mit `mycelia validate` prüfst du die gespeicherten Modelle. `atheria summary` fasst den letzten Lauf zusammen. Die Befehle erwarten jeweils den Klassennamen.

Die Dateien im Ordner R10-Test bilden zwei getrennte Versuche. Verwende zuerst 01 und dann 02 für Messserie B oder zuerst 03 und dann 04 für die symbolische Suche. Öffne jede Textdatei einzeln, kopiere ihren Inhalt und tippe in Nova Shell `paste`. Kontrolliere die Vorschau und bestätige mit `alle`. Die Tests ergänzen dein Profil um synthetische Fakten.

Entpacke die Windows-ZIP und öffne `START.cmd` per Doppelklick. Für die lokalen Beispiele sind Python, Torch CPU, GCC und Zig/WASI enthalten. Befehle wie `doctor`, `py`, `atheria` und `ns.graph` gibst du in Nova Shell ein. PowerShell-Beispiele mit `.\START.cmd` starten im entpackten Ordner.

## Lokale CPU prüfen

Gib diese Zeilen in der gestarteten Nova Shell einzeln ein.

```text
doctor
py import torch
py print(torch.__file__)
py print(torch.tensor([6, 7]).prod().item())
```

Der Torch-Pfad liegt unter `runtime\Lib\site-packages\torch`. Die letzte Zeile ergibt `42`.

## Ein Programm prüfen

```text
ns.check morning_briefing.ns
ns.graph examples/market_radar.ns
```

Diese Befehle prüfen Struktur und Graph. Eine spätere Ausführung mit `ns.run` kann je nach Beispiel externe Daten oder Modelle benötigen.

## Optional einen Eintrag speichern

Dieser Test schreibt eine Frage und Antwort in deinen persönlichen Atheria-Speicher.

```text
atheria init
atheria train qa --question "Wie lautet der Testcode?" --answer "Komet-7319"
atheria chat Wie lautet der Testcode?
```

Erwartet wird `Komet-7319`. Beende die Shell mit `exit`, starte sie erneut und wiederhole nur die erste und letzte Zeile. So prüfst du den Abruf nach dem Neustart.

## Hilfe offline öffnen

`wiki open Home` baut die Hilfe aus `WIKI` unter `userdata\.nova\wiki-site` und öffnet sie über einen lokalen Server. Lass die Shell geöffnet. `wiki stop` beendet den Server. Alternativ kannst du `docs\index.html` direkt öffnen. Browser können die Suche bei direkt geöffneten Dateien einschränken.

Für den automatisierten Test öffne `SELBSTTEST.cmd` im Explorer. [Fehlersuche](./Troubleshooting.md) · [Befehle](./NovaCLI.md) · [Beispiele](./examples_index.md)
