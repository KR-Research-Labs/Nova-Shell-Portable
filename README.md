# Nova Shell Portable

R9a enthält den Eingabefix. START.cmd --check testet auch gemischte Blöcke mit chat und derive. R9a-Weberei.txt enthält nur Befehle für ein frisches Testprofil. Die Trainingsbefehle ändern den Wissensspeicher.

**Windows x64 · 0.8.32 R9a · Python 3.12.10 · PyTorch 2.7.1 CPU**

Nova Shell führt Python, C++20 und WebAssembly in einer lokalen Shell aus. Atheria speichert Fragen und Antworten im Programmordner und kann sie nach einem Neustart wieder abrufen.

[R9a-Änderungen und Prüffälle](RELEASE.md) · [Umzug von R2 bis R8](START.md)

## Schnellstart

1. Die Windows-ZIP aus dem Release vollständig in einen beschreibbaren Ordner entpacken. Für Installation und Compiler-Cache empfehlen wir mindestens 4 GB freien Speicher.
2. Im Ordner Nova-shell auf **START.cmd** doppelklicken.
3. Die Befehle einzeln eingeben oder den Block kopieren und in Nova Shell `paste` eintippen.

```text
doctor
py import torch
py print(torch.tensor([6, 7]).prod().item())
```

Die letzte Zeile gibt `42` aus. Python, Torch CPU, GCC und die WASI-Werkzeuge liegen im Release. Die von GitHub erzeugten Quellcodearchive enthalten keine Windows-Runtime.

## Atheria ausprobieren

```text
atheria init
atheria train qa --question "Wie lautet der Testcode?" --answer "Komet-7319"
atheria chat Wie lautet der Testcode?
```

Nach dem Neustart reichen die erste und die letzte Zeile. Der Testcode ist ein Beispiel. Die ZIP enthält keine trainierten Benutzerdaten.

## Umziehen und sichern

Alle Nova-Prozesse beenden und den vollständigen Ordner einschließlich `userdata` kopieren. Mit `doctor` lassen sich Speicherort und Trainingsdatei kontrollieren. Für den Import aus dem alten Windows-Profil vor dem ersten Start `IMPORT.cmd` ausführen. Ein belegtes Ziel wird nicht überschrieben. Eigene Daten und Zugangsdaten vor dem Weitergeben entfernen.

## Offline-Test

`SELBSTTEST.cmd` prüft unter anderem die Speicherpfade, Torch, Arrow, C++ und WASI. Der integrierte R9a-Test prüft Atheria und Mycelia in temporären Testprofilen.

R8 wurde in Windows Sandbox getestet. Für R9a steht dieser Durchlauf noch aus. OpenCL erfordert einen kompatiblen Treiber. GPU-Berechnungen und ein physischer USB-Umzug wurden dort nicht geprüft. Externe Dienste erfordern eine Verbindung. Ein lokales Sprachmodell ist nicht enthalten.

[Startanleitung](START.md) · [Projektbeschreibung](UPSTREAM.md) · [Ursprungsprojekt](https://github.com/kruemmel-python/Nova-shell) · [Apache 2.0](LICENSE) · [Drittsoftware](OFFLINE-LICENSES.txt)
