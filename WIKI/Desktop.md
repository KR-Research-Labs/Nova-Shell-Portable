# Nova Shell Desktop 0.9.4 für Windows x64

Die Desktop-Ausgabe installiert die Nova-Shell-Runtime 0.8.32 R12 mit einem Starter, Netzwerkmodi und einem Update-Manager. Wer die Shell ohne Installation vom USB-Stick starten möchte, folgt der [Anleitung für Portable R12](./Installation.md). Die hier gezeigten Befehle mit dem Präfix `nova` gehören zum Desktop-Starter.

## Installation und erster Start

1. Prüfe die Herkunft der Datei `Nova-Desktop-0.9.4-x64.msi`. Der dokumentierte Build ist nicht mit Authenticode signiert. Die Prüfsumme unten gilt nur für diese MSI.
2. Plane mindestens 4 GB freien Platz auf dem Laufwerk des Benutzerprofils ein. Python ist enthalten. Starte die MSI und wähle bei Bedarf Startmenüeintrag, Beispiele und Dokumentation aus.
3. Öffne im Startmenü **Nova Shell Desktop**. Ein zusätzlicher Eintrag **Nova-shell** kann zu einer älteren, separaten Installation gehören. Prüfe im Zweifel das Verknüpfungsziel.
4. Beim ersten Start entpackt der Starter die Runtime und prüft eine Python-Rechnung. Gib danach die folgenden Befehle einzeln ein.

```text
nova version
nova update status
nova network status
py print(6 * 7)
```

Erwartet werden Desktop 0.9.4, Runtime 0.8.32-r12 und als Rechenergebnis `42`. Neue Profile starten standardmäßig offline, mit manuellen Updates im Stable-Kanal. Vorhandene Profile können abweichende Einstellungen haben.

