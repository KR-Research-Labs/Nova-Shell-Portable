# examples_quickstart

Die Dateilinks öffnen die Version auf GitHub und benötigen Internet. Offline findest du dieselben Dateien im entpackten Ordner unter `examples`. Die Pfade gelten ab dem Ordner mit `START.cmd`.

Diese Seite ist die Copy-Paste-Version zu [`examples.md`](./examples.md).
Hier stehen die vorhandenen Beispiele aus [`examples/`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/tree/v0.8.32-r10/examples/) so, dass du sie schnell starten, inspizieren und ausprobieren kannst.

## Vorbereitung

Alle Befehle sind fuer den entpackten Ordner mit `START.cmd` geschrieben.

### AI-Provider einmal aktivieren

Viele Agentenbeispiele nutzen `provider: shell` und `model: active`. Dafuer zuerst einen aktiven Provider setzen:

```text
ai use lmstudio <modellname>
ai config
```

### Struktur statt Ausfuehrung

Wenn du ein groesseres Beispiel erst lesen willst:

```text
ns.graph .\examples\<beispiel>.ns
```

## Sofort lokal nutzbare Beispiele

### [`examples/blob_runtime.ns`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/blob_runtime.ns)

```text
ns.run .\examples\blob_runtime.ns
```

Prueft und entpackt das Seed-Artefakt [`examples/blob_runtime_seed.nsblob.json`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/blob_runtime_seed.nsblob.json).

### [`examples/file_extension_scan.ns`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/file_extension_scan.ns)

```text
ns.run .\examples\file_extension_scan.ns
```

Erzeugt einen JSON-Report mit Dateigruppen nach Endung fuer das aktuelle Verzeichnis.

### [`examples/file_extension_scan_advanced.ns`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/file_extension_scan_advanced.ns)

```text
ai use lmstudio <modellname>
ns.run .\examples\file_extension_scan_advanced.ns
```

Fuehrt einen rekursiven Scan aus, erzeugt Summary, Agentenbewertung und HTML-Report.

### [`examples/decision_lifecycle_template.ns`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/decision_lifecycle_template.ns)

```text
ai use lmstudio <modellname>
ns.run .\examples\decision_lifecycle_template.ns
```

Zeigt einen kompletten Decision-Lifecycle mit mehreren Agentenrollen.

### [`examples/market_radar.ns`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/market_radar.ns)

```text
ai use lmstudio <modellname>
ns.run .\examples\market_radar.ns
```

Liest Markt- und RSS-Signale, bettet sie ein und erstellt eine Kurzbewertung.

### [`examples/federated_swarm_memory.ns`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/federated_swarm_memory.ns)

```text
ai use lmstudio <modellname>
ns.run .\examples\federated_swarm_memory.ns
```

Verdichtet lokale Findings zu einem federierten Memory-Summary.

### [`examples/mycelia_coevolution_lab.ns`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/mycelia_coevolution_lab.ns)

```text
ai use lmstudio <modellname>
ns.run .\examples\mycelia_coevolution_lab.ns
```

Erzeugt aus mehreren Prompts ein Population-Signal fuer Coevolution-Experimente.

## Plattform-, Mesh- und Clusterbeispiele

Diese Beispiele sind besonders gut fuer `ns.graph` und kontrollierte Runtime-Tests geeignet.

### [`examples/advanced_agent_fabric.ns`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/advanced_agent_fabric.ns)

```text
ns.graph .\examples\advanced_agent_fabric.ns
ns.run .\examples\advanced_agent_fabric.ns
```

Zeigt Service-, Package-, Agent- und Alert-Modellierung in einer gemeinsamen Fabric.

### [`examples/ai_os_cluster.ns`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/ai_os_cluster.ns)

```text
ns.graph .\examples\ai_os_cluster.ns
ns.run .\examples\ai_os_cluster.ns
```

Demonstriert einen Mesh- und Schedule-faehigen KI-Orchestrator.

### [`examples/consensus_fabric_cluster.ns`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/consensus_fabric_cluster.ns)

```text
ns.graph .\examples\consensus_fabric_cluster.ns
ns.run .\examples\consensus_fabric_cluster.ns
```

Zeigt Konsens, Trust Policies, Package und Service in einer Cluster-Konfiguration.

### [`examples/control_plane_runtime.ns`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/control_plane_runtime.ns)

```text
ns.graph .\examples\control_plane_runtime.ns
ns.run .\examples\control_plane_runtime.ns
```

Demonstriert Scheduler, Event-Trigger und einfachen Control-Plane-State.

### [`examples/distributed_pipeline.ns`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/distributed_pipeline.ns)

```text
ai use lmstudio <modellname>
ns.graph .\examples\distributed_pipeline.ns
ns.run .\examples\distributed_pipeline.ns
```

Zeigt Incident-Triage ueber Mesh, Agent und Tool-Publishing.

