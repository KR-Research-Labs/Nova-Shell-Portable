# Nova Shell Portable 0.8.32 R7 für Windows x64

## Neuerungen in R7

Atheria ordnet bei Zeitvergleichen jedem Objekt sein eigenes Ereignis zu. Bei zwei verschiedenen Jahreseigenschaften funktioniert die Differenz, wenn beide Ereignisse eindeutig sind. Bei mehreren Jahresangaben gib das Ereignis an. Vergleiche mit „vor“ und „nach“ richten sich nach der Reihenfolge in der Frage. Ein Gleichstand der Jahre legt keine Reihenfolge innerhalb des Jahres fest.

„Woher kommt …?“ und „Aus welchem Land stammt …?“ greifen auf Herkunftsland, Herkunftsstaat oder Ursprungsland zu. Eigene Merkmale können mit `atheria train fact` hinterlegt werden. Eine neue Bezeichnung auf „jahr“ akzeptiert eine Jahreszahl zwischen 1 und 9999. Sie lässt sich direkt als Eigenschaft ansprechen. Neue Verben benötigen weiterhin passende Sprachmuster.

`atheria explain` zeigt bei Aussagen `verdict` als TRUE, FALSE oder UNKNOWN. Bei reinen Wertabfragen ist es null. `accepted` bedeutet, dass eine Antwort vorliegt, auch bei einer Widerlegung. Ungefähre Zeitangaben erlauben eine entsprechend gekennzeichnete Schätzung, keine sichere Reihenfolge. Zahlenvergleiche verlangen dieselbe Einheit und dieselbe Eigenschaft. Jahreszahlen lassen auch unterschiedliche Ereignisse zu. Eine automatische Einheitenumrechnung findet nicht statt.

Beispiel mit fiktiven Daten

```text
atheria train fact "Nordbogen" "Baujahr" "1874"
atheria train fact "Nordbogen" "Eröffnungsjahr" "1890"
atheria train fact "Archiv" "Gründungsjahr" "1919"
atheria explain Wie viele Jahre liegen zwischen der Eröffnung von Nordbogen und der Gründung von Archiv?
atheria explain Wurde Archiv nach der Eröffnung von Nordbogen gegründet?
```

Der Abstand beträgt 29 Kalenderjahre. Die letzte Aussage wird bestätigt. Ohne Angabe des Ereignisses wäre bei Nordbogen auch 1874 möglich. Weitere Testblöcke stehen in R7-Test.txt.

## Start und Update

Entpacke die Vollversion in einen neuen, beschreibbaren Ordner. Schließe vor dem Umzug alle Nova-Prozesse. Kopiere den vollständigen Ordner `userdata` aus R6 neben die neue `START.cmd`. Behalte den alten Ordner als Sicherung. Übertrage eigene Projektdateien separat. Starte `START.cmd --check` in der Windows-Eingabeaufforderung, danach `START.cmd`. In Nova Shell zeigt `doctor json` die Revision R7 an.

Alternativ kannst du den Patch auf eine Kopie der unveränderten R6 anwenden. Entpacke die Patch-ZIP in den übergeordneten Ordner von `Nova-shell`. Die vorhandenen Programmdateien ersetzen. `userdata` ist im Patch nicht enthalten. Bei einem eigenen Test in der Windows Sandbox die Daten vor dem Schließen sichern.

## Mehrere Befehle einfügen

Kopiere den gesamten Block im Browser. Tippe danach in Nova Shell von Hand `paste` und drücke Enter. Windows muss die Zwischenablage in der jeweiligen Sitzung bereitstellen. R7 liest nur auf diese ausdrückliche Eingabe hin den Unicode-Text aus. Prüfe die nummerierte Vorschau. Die Befehle können Code ausführen.

- Enter führt den jeweils nächsten Befehl aus.
- `alle` führt den Rest nacheinander aus. Ein gemeldeter Shell-Fehler verwirft den verbliebenen Block.
- `q` oder Strg+C verwirft den Rest.
- `paste text` sammelt manuell eingefügte Zeilen bis zu einer eigenen Zeile mit `.end`. Leere Zeilen werden übersprungen. Eingerückte Fortsetzungen von Python-Befehlen bleiben zusammen.
- Bei normalem Einfügen per Strg+V entscheidet der Konsolenhost über Zeilenumbrüche. R7 kann direkt aneinandergeklebte, einfache Fragen wie `atheria chat A?atheria chat B?` erkennen. Für gemischte Befehle und Zitate verwende `paste`.

Im separaten Sandbox-Paket startet `R7-Offline.cmd` ohne Netzwerk und ohne Umleitung der Zwischenablage. `R7-Offline-Zwischenablage.cmd` erlaubt Host und Gast den Austausch über die Zwischenablage, lässt das Netzwerk abgeschaltet und bindet den Eingabeordner schreibgeschützt ein.

## Fakten anzeigen und abfragen

`atheria facts` listet die erkannten Fakten mit Entität, Eigenschaft, Wert, Typ und Quellfrage. `atheria facts Jikji` grenzt die Anzeige ein. R7 bildet den Index beim Laden und nach dem Training aus den QA-Daten. Er benötigt keine separate Datenbank. Die allgemeine assoziative Suche aus R5 bleibt für andere Fragen aktiv.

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

Die Differenz beträgt 55 MHz. R7 rechnet hier nur mit identischen Einheiten. Bei gemischten Einheiten bleibt die Antwort aus. Widersprüchliche Werte für dieselbe Eigenschaft erfordern eine Klärung.

```text
atheria train qa --question "Wann wurde Aster gegründet?" --answer "1942"
atheria train qa --question "Wann wurde Vega gegründet?" --answer "1999"
atheria chat Was wurde früher gegründet, Aster oder Vega?
atheria explain Wie viele Jahre liegen zwischen der Gründung von Aster und Vega?
```

Die beiden Namen und Jahreszahlen sind fiktive Testdaten. Die Differenz beträgt 57 Jahre. Unterstützt werden unter anderem Muster für Gründungen, Eröffnungen, Entdeckungen, Geburt, Bau, Druck und Komposition. Für eigene Eigenschaften eignen sich die Formen `Welches Merkmal hat Name?` und `Was ist das Merkmal von Name?`.

## Ergebnisse richtig lesen

Bei der Faktensuche steht `retrieval_mode` auf `fact_graph`. Unter `evidence` zeigt `atheria explain` die verwendeten Einträge. `calculation` enthält gegebenenfalls den Rechenweg. Der Wert `score` kennzeichnet bei Fakten die Annahme der Antwort. Er ist kein Maß für die historische Wahrheit. Ein Widerspruch bezieht sich auf den lokalen Wissensbestand. Die Daten werden nicht im Internet überprüft.

Die Spracherkennung beruht auf begrenzten Satzmustern, vor allem auf Deutsch. Freie Formulierungen, mehrdeutige Namen, zusammengesetzte Fragen und nicht erfasste Beziehungen können scheitern. Ein Vergleich ohne ausdrücklich genannte Werke gilt nur innerhalb der erfassten Gruppe. Aus einem Stadtnamen leitet R7 ohne passenden Eintrag kein Land ab. Jahresrechnungen beziehen sich auf Jahreszahlen, nicht auf exakte Tagesabstände. Das Paket enthält kein generatives Sprachmodell.
