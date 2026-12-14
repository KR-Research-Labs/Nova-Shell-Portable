# Nova Shell Portable · Windows x64 · 0.8.32 R12

## Neue Versuche in R12

[Forschungsbericht R9 bis R12](./ForschungsberichtR9R12.md) · [Dimensionsanalyse](./PortableR12.md) · [Potenzgruppen](./PortableR11.md)

Mit `atheria dimension` prüfst du eine Gleichung. Die automatische Suche mit `--target` filtert Dimensionskonflikte. Für den Einstieg die Befehle in `R12-Test/Hubwerk.txt` über `paste` einlesen. Die Ergebnisse von R11 lassen sich mit `R11-Test/01-Mix.txt` und anschließend `02-Pruefung.txt` wiederholen.

## Modellprüfung seit R10

[Modellwahl, Grenzen und Befehlsdateien](./PortableR10.md) · [Download und Prüfstand](./BuildAndRelease.md)

Mit `atheria discover` speicherst du einen Ausgangslauf. Ergänze danach neue Objekte. Mit `mycelia validate` prüfst du die gespeicherten Modelle. `atheria summary` fasst den letzten Lauf zusammen. Die Befehle erwarten jeweils den Klassennamen.

Die Dateien im Ordner R10-Test bilden zwei getrennte Versuche. Verwende zuerst 01 und dann 02 für Messserie B oder zuerst 03 und dann 04 für die symbolische Suche. Öffne jede Textdatei einzeln, kopiere ihren Inhalt und tippe in Nova Shell `paste`. Kontrolliere die Vorschau und bestätige mit `alle`. Die Tests ergänzen dein Profil um synthetische Fakten.

[Windows-ZIP herunterladen](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases/download/v0.8.32-r12/Nova-shell-0.8.32-Windows-x64-Portable-R12.zip) · [Schnellstart](./QuickStart.md) · [Installation und Umzug](./Installation.md) · [Release und Prüfsummen](./BuildAndRelease.md)

Entpacke die Windows-ZIP und öffne `START.cmd` per Doppelklick. Für die lokalen Beispiele sind Python, Torch CPU, GCC und Zig/WASI enthalten. Befehle wie `doctor`, `py`, `atheria` und `ns.graph` gibst du in Nova Shell ein. PowerShell-Beispiele mit `.\START.cmd` starten im entpackten Ordner.

## Zweck

Diese Wiki ist die eigenstaendige Projektdokumentation fuer Nova-shell.
Sie beschreibt das Projekt aus sich selbst heraus und ist nicht als Verweissammlung auf andere Markdown-Texte aufgebaut.

## Startpunkte

- [Home](./Home.md)
- [GermanLanguage](./GermanLanguage.md)
- [Dokumentation](./Dokumentation.md)
- [QuickStart](./QuickStart.md)
- [Installation](./Installation.md)
- [ProgrammingWithNovaShell](./ProgrammingWithNovaShell.md)
- [nsCreate](./nsCreate.md)
- [nsReference](./nsReference.md)
- [nsPatterns](./nsPatterns.md)
- [NovaDecisionSystem](./NovaDecisionSystem.md)
- [NovaSemantics](./NovaSemantics.md)

## Kernbereiche