### [`examples/replicated_control_plane.ns`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/replicated_control_plane.ns)

```text
ns.graph .\examples\replicated_control_plane.ns
ns.run .\examples\replicated_control_plane.ns
```

Zeigt Replikationsendpunkte, Trust Policies und Event-Synchronisation.

### [`examples/secure_multi_tenant.ns`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/secure_multi_tenant.ns)

```text
ns.graph .\examples\secure_multi_tenant.ns
ns.run .\examples\secure_multi_tenant.ns
```

Demonstriert Rollen, TLS-Anforderungen und Tenant-Isolation.

### [`examples/service_package_platform.ns`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/service_package_platform.ns)

```text
ns.graph .\examples\service_package_platform.ns
ns.run .\examples\service_package_platform.ns
```

Zeigt Package-, Service- und Deployment-Bausteine.

## Standalone-Agentenbundles

### [`examples/composition_patterns_agents.ns`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/composition_patterns_agents.ns)

```text
ai use lmstudio <modellname>
ns.run .\examples\composition_patterns_agents.ns
agent list
```

Danach einen Spezialagenten auswaehlen:

```text
agent run composition_patterns_router "Ich habe zu viele Boolean-Props in einer React-Komponente."
```

### [`examples/react_best_practices_agents.ns`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/react_best_practices_agents.ns)

```text
ai use lmstudio <modellname>
ns.run .\examples\react_best_practices_agents.ns
agent list
```

Dann gezielt nutzen:

```text
agent run react_best_practices_router "Pruefe diesen React-Code auf Architektur- und Performance-Probleme."
```

### [`examples/react_native_skills_agents.ns`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/react_native_skills_agents.ns)

```text
ai use lmstudio <modellname>
ns.run .\examples\react_native_skills_agents.ns
agent list
```

Dann gezielt nutzen:

```text
agent run react_native_skills_router "Pruefe eine Expo-App auf typische React-Native-Probleme."
```

## Monitoring- und Guard-Beispiele

Für einen lokalen Test kannst du die Beispiele direkt aus dem entpackten Programmordner aufrufen. Prüfe zuerst die Struktur in Nova Shell.

```text
ns.graph examples/nova_project_monitor.ns
ns.graph examples/nova_system_guard.ns
```

Für den einmaligen Lauf in PowerShell im Ordner mit `START.cmd` gelten die folgenden Befehle. Die Beispiele können Berichte und Projektzustand schreiben.

```powershell
$env:NOVA_PROJECT_MONITOR_ONESHOT='1'
.\START.cmd -c "ns.run examples/nova_project_monitor.ns"
$env:NOVA_SYSTEM_GUARD_ONESHOT='1'
.\START.cmd -c "ns.run examples/nova_system_guard.ns"
```

## CEO-Beispielsystem

### Router laden

```text
ai use lmstudio <modellname>
ns.run .\examples\CEO_ns\CEO_Core.ns
agent run CEO_Core "Ich moechte eine CEO-Entscheidung bei steigender Nachfrage simulieren."
```

### Einzelne Rollen testen

#### [`examples/CEO_ns/StrategyAgent.ns`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/CEO_ns/StrategyAgent.ns)

```text
ai use lmstudio <modellname>
ns.run .\examples\CEO_ns\StrategyAgent.ns
agent run StrategyAgent "Enterprise-Nachfrage steigt stark, GPU-Kapazitaet wird knapp."
```

#### [`examples/CEO_ns/RiskAgent.ns`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/CEO_ns/RiskAgent.ns)

```text
ai use lmstudio <modellname>
ns.run .\examples\CEO_ns\RiskAgent.ns
agent run RiskAgent "Ein Partner fordert Kapital, waehrend die Kapazitaet knapp wird."
```

#### [`examples/CEO_ns/CapitalAgent.ns`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/CEO_ns/CapitalAgent.ns)

```text
ai use lmstudio <modellname>
ns.run .\examples\CEO_ns\CapitalAgent.ns
agent run CapitalAgent "Wir brauchen 250000 Euro fuer eine Kapazitaetserweiterung."
```

#### [`examples/CEO_ns/OperationsAgent.ns`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/CEO_ns/OperationsAgent.ns)

```text
ai use lmstudio <modellname>
ns.run .\examples\CEO_ns\OperationsAgent.ns
agent run OperationsAgent "GPU-Auslastung steigt ueber 87 Prozent, Partnerdruck nimmt zu."
```

#### [`examples/CEO_ns/ConsensusLayer.ns`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/CEO_ns/ConsensusLayer.ns)

```text
ai use lmstudio <modellname>
ns.run .\examples\CEO_ns\ConsensusLayer.ns
agent run ConsensusLayer "Strategie: expandieren. Risiko: mittel. Kapital: verfuegbar."
```

