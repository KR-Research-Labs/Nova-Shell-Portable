# Nova Shell Portable 0.8.32 R5 für Windows x64

## Start und Übernahme

R5 vollständig in einen neuen, beschreibbaren Ordner entpacken. Wer seine Daten mitnehmen will, schließt alle Nova-Prozesse und kopiert vor dem ersten Start den ganzen Ordner `userdata` aus R4 neben die neue `START.cmd`. Den alten Ordner als Sicherung behalten. Eigene Skripte und Projektdateien separat übertragen. Ein Import aus dem Windows-Profil ist dafür unnötig.

`SELBSTTEST.cmd` oder `START.cmd --check` in der Windows-Eingabeaufforderung startet die Prüfungen. Die Atheria-Tests nutzen temporäre Profile. Danach mit `START.cmd` starten. `doctor json` zeigt `portable_revision` mit dem Wert `R5`. Alte Wiki-Downloadlinks verweisen noch auf R2.

## Was ändert sich?

Atheria prüft vor der bisherigen Wort- und Vektorsuche, ob eine Anfrage bekannte Begriffe anders formuliert. Der Vergleich nutzt deutsch-englische Begriffsgruppen, gerichtete Beziehungen wie Instrument und Geige, Handlungen und Bedingungen. Dabei können auch Datensätze mit wenig direkter Wortüberschneidung in die Auswahl gelangen. Fehlt bei der Auswahl eine entscheidende Angabe, kann `atheria chat` nachfragen. Stelle die Frage dann vollständig mit dem zusätzlichen Kontext. Eine automatische Zusammenführung beider Nachrichten gibt es nicht.

Bei Zahlen, Vergleichen, Verneinungen und Richtungen prüft R5 auf Unterschiede. Einige Mengenwörter wie „thousands of“ und „millions of“ können bei Fragen zur Lastbewältigung dieselbe Funktion haben. Veränderte Ziffernfolgen bleiben bei der Übertragung von Feedback getrennt. Mengenangaben in freier Sprache sind nur teilweise abgedeckt.

Feedback bleibt in `userdata\.nova_shell_memory\atheria_feedback.json`. Eine explizite Entscheidung gilt für die zugehörige Erinnerung. R5 vergleicht auch normalisierte Varianten und lernt austauschbare Wörter aus bestätigten Beispielen derselben Antwort. Zwei Beispiele, die sich nur an einer Position unterscheiden, können diese Alternative für ein drittes Beispiel bereitstellen. R5 überträgt pro Schritt nur einen Austausch. Ein Gegenbeispiel kann den Austausch sperren. Die Tabelle wird bei Bedarf aus dem gespeicherten Feedback berechnet. Die Wortvektoren bleiben unverändert.

## Versuch mit einem beliebigen eigenen Begriff

In einer frischen Kopie die Befehle einzeln eingeben. Dieses manuelle Training bleibt im Profil. Die erfundenen Bezeichnungen können durch eigene Wörter ersetzt werden.

```text
atheria init
atheria train qa --question "Where is the equipment desk?" --answer "Desk C" --category desk
atheria feedback accept "Locate red velora units" "Where is the equipment desk?"
atheria feedback accept "Locate blue velora units" "Where is the equipment desk?"
atheria feedback accept "Locate red neralux units" "Where is the equipment desk?"
atheria explain Locate blue neralux units
atheria search Locate green neralux units
atheria feedback reject "Locate blue neralux units" "Where is the equipment desk?"
atheria search Locate blue neralux units
atheria feedback clear "Locate blue neralux units" "Where is the equipment desk?"
atheria chat Locate blue neralux units
```

Die erste neue Kombination liefert `Desk C` mit dem Grund `learned_slot`. Grün bleibt unbekannt. Nach der ausdrücklichen Ablehnung liefert Blau für diese Kombination keinen Treffer. Nach `clear` greifen die drei bestätigten Beispiele wieder. Eine Kombination kann in der Realität eine Ausnahme sein. Bei solchen Ausnahmen immer explizit korrigieren.

## Vergleich mit R4

Für den Vergleich eine Kopie ohne alte Benutzerdaten verwenden.

```text
atheria init
atheria train qa --question "edge inference pressure rises" --answer "Reduce inference latency through local caching and adaptive workload distribution." --category edge
atheria train qa --question "How to maintain stability under computational pressure?" --answer "Preserve stable invariants and dynamically redistribute computational resources." --category stability
atheria train qa --question "How to improve distributed inference?" --answer "Balance workloads across available nodes and minimize communication overhead." --category inference
atheria chat How can a computing cluster remain stable when millions of requests arrive simultaneously?
atheria chat How can we prevent system instability when processing capacity is depleted?
atheria chat How can we maintain stability under pressure today?
atheria search How does the human brain allocate computational resources under cognitive overload?
```

Die ersten beiden Fragen sollten zur Kategorie `stability` führen. Bei der dritten erwartet R5 mehr Kontext. Die vierte Suche soll leer bleiben. Bei übernommenem ablehnendem Feedback kann die dritte Frage direkt abgelehnt werden.

## Diagnose und Grenzen

`atheria explain` zeigt auch verworfene Kandidaten. Entscheidend ist `accepted`. Der Rangwert `score` ist keine Wahrscheinlichkeit. `reason` beschreibt die Entscheidung, `context_rule` die vorgeschaltete Prüfung. Eine explizite Entscheidung kann deren Ergebnis überstimmen.

- `feedback`, `feedback_variant` und `learned_slot` unterscheiden direkte Korrektur, normalisierte Variante und neu kombinierte Beispiele.
- `intent` und `paraphrase` kennzeichnen eine regelbasierte Übereinstimmung. Der dabei verwendete Kontextwert ist ein Regelgewicht.
- `constraint_conflict` und `slot_conflict` weisen auf abweichende Bedingungen oder ausgetauschte Merkmale hin.
- `missing_context`, `ambiguous` und `feedback_conflict` kennzeichnen fehlende Angaben oder konkurrierende Zuordnungen.
- Mycelia nutzt die gleiche Suche. In den mitgelieferten Atheria-Agententests erhalten unbeantwortete Aufgaben keine positive Fitness.

Die Verfahren sind heuristisch. Der vorhandene GloVe-Wortschatz ist englisch, die deutschen Zuordnungen und der Katalog von Beziehungen sind begrenzt. Die Kombinationsregel ist auf maximal 256 Beispiele je Antwort und 40 Wörter pro Beispiel begrenzt. Falsche Zuordnungen und übervorsichtige Ablehnungen bleiben möglich. Der Test mit erfundenen Wörtern prüft die Kombinationsregel. Er misst kein allgemeines Sprachverständnis.

Die portable Ausgabe enthält die Windows-Laufzeit, Torch CPU und die Compiler aus R4. Konfigurationen und Zugangsdaten gehören nur ins eigene Profil. Vor dem Verteilen eine frische ZIP verwenden.