- [Architecture](./Architecture.md)
- [NovaCLI](./NovaCLI.md)
- [ProgrammingWithNovaShell](./ProgrammingWithNovaShell.md)
- [ShellCommandReference](./ShellCommandReference.md)
- [NovaLens](./NovaLens.md)
- [LensForDevelopers](./LensForDevelopers.md)
- [LensTroubleshooting](./LensTroubleshooting.md)
- [LensRecipes](./LensRecipes.md)
- [NovaLanguage](./NovaLanguage.md)
- [nsCreate](./nsCreate.md)
- [nsReference](./nsReference.md)
- [nsPatterns](./nsPatterns.md)
- [NovaRuntime](./NovaRuntime.md)
- [NovaDecisionSystem](./NovaDecisionSystem.md)
- [NovaSemantics](./NovaSemantics.md)
- [NovaAgents](./NovaAgents.md)
- [NovaMesh](./NovaMesh.md)
- [NSBlobGenerator](./NSBlobGenerator.md)
- [NovaSynthPredictiveEngineShifting](./NovaSynthPredictiveEngineShifting.md)
- [ZeroCopyFederatedLearningMesh](./ZeroCopyFederatedLearningMesh.md)
- [MyceliaAtheriaCoEvolution](./MyceliaAtheriaCoEvolution.md)
- [AtheriaContinuousEvolutionAndLiveStream](./AtheriaContinuousEvolutionAndLiveStream.md)
- [AtheriaVoice](./AtheriaVoice.md)
- [AtheriaALSForDevelopers](./AtheriaALSForDevelopers.md)
- [NovaMemory](./NovaMemory.md)
- [NovaTools](./NovaTools.md)
- [ExamplesAndRecipes](./ExamplesAndRecipes.md)
- [DecisionPatterns](./DecisionPatterns.md)
- [CEOAgentExamples](./CEOAgentExamples.md)
- [StandaloneSkillAgents](./StandaloneSkillAgents.md)
- [StandaloneSkillAgentsForDevelopers](./StandaloneSkillAgentsForDevelopers.md)
- [TutorialStandaloneSkillAgents](./TutorialStandaloneSkillAgents.md)
- [WatchMonitor](./WatchMonitor.md)
- [SystemGuardMonitor](./SystemGuardMonitor.md)
- [WatchMonitorQuickStart](./WatchMonitorQuickStart.md)
- [WatchMonitorReportReference](./WatchMonitorReportReference.md)
- [WatchMonitorAutomationAndAI](./WatchMonitorAutomationAndAI.md)
- [TutorialBlobSeeds](./TutorialBlobSeeds.md)
- [TutorialPredictiveFederatedCoevolution](./TutorialPredictiveFederatedCoevolution.md)
- [TutorialAtheriaALS](./TutorialAtheriaALS.md)
- [TutorialProjectWatchMonitor](./TutorialProjectWatchMonitor.md)
- [ClassReference](./ClassReference.md)
- [CodeReferenceIndex](./CodeReferenceIndex.md)
- [ParserAndASTReference](./ParserAndASTReference.md)
- [RuntimeMethodReference](./RuntimeMethodReference.md)
- [PageTemplate](./PageTemplate.md)

## Entwicklung und Betrieb

- [DevelopmentGuide](./DevelopmentGuide.md)
- [Testing](./Testing.md)
- [SecurityModel](./SecurityModel.md)
- [Troubleshooting](./Troubleshooting.md)
- [Roadmap](./Roadmap.md)

## Strategie und Nutzen

- [wirtschaftlicher_nutzen](./wirtschaftlicher_nutzen.md)
- [Whitepaper](./Whitepaper.md)
- [Was-es-Ist](./Was-es-Ist.md)

## Wie diese Wiki verwendet werden sollte

### Einstieg

Wenn du neu bist:

1. [Home](./Home.md)
2. [Dokumentation](./Dokumentation.md)
3. [QuickStart](./QuickStart.md)
4. [nsCreate](./nsCreate.md)
5. [nsReference](./nsReference.md)
6. [nsPatterns](./nsPatterns.md)
7. [NovaCLI](./NovaCLI.md)
8. [ExamplesAndRecipes](./ExamplesAndRecipes.md)
9. [StandaloneSkillAgents](./StandaloneSkillAgents.md)
10. [StandaloneSkillAgentsForDevelopers](./StandaloneSkillAgentsForDevelopers.md)
11. [TutorialStandaloneSkillAgents](./TutorialStandaloneSkillAgents.md)
12. [WatchMonitorQuickStart](./WatchMonitorQuickStart.md)
13. [SystemGuardMonitor](./SystemGuardMonitor.md)

### Technik und Architektur

Wenn du das System bauen oder erweitern willst:

1. [Architecture](./Architecture.md)
2. [SystemOverview](./SystemOverview.md)
3. [NovaLanguage](./NovaLanguage.md)
4. [nsCreate](./nsCreate.md)
5. [nsReference](./nsReference.md)
6. [nsPatterns](./nsPatterns.md)
7. [NovaRuntime](./NovaRuntime.md)
8. [AtheriaContinuousEvolutionAndLiveStream](./AtheriaContinuousEvolutionAndLiveStream.md)
9. [AtheriaVoice](./AtheriaVoice.md)
10. [AtheriaALSForDevelopers](./AtheriaALSForDevelopers.md)
11. [NovaLens](./NovaLens.md)
12. [LensForDevelopers](./LensForDevelopers.md)
13. [LensTroubleshooting](./LensTroubleshooting.md)
14. [LensRecipes](./LensRecipes.md)
15. [CodeReferenceIndex](./CodeReferenceIndex.md)
16. [WatchMonitor](./WatchMonitor.md)
17. [SystemGuardMonitor](./SystemGuardMonitor.md)

## Verwandte Seiten

- [Navigation](./Home.md)
- [GeneralLinks](./GeneralLinks.md)
- [ReviewsAndReadingPaths](./ReviewsAndReadingPaths.md)