#### [`examples/CEO_ns/NarrativeAgent.ns`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/CEO_ns/NarrativeAgent.ns)

```text
ai use lmstudio <modellname>
ns.run .\examples\CEO_ns\NarrativeAgent.ns
agent run NarrativeAgent "Entscheidung: approve. Aktion: scale_enterprise_capacity."
```

#### [`examples/CEO_ns/ExecutionDispatcher.ns`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/CEO_ns/ExecutionDispatcher.ns)

```text
ai use lmstudio <modellname>
ns.run .\examples\CEO_ns\ExecutionDispatcher.ns
agent run ExecutionDispatcher "Entscheidung: approve. Kapital: reserviert. Owner: platform-ops."
```

### Voller Lifecycle

#### [`examples/CEO_ns/CEO_Lifecycle.ns`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/CEO_ns/CEO_Lifecycle.ns)

```text
ai use lmstudio <modellname>
ns.run .\examples\CEO_ns\CEO_Lifecycle.ns
```

Danach liegen Artefakte unter `examples\CEO_ns\.nova_ceo\`.

### Kontinuierlicher Runner

#### [`examples/CEO_ns/ceo_continuous_runtime.py`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/CEO_ns/ceo_continuous_runtime.py)

```powershell
.\runtime\python.exe .\examples\CEO_ns\ceo_continuous_runtime.py
```

Einmaliger Zyklus:

```powershell
$env:NOVA_CEO_ONESHOT='1'
.\runtime\python.exe .\examples\CEO_ns\ceo_continuous_runtime.py
```

## Code-Improvement-Beispielsystem

### Standardlauf

#### [`examples/code_improvement_ns/Code_Improve_Lifecycle.ns`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/code_improvement_ns/Code_Improve_Lifecycle.ns)

```text
ai use lmstudio <modellname>
ns.run .\examples\code_improvement_ns\Code_Improve_Lifecycle.ns
```

Das nutzt standardmaessig [`examples/code_improvement_ns/code_improvement_request.json`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/code_improvement_ns/code_improvement_request.json) und verarbeitet [`examples/code_improvement_ns/sample_target.py`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/code_improvement_ns/sample_target.py).

### Projektmodus

Projekt-Request aktivieren:

```powershell
Copy-Item .\examples\code_improvement_ns\code_improvement_project_request.json .\examples\code_improvement_ns\code_improvement_request.json -Force
ai use lmstudio <modellname>
ns.run .\examples\code_improvement_ns\Code_Improve_Lifecycle.ns
```

Danach arbeitet der Lifecycle gegen das Demo-Projekt:

- [`examples/code_improvement_ns/demo_project/clean_numbers.py`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/code_improvement_ns/demo_project/clean_numbers.py)
- [`examples/code_improvement_ns/demo_project/reporting.py`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/code_improvement_ns/demo_project/reporting.py)

### Report lesen

Nach dem Lauf:

```powershell
type .\examples\code_improvement_ns\.nova_code_improve\sample_target.report.json
```

## Daten- und Pipeline-Beispiele

### [`examples/items.csv`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/items.csv)

```powershell
data load examples/items.csv
```

Nur Preise:

```powershell
data load examples/items.csv | parallel py row["price"]
```

Mit AI-Zusammenfassung:

```text
ai use lmstudio <modellname>
data load examples/items.csv | parallel py row["price"] | ai prompt "Ist das teuer?"
```

Mit Memory:

```text
ai use lmstudio <modellname>
data load examples/items.csv | parallel py row["price"] | ai prompt "Ist das teuer?" | memory embed --id price_check
```

### [`examples/items_large.csv`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/items_large.csv)

```powershell
data load examples/items_large.csv
```

### [`examples/blob_runtime_seed.nsblob.json`](https://github.com/KR-Research-Labs/Nova-Shell-Portable/blob/v0.8.32-r10/examples/blob_runtime_seed.nsblob.json)

Direkt pruefen:

```powershell
blob verify .\examples\blob_runtime_seed.nsblob.json
```

Direkt entpacken:

```powershell
blob unpack .\examples\blob_runtime_seed.nsblob.json
```

## Wenn du nur drei Dinge ausprobieren willst

```text
ns.run .\examples\blob_runtime.ns
```

```text
ai use lmstudio <modellname>
ns.run .\examples\CEO_ns\CEO_Lifecycle.ns
```

```text
ai use lmstudio <modellname>
ns.run .\examples\code_improvement_ns\Code_Improve_Lifecycle.ns
```

## Verwandte Seiten

- [`examples_index.md`](./examples_index.md)
- [`examples.md`](./examples.md)
- [`examples_by_level.md`](./examples_by_level.md)
- [`examples_matrix.md`](./examples_matrix.md)
- [`ExamplesAndRecipes.md`](./ExamplesAndRecipes.md)
- [`CEOAgentExamples.md`](./CEOAgentExamples.md)
