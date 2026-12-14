## Nova Shell Portable R12 · Windows x64

[Windows-Vollversion](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r12/Nova-shell-0.8.32-Windows-x64-Portable-R12.zip) · [Forschungsbericht](https://kr-research-labs.github.io/Nova-Shell-Portable/ForschungsberichtR9R12.html) · [Prüfsummen](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r12/SHA256SUMS-R12.txt)

R12 prüft die Dimensionen symbolischer Ausdrücke und meldet fehlende Faktoren. Die integrierte Suche aus R11 trennt zwei bis fünf Potenzgruppen mit gemeinsamen oder verschiedenen Exponenten. Im Ordner R12-Test stehen zwei vollständige Beispiele.

- `atheria dimension Hubwerk Arbeit = Kraft * Hub` prüft die Einheiten nach dem Einlesen von Hubwerk.txt.
- `atheria discover Pruefstand --target P U I` untersucht die Messreihe aus Pruefstand.txt.
- `mycelia validate` prüft neue Beobachtungen an einer gespeicherten Basis.

### Wissenschaftlicher Bericht R9 bis R12

[Bericht mit Windows-Abnahme](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r12/ForschungsberichtR9R12-Windows.md) · [Windows-Selbsttest](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r12/R12-Windows-Selbsttest.txt) · [SHA-256 der Ergänzungen](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r12/SHA256SUMS-R12-Nachtrag.txt)

Die ursprünglichen ZIP-Dateien und der frühere Bericht bleiben mit ihren Prüfsummen erhalten. Der verlinkte Nachtrag dokumentiert den inzwischen abgeschlossenen Windows-Selbsttest.

Der Bericht dokumentiert die Webstuhl-Gegenprobe, die Rekonstruktion von Mondbahnen, drei simulierte Audiokennlinien und die Dimensionsprüfung. Die zusätzliche Rauschstudie umfasst 3.200 Simulationen. Bei einer logarithmischen Standardabweichung von 0,006 gelang die vollständige Einteilung in 200 von 200 Mischungen, bei 0,020 in 9 von 200. Eingabedaten, Skript und CSV liegen in Research-R9-R12.zip und in der Vollversion.

### Installation und Prüfstand

Die vollständige ZIP in einen neuen Ordner entpacken. Für den Umzug alle Nova-Fenster schließen, userdata kopieren und die alte Version als Sicherung behalten. Vor dem ersten interaktiven Start `START.cmd --check` ausführen. Für die Sandbox den Starter aus diesem Release neben die ungeöffnete Vollversion entpacken. Die früher im Chat verteilte R12-ZIP hat wegen der ergänzten Dokumentation eine andere Prüfsumme.

126 automatisierte Tests unter Linux bestanden. Die R12-Versuche Hubwerk und Prüfstand bestanden unter Windows. Der vollständige Selbsttest in der Windows Sandbox bestand alle 26 Prüfbereiche, darunter 126 automatisierte Tests in zwölf Testsuiten. Diese Version enthält Python 3.12.10, Torch CPU und Windows-Toolchains. Die automatisch erzeugten Quellcodearchive enthalten keine Windows-Runtime.
