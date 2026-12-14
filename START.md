# Windows x64 Portable R12

NOVA-SHELL 0.8.32  |  PORTABLE R12  |  WINDOWS x64

1. ZIP vollständig in einen kurzen, beschreibbaren Ordner entpacken.
2. Im entpackten Ordner Nova-shell die Datei START.cmd doppelklicken.
3. In der Shell zum Beispiel eingeben

   py print(6 * 7)
   py import torch
   py print(torch.__version__)
   ns.check morning_briefing.ns
   doctor json

Es ist kein einziger Setup-Schritt erforderlich. Für die Startskripte werden
kein systemweites Python, kein pip-Download und keine Administratorrechte
benötigt. Bitte nicht aus der ZIP-Ansicht starten. Für entpackte Daten und
temporäre Compilerdateien sind mindestens 4 GB freier Speicher empfohlen.
Ein kurzer Pfad vermeidet das klassische Windows-Pfadlimit. Im Ordner dürfen
Leerzeichen stehen. Die Ersteinrichtung von Compilercaches braucht etwas Zeit.

SELBSTTEST.cmd führt lokal unter anderem die Torch-Rechnung 6 x 7, Atheria-
Importe, Arrow, C++20 und C++ nach WebAssembly mit Wasmtime aus. Ergebnisse
stehen in userdata\logs\Selbsttest.log im entpackten Ordner. Alternativ START.cmd --check
in einem Terminal aufrufen.

Die CPU-Version von Torch braucht keine NVIDIA-GPU. Für echte OpenCL-Kernel
ist ein installierter, zum Gerät passender OpenCL-Treiber erforderlich.
Der ICD-Loader ist enthalten. Ein fehlendes Gerät verhindert den Shellstart
nicht. Online-Anbieter, Websuche, Live-RSS und entfernte Worker benötigen
weiterhin ihre jeweiligen Dienste. Lokale Modellserver und deren Modelle
sind nicht mitgeliefert. Die Shell kann ohne Internet starten und lokale
Befehle ausführen. Die Edition ist keine Netzwerksperre.

C++20 verwendet den enthaltenen GCC für x64. cpp.sandbox verwendet den
enthaltenen Zig/Clang-Compiler und WASI Preview 1 ohne C++-Exceptions.
Das erste Kompilieren kann länger dauern. Ein als fehlend gemeldetes
emcc oder MSVC cl in doctor betrifft alternative Compiler.

PORTABLE R12  |  Daten und Umzug

Für eine leere Installation START.cmd starten. Der Ordner userdata wird
automatisch angelegt. doctor zeigt userdata und training_file an.
Alle Nova-Prozesse vor dem Kopieren beenden. Den gesamten Ordner Nova-shell
einschließlich userdata kopieren. Für eine reine Sicherung des persönlichen
Speichers den ganzen Ordner userdata sichern. Er kann vertrauliche Daten,
Verlauf und Zugangsdaten enthalten. Nur die frische ZIP weitergeben.

Atheria, Mycelia und Vektordaten liegen unter userdata\.nova_shell_memory.
Die Frage-Antwort-Einträge stehen dort in atheria_training.json.
Lens, Verlauf, Wiki-Ausgabe und RSS-Standardzustand liegen unter userdata.
Optionale Konfiguration in userdata\config\.env. Projektdateien wie .env,
.nova und explizite Ausgabeziele bleiben projektbezogen. Fremdprogramme,
Treiber, temporäre Dateien und eigene Skripte können andere Orte nutzen.
Diese Edition erzwingt keine Dateisystem- oder Netzwerksperre.

Update von Portable R2 bis R11
R12 in einen neuen Ordner entpacken. Alle Nova-Fenster schließen.
Für den Umzug den eigenen Ordner userdata aus R2 bis R11 vor dem ersten Start
in den frischen R12-Ordner neben START.cmd kopieren. Altversion als Sicherung
behalten. Für vergleichbare Ergebnisse eine neue Population erstellen.
Details und Grenzen stehen in RELEASE.md.

Optionaler Import aus einem älteren Windows-Benutzerprofil
Alle Nova-Fenster schließen. In einer frisch entpackten Kopie VOR dem
ersten normalen Start IMPORT.cmd ausführen und JA eingeben. Nur im selben
Windows-Konto verfügbar. Kopiert den gesamten alten .nova_shell_memory
inklusive Datenbanken. Kein Zusammenführen, keine Löschung der Quelle.
Separater Verlauf und bisheriger Lens-Ordner sind nicht Teil des Imports.
Eine geschlossene Windows Sandbox verliert ihre lokalen Daten.
Ein bestehendes Paket ab R2 mit userdata braucht keinen Import.

Kontrolle nach dem Umzug
doctor
atheria init
atheria chat Wie lautet der Testcode?
Die Antwort hängt vom eigenen Training ab. Die ZIP enthält keine Testdaten.

Paketstände in OFFLINE-PACKAGES.txt und Eingangsprüfsummen in
OFFLINE-SOURCES.sha256. Hinweise zu Drittsoftware in OFFLINE-LICENSES.txt.

Prüfstatus dieser Auslieferung
Die Windows-Laufzeit und Toolchains stammen aus R2. Der R12-Test lief
unter Linux mit Python 3.12. Die R12-Versuche Hubwerk und Prüfstand bestanden unter Windows. Der vollständige Selbsttest in der Windows Sandbox bestand alle 26 Prüfbereiche, darunter 126 automatisierte Tests in zwölf Testsuiten.
SELBSTTEST.cmd prüft zusätzlich die Fälle von R3 bis R12 in temporären Testprofilen.