[Release-Übersicht](https://github.com/KR-Research-Labs/Nova-Shell-Portable/releases) · [Portable-Schnellstart](./QuickStart.md)

### MSI in PowerShell prüfen

```powershell
Get-FileHash -Algorithm SHA256 .\Nova-Desktop-0.9.4-x64.msi
```

SHA-256 des unsignierten Builds mit 497.369.088 Bytes

```text
095403e3e6118a35e769930e3ef4c5e76615c84d1a15c75614f5117b3186ce19
```

## Internetzugriff für Agenten

Die Einstellung gilt für die Sitzung und wird im Profil gespeichert. Speichere Projekte und beende laufende Jobs vor einem Moduswechsel. Wähle jeweils einen Modus. Verwende für diese interaktiven Befehle keine Sammelausführung über `paste` und `alle`.

| Befehl | Wirkung |
|---|---|
| `nova network status` | Zeigt `offline`, `online` oder die gespeicherte Hostliste. |
| `nova network online` | Startet die Sitzung ohne den Python-Netzwerkfilter. Dienste können eigene Zugangsdaten verlangen. |
| `nova network restricted` | Ersetzt die Hostliste und startet die Shell mit eingeschränktem Zugriff. |
| `nova network offline` | Leert die Hostliste und aktiviert den Python-Filter. Interne asyncio-Socketpaare bleiben möglich. |
| `nova network sandbox` | Öffnet eine separate Sitzung mit leerem Profil und deaktiviertem Netzwerk. Windows Sandbox muss verfügbar sein. |

### Nur bestimmte Quellen erlauben

Gib am Shell-Prompt diesen einzelnen Befehl ein.

```text
nova network restricted
```

Bestätige die Frage nach dem Sitzungsende mit genau **JA** und drücke Enter. Warte, bis die Frage nach den erlaubten DNS-Namen erscheint. Füge erst dann die folgende Zeile direkt mit Strg+V ein und drücke Enter.

```text
arxiv.org export.arxiv.org api.github.com api.open-meteo.com
```

Trenne Hostnamen mit Leerzeichen. Lass Protokoll, Pfade, Kommas und Anführungszeichen weg. Nenne benötigte Subdomains einzeln. Prüfe nach dem Neustart mit `nova network status`, welche Einträge gespeichert wurden. Die Anzeige allein bestätigt noch keine erfolgreiche Anfrage.

### Eingabefehler beheben

- **Python-Netzzugriff zeigt eine Liste mit paste.** Die DNS-Abfrage hat das Wort als Hostnamen gespeichert. Wiederhole `nova network restricted` mit der vollständigen gewünschten Liste. Gib an der DNS-Abfrage direkt die Namen ein.
- **Nach Ja oder ja erscheint keine DNS-Abfrage.** In 0.9.4 akzeptiert der Dialog nur `JA`. Andere Eingaben brechen den Wechsel ab. Bei einer Befehlswarteschlange kann dann schon der nächste Befehl laufen.
- **Die Shell meldet, arxiv.org sei kein Befehl.** Die Liste wurde am normalen Shell-Prompt eingegeben. Beginne erneut mit dem Einzelbefehl und warte auf die DNS-Abfrage.
- **Eine Quelle ist trotz Freigabe nicht erreichbar.** Prüfe, ob die URL auf einen anderen Host weiterleitet. Ergänze benötigte Zielnamen gezielt und gib die gesamte Liste erneut an.

### Grenzen des Filters

Restricted löst die Hostnamen beim Start auf. Der Python-Filter prüft Verbindungen anhand der ermittelten IPv4- und IPv6-Adressen und der Ports 80 und 443. Mehrere Websites können sich eine IP-Adresse teilen. Native Bibliotheken und Kindprozesse können außerhalb des Filters kommunizieren. Verwende für eine getrennte Sitzung ohne Netzwerk die Windows Sandbox. Der Update-Manager arbeitet unabhängig vom Agentenfilter.

## Updates und Datensicherung

| Befehl | Zweck |
|---|---|
| `nova update help` | Verfügbare Desktop-Befehle anzeigen. |
| `nova update status` | Aktive Version und Datenpfad prüfen. |
| `nova backup` | Nach Sitzungsende eine Kopie von userdata anlegen. |
| `nova update check` / `nova update info` | GitHub abfragen und verfügbare Versionsinformationen ansehen. |
| `nova update` | Ein neueres kompatibles, signiertes Paket nach Bestätigung installieren. |
| `nova update local` | Den vollständigen Pfad zu einer vertrauenswürdigen .nup-Datei eingeben. |
| `nova update history` | Bisherige Änderungen anzeigen. |
| `nova update rollback` | Zum vorherigen Stand wechseln und die Automatik abschalten. |
| `nova update repair` | Die mitgelieferte Runtime neu entpacken und userdata übernehmen. |
| `nova update auto on` / `nova update auto off` | Automatische Installation beim Start ein- oder ausschalten. |
| `nova update channel stable` / `nova update channel beta` | Stabile Ausgaben oder zusätzlich Vorabversionen berücksichtigen. |
| `nova update trust` | Einen zusätzlichen öffentlichen Herausgeberschlüssel zulassen. Den Fingerabdruck unabhängig prüfen. Keine Testschlüssel im Arbeitsprofil freigeben. |

Der Starter prüft die Ed25519-Signatur des Updatepakets. Eine Portable-ZIP allein ist kein Desktop-Update. Verweist das Paket auf eine neue Runtime, muss bei lokaler Installation die passende ZIP danebenliegen. Änderungen an Bootstrapper, Boot-Python und Windows-Verknüpfungen erfordern eine MSI. Die MSI-Signatur und die Signatur eines Updatepakets sind getrennte Prüfungen.

### Was passiert mit Atheria und Mycelia?

Das Profil liegt unter `%LOCALAPPDATA%\KR Research Labs\NovaDesktop`. Prüfe den aktiven Datenpfad mit `nova update status`. Desktop-Code-Updates verwenden dasselbe Profil. Ein Runtime-Wechsel kopiert `userdata` in den neuen Versionsordner. Beim Runtime-Rollback wird der damalige Datenstand aktiv. Spätere Änderungen bleiben im anderen Ordner und werden nicht automatisch zusammengeführt.

Sichere eigene Projekte außerhalb von `userdata` separat. Die Deinstallation der Desktop-MSI lässt den Benutzerordner bestehen.
