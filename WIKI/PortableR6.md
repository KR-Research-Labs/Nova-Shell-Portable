# Nova Shell Portable 0.8.32 R6 für Windows x64

## Start und Update

Entpacke die Vollversion in einen neuen, beschreibbaren Ordner. Schließe vor dem Umzug alle Nova-Prozesse. Kopiere den vollständigen Ordner `userdata` aus R5 neben die neue `START.cmd`. Behalte den alten Ordner als Sicherung. Übertrage eigene Projektdateien separat. Starte `START.cmd --check` in der Windows-Eingabeaufforderung, danach `START.cmd`. In Nova Shell zeigt `doctor json` die Revision R6 an.

Alternativ kannst du den Patch auf eine Kopie der unveränderten R5 anwenden. Entpacke die Patch-ZIP in den übergeordneten Ordner von `Nova-shell`. Die vorhandenen Programmdateien ersetzen. `userdata` ist im Patch nicht enthalten. Bei einem eigenen Test in der Windows Sandbox die Daten vor dem Schließen sichern.

## Mehrere Befehle einfügen

Kopiere den gesamten Block im Browser. Tippe danach in Nova Shell von Hand `paste` und drücke Enter. Windows muss die Zwischenablage in der jeweiligen Sitzung bereitstellen. R6 liest nur auf diese ausdrückliche Eingabe hin den Unicode-Text aus. Prüfe die nummerierte Vorschau. Die Befehle können Code ausführen.

- Enter führt den jeweils nächsten Befehl aus.
- `alle` führt den Rest nacheinander aus. Ein gemeldeter Shell-Fehler verwirft den verbliebenen Block.
- `q` oder Strg+C verwirft den Rest.
- `paste text` sammelt manuell eingefügte Zeilen bis zu einer eigenen Zeile mit `.end`. Leere Zeilen werden übersprungen. Eingerückte Fortsetzungen von Python-Befehlen bleiben zusammen.
- Bei normalem Einfügen per Strg+V entscheidet der Konsolenhost über Zeilenumbrüche. R6 kann direkt aneinandergeklebte, einfache Fragen wie `atheria chat A?atheria chat B?` erkennen. Für gemischte Befehle und Zitate verwende `paste`.

Im separaten Sandbox-Paket startet `R6-Offline.cmd` ohne Netzwerk und ohne Umleitung der Zwischenablage. `R6-Offline-Zwischenablage.cmd` erlaubt Host und Gast den Austausch über die Zwischenablage, lässt das Netzwerk abgeschaltet und bindet den Eingabeordner schreibgeschützt ein.

## Fakten anzeigen und abfragen

`atheria facts` listet die erkannten Fakten mit Entität, Eigenschaft, Wert, Typ und Quellfrage. `atheria facts Jikji` grenzt die Anzeige ein. R6 bildet den Index beim Laden und nach dem Training aus den QA-Daten. Er benötigt keine separate Datenbank. Die allgemeine assoziative Suche aus R5 bleibt für andere Fragen aktiv.

Die Datei `R6-Test.txt` enthält den historischen Test. Bei einem übernommenen Profil mit den sechs Buchdruck-Einträgen den Trainingsblock überspringen. Im Beispiel ist das Datum der Gutenberg-Bibel nur ungefähr angegeben. Bei der Differenz bleibt diese Unsicherheit erhalten. Angaben zur Zusammenstellung eines Textes belegen nicht, wer ihn gedruckt hat.

## Eigene Wissensgebiete

Ein einzelner Fakt besteht aus drei durch Anführungszeichen abgegrenzten Angaben, nämlich Gegenstand, Eigenschaft und Wert.

```text
atheria train fact "Pylon" "Takt" "25 MHz"
atheria train fact "Esker" "Takt" "80 MHz"
atheria facts Pylon
atheria chat Welchen Takt hat Pylon?
atheria explain Differenz im Takt zwischen Pylon und Esker
atheria chat Ist der Takt von Pylon 40 MHz?
```

Die Differenz beträgt 55 MHz. R6 rechnet hier nur mit identischen Einheiten. Bei gemischten Einheiten bleibt die Antwort aus. Widersprüchliche Werte für dieselbe Eigenschaft erfordern eine Klärung.

```text
atheria train qa --question "Wann wurde Aster gegründet?" --answer "1942"
atheria train qa --question "Wann wurde Vega gegründet?" --answer "1999"
atheria chat Was wurde früher gegründet, Aster oder Vega?
atheria explain Wie viele Jahre liegen zwischen der Gründung von Aster und Vega?
```

Die beiden Namen und Jahreszahlen sind fiktive Testdaten. Die Differenz beträgt 57 Jahre. Unterstützt werden unter anderem Muster für Gründungen, Eröffnungen, Entdeckungen, Geburt, Bau, Druck und Komposition. Für eigene Eigenschaften eignen sich die Formen `Welches Merkmal hat Name?` und `Was ist das Merkmal von Name?`.

## Ergebnisse richtig lesen

Bei der Faktensuche steht `retrieval_mode` auf `fact_graph`. Unter `evidence` zeigt `atheria explain` die verwendeten Einträge. `calculation` enthält gegebenenfalls den Rechenweg. Der Wert `score` kennzeichnet bei Fakten die Annahme der Antwort. Er ist kein Maß für die historische Wahrheit. Ein Widerspruch bezieht sich auf den lokalen Wissensbestand. Die Daten werden nicht im Internet überprüft.

Die Spracherkennung beruht auf begrenzten Satzmustern, vor allem auf Deutsch. Freie Formulierungen, mehrdeutige Namen, zusammengesetzte Fragen und nicht erfasste Beziehungen können scheitern. Ein Vergleich ohne ausdrücklich genannte Werke gilt nur innerhalb der erfassten Gruppe. Aus einem Stadtnamen leitet R6 ohne passenden Eintrag kein Land ab. Jahresrechnungen beziehen sich auf Jahreszahlen, nicht auf exakte Tagesabstände. Das Paket enthält kein generatives Sprachmodell.
