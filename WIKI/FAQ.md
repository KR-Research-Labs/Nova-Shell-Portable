# FAQ

[Desktop 0.9.4 für Windows – MSI, Netzwerkmodi und Updates](./Desktop.md)

[Forschungsbericht R9 bis R12](./ForschungsberichtR9R12.md) · [Dimensionsanalyse](./PortableR12.md) · [Potenzgruppen](./PortableR11.md)

[Windows-ZIP herunterladen](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r12/Nova-shell-0.8.32-Windows-x64-Portable-R12.zip) · [Schnellstart](./QuickStart.md) · [Installation und Umzug](./Installation.md) · [Release und Prüfsummen](./BuildAndRelease.md)

Entpacke die Windows-ZIP und öffne `START.cmd` per Doppelklick. Für die lokalen Beispiele sind Python, Torch CPU, GCC und Zig/WASI enthalten. Befehle wie `doctor`, `py`, `atheria` und `ns.graph` gibst du in Nova Shell ein. PowerShell-Beispiele mit `.\START.cmd` starten im entpackten Ordner.

## Zweck

Die FAQ ist die Kurzfassung fuer wiederkehrende Fragen.
Die eigentliche Projektdokumentation liegt in den Architektur-, Referenz- und Beispielseiten dieser Wiki.

## Schnelle Einstiege

- [Home](./Home.md)
- [ExamplesAndRecipes](./ExamplesAndRecipes.md)
- [ClassReference](./ClassReference.md)
- [RuntimeMethodReference](./RuntimeMethodReference.md)

## Ist Nova-shell nur eine Shell?

Nein. Es ist Shell, Sprache und Runtime-Plattform zugleich.

Mehr dazu:

- [SystemOverview](./SystemOverview.md)
- [Architecture](./Architecture.md)

## Muss ich `.ns` benutzen?

Nein. Die CLI kann auch ohne deklarative Programme genutzt werden.
Fuer reproduzierbare Flows, Services und Agenten ist `.ns` aber der zentrale Pfad.

Mehr dazu:

- [NovaCLI](./NovaCLI.md)
- [NovaLanguage](./NovaLanguage.md)

## Gibt es verteilte Ausfuehrung?

Ja. Ueber Mesh, Worker und standardisierte Executor-Pfade.

Mehr dazu:

- [NovaMesh](./NovaMesh.md)
- [APIReference](./APIReference.md)

## Gibt es eine API?

Ja. Die Runtime kann eine HTTP-Control-Plane-API starten.

Mehr dazu:

- [APIReference](./APIReference.md)
- [RuntimeMethodReference](./RuntimeMethodReference.md)

## Gibt es Tests fuer `.ns`?

Ja. Es existiert ein dedizierter Toolchain-Testpfad.

Mehr dazu:

- [Testing](./Testing.md)
- [DevelopmentGuide](./DevelopmentGuide.md)

## Wo finde ich Klassen und Methoden?

In der Referenzschicht der Wiki:

- [ClassReference](./ClassReference.md)
- [ParserAndASTReference](./ParserAndASTReference.md)
- [RuntimeMethodReference](./RuntimeMethodReference.md)
- [CodeReferenceIndex](./CodeReferenceIndex.md)

## Wie pruefe ich schnell, ob meine Installation gesund ist?

Mit:

```text
doctor
```

## Wie beginne ich mit einem ersten echten Ablauf?

Mit:

```text
ns.graph examples\market_radar.ns
ns.check morning_briefing.ns
```

Danach weiter mit:

- [QuickStart](./QuickStart.md)
- [Tutorials](./Tutorials.md)

## Warum funktioniert `ns.graph`, aber `ns.run` nicht?

Dann ist die Syntax meist korrekt und das Problem liegt eher in Runtime, Tool, Provider oder Datenpfad.

Mehr dazu:

- [NovaRuntime](./NovaRuntime.md)
- [Troubleshooting](./Troubleshooting.md)

## Verwandte Seiten

- [QuickStart](./QuickStart.md)
- [Troubleshooting](./Troubleshooting.md)
- [GeneralLinks](./GeneralLinks.md)
