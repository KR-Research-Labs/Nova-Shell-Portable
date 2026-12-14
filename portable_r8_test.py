"""R8 end-to-end checks with an isolated training store."""
import unittest
import random

import portable_r7_test as previous
from nova.facts import FactGraph
from nova.quantities import convert


class PortableR8(unittest.TestCase):
    command = previous.PortableR7.command
    setUp = previous.PortableR7.setUp
    fact = previous.PortableR7.fact
    answer = previous.PortableR7.answer
    explain = previous.PortableR7.explain

    def test_field_trial(self):
        for command in [
            'atheria train fact "Sputnik 1" "Startjahr" "1957"',
            'atheria train fact "Sputnik 1" "Herkunftsland" "Sowjetunion"',
            'atheria train fact "Apollo 11" "Startjahr" "1969"',
            'atheria train fact "Hubble" "Startjahr" "1990"',
            'atheria train qa --question "Welches Druckjahr ist für Jikji überliefert?" --answer "1377" --category buchdruck',
            'atheria train qa --question "Welches Druckjahr ist für Gutenberg-Bibel überliefert?" --answer "Um 1455" --category buchdruck',
            'atheria train fact "Nordbogen" "Baujahr" "1874"',
            'atheria train fact "Nordbogen" "Eröffnungsjahr" "1890"',
            'atheria train fact "Archiv" "Gründungsjahr" "1919"',
            'atheria train fact "Rotsee" "Tiefe" "57 m"',
            'atheria train fact "Blausee" "Tiefe" "65 m"',
            'atheria train fact "Kryth" "Durchmesser" "12800 km"',
            'atheria train fact "Kryth" "Umlaufzeit" "420 Tage"',
            'atheria train fact "Kryth" "Monde" "3"',
            'atheria train fact "Kryth" "Entdeckungsjahr" "2184"',
            'atheria train fact "Kryth" "Atmosphäre" "Stickstoff"',
            'atheria train fact "Velaris" "Durchmesser" "9600 km"',
            'atheria train fact "Velaris" "Umlaufzeit" "180 Tage"',
            'atheria train fact "Velaris" "Monde" "2"',
            'atheria train fact "Velaris" "Entdeckungsjahr" "2150"',
            'atheria train fact "Velaris" "Atmosphäre" "Methan"',
            'atheria train fact "Orionis" "Durchmesser" "24000 km"',
            'atheria train fact "Orionis" "Umlaufzeit" "840 Tage"',
            'atheria train fact "Orionis" "Monde" "7"',
            'atheria train fact "Orionis" "Entdeckungsjahr" "2200"',
            'atheria train fact "Orionis" "Atmosphäre" "Wasserstoff"',
        ]:
            self.command(command)
        self.assertFalse(self.answer("Welcher Planet hat die meisten Monde?"))
        for name in ("Kryth", "Velaris", "Orionis"):
            self.fact(name, "Typ", "Planet")
        for q, expected in [
            ('Welchen Durchmesser hat Kryth?', '12800 km'),
            ('Wie groß ist Kryth?', '12800 km'),
            ('Wie viele Monde hat Kryth?', '3'),
            ('Welche Atmosphäre hat Velaris?', 'Methan'),
            ('Wann wurde Orionis entdeckt?', '2200'),
            ('Wie lange benötigt Kryth für einen Umlauf?', '420 Tage'),
            ('Aus welchem Gas besteht die Atmosphäre von Orionis?', 'Wasserstoff'),
            ('Wie lautet die Umlaufzeit von Velaris?', '180 Tage'),
            ('Differenz im Durchmesser zwischen Kryth und Velaris', '3200 km'),
            ('Differenz der Umlaufzeit zwischen Orionis und Kryth', '420 Tage'),
            ('Differenz der Monde zwischen Kryth und Orionis', '4'),
            ('Wie viele Jahre liegen zwischen der Entdeckung von Velaris und der Entdeckung von Orionis?', '50 Jahre'),
            ('Welcher Planet wurde zuerst entdeckt?', 'Velaris (2150)'),
            ('Welcher Planet hat die meisten Monde?', 'Orionis (7)'),
            ('Welcher Planet hat den größten Durchmesser?', 'Orionis (24000 km)'),
            ('Wie viele Monde haben alle drei Planeten zusammen?', '12'),
            ('Ist Orionis doppelt so groß wie Kryth?', 'Nein. Durchmesser, Faktor 1.875.'),
            ('Hat Kryth sieben Monde?', 'Abweichender Eintrag. 3'),
            ('Ist der Durchmesser von Kryth 12800 km?', 'Ja. 12800 km'),
            ('Ist der Durchmesser von Kryth 12800 m?', 'Abweichender Eintrag. 12800 km = 12800000 m'),
            ('Wurde Velaris nach Orionis entdeckt?', 'Nein. Velaris (Entdeckungsjahr 2150), Orionis (Entdeckungsjahr 2200)'),
            ('Besteht die Atmosphäre von Kryth aus Methan?', 'Abweichender Eintrag. Stickstoff'),
            ('Wie hoch ist die Schwerkraft auf Kryth?', ''),
            ('Gibt es Leben auf Velaris?', ''),
            ('Welche Temperatur herrscht auf Orionis?', ''),
            ('Wie viele Jahre liegen zwischen dem Druck des Jikji und der Entdeckung von Kryth?', '807 Jahre'),
            ('Wurde Sputnik 1 vor der Entdeckung von Velaris gestartet?', 'Ja. Sputnik 1 (Startjahr 1957), Velaris (Entdeckungsjahr 2150)'),
            ('Wie viele Jahre liegen zwischen der Gründung von Archiv und der Entdeckung von Orionis?', '281 Jahre'),
            ('Welchen Durchmesser hat die Gutenberg-Bibel?', ''),
            ('Wie viele Monde hat Sputnik 1?', ''),
            ('Wurde Kryth in Mainz gedruckt?', ''),
        ]:
            with self.subTest(q=q):
                self.assertEqual(self.answer(q), expected)

    def test_unbound_entities(self):
        self.fact("Wolke", "Räder", "4")
        self.fact("Wolke", "Farbe", "rot")
        for q in ["Wie viele Räder hat Wolke West?", "Wie viele Räder hat der Nachbar von Wolke?",
                  "Wie ist die Farbe von Wolke Nord?", "Ist die Farbe von Wolke Süd rot?",
                  "Hat Wolke West vier Räder?", "Welche Farbe hat die Tür von Wolke?",
                  "Ist die Farbe von Wolke rot oder blau?"]:
            self.assertFalse(self.answer(q), q)

    def test_energy(self):
        for name, value in [("Puffer", "0.5 kWh"), ("Zelle", "3600000 J")]:
            self.fact(name, "Typ", "Speicher")
            self.fact(name, "Energie", value)
        self.assertEqual(self.answer("Summe der Energie aller Speicher"), "1.5 kWh")
        self.assertEqual(self.answer("Mittelwert der Energie aller Speicher"), "0.75 kWh")
        self.assertEqual(self.answer("Verhältnis der Energie von Zelle zu Puffer"), "2")
        self.assertEqual(self.explain("Ist die Energie von Puffer 500 Wh?")["verdict"], "TRUE")
        self.assertFalse(self.answer("Ist die Energie von Puffer 500 W?"))

    def test_forestry(self):
        for name, h in [("Linde", "300 cm"), ("Eiche", "7 m")]:
            self.fact(name, "Typ", "Baum")
            self.fact(name, "Höhe", h)
        self.assertEqual(self.answer("Wie viele Bäume gibt es?"), "2")
        self.assertEqual(self.answer("Welcher Baum hat die größte Höhe?"), "Eiche (7 m)")
        self.assertEqual(self.answer("Minimum der Höhe aller Bäume"), "Linde (300 cm)")
        self.assertEqual(self.answer("Differenz der Höhe zwischen Linde und Eiche"), "400 cm")
        self.assertEqual(self.answer("Differenz der Höhe zwischen Eiche und Linde"), "4 m")

    def test_groups_and_gaps(self):
        for name in ("Jade", "Kiesel", "Granit"):
            self.fact(name, "Typ", "Probe")
        for name in ("Jade", "Kiesel"):
            self.fact(name, "Masse", "4 g")
        self.assertFalse(self.answer("Summe der Masse aller Proben"))
        self.fact("Granit", "Masse", "1000 mg")
        self.assertEqual(self.answer("Maximum der Masse aller Proben"), "Jade (4 g), Kiesel (4 g)")
        self.assertEqual(self.answer("Summe der Masse aller Proben"), "9000 mg")
        self.assertFalse(self.answer("Summe der Masse aller Geräte"))

    def test_counting(self):
        for n, value in [("Duo", "2"), ("Quad", "4")]:
            self.fact(n, "Typ", "Quartett")
            self.fact(n, "Stimmen", value)
        self.assertEqual(self.explain("Hat Quad doppelt so viele Stimmen wie Duo?")["verdict"], "TRUE")
        self.assertEqual(self.explain("Hat Duo vier Stimmen?")["verdict"], "FALSE")
        self.assertFalse(self.answer("Wie viele Stimmen haben alle drei Quartette zusammen?"))
        self.assertEqual(self.answer("Wie viele Stimmen haben alle zwei Quartette zusammen?"), "6")

    def test_ambiguity(self):
        self.fact("Würfel", "Breite", "3 cm")
        self.fact("Würfel", "Höhe", "4 cm")
        self.fact("Würfel", "Länge", "5 cm")
        self.assertFalse(self.answer("Wie groß ist Würfel?"))
        self.assertEqual(self.answer("Wie lang ist Würfel?"), "5 cm")

    def test_unrelated_values(self):
        self.fact("Alpha", "Wert", "3 kg")
        self.fact("Beta", "Wert", "5 m")
        self.fact("Gamma", "Wert", "0 kg")
        self.assertFalse(self.answer("Verhältnis der Wert von Alpha zu Beta"))
        self.assertEqual(self.explain("Verhältnis der Wert von Alpha zu Gamma")["reason"], "division_by_zero")
        self.assertFalse(self.answer("Differenz der Wert zwischen Alpha und Beta"))

    def test_conversion(self):
        self.assertEqual(convert(1, "MHz", "mHz"), 1000000000)
        self.assertIsNone(convert(1, "m", "s"))
        self.assertEqual(convert(1, "Tage", "min"), 1440)
        self.assertEqual(convert(1, "ha", "m²"), 10000)

    def test_transport(self):
        for name, length, depth in [("Aia", "3 km", "9 m"), ("Nera", "1 km", "4 m")]:
            self.fact(name, "Typ", "Kanal")
            self.fact(name, "Länge", length)
            self.fact(name, "Tiefe", depth)
        self.assertEqual(self.answer("Wie viele Kanäle gibt es?"), "2")
        self.assertEqual(self.answer("Welcher Kanal hat die geringste Tiefe?"), "Nera (4 m)")
        self.assertEqual(self.explain("Ist Aia dreimal so lang wie Nera?")["verdict"], "TRUE")
        self.assertFalse(self.answer("Wie groß ist Aia?"))
        self.fact("Riva", "Sitze", "41")
        self.assertEqual(self.explain("Hat Riva einundvierzig Sitze?")["verdict"], "TRUE")
        self.assertEqual(self.explain("Hat Riva vierzig Sitze?")["verdict"], "FALSE")

    def test_generated_lots(self):
        rng = random.Random(16032)
        for i in range(40):
            values = rng.sample(range(1, 200), 5)
            rows = []
            for j, value in enumerate(values):
                for prop, v in [("Typ", "Los"), (f"Merkmal{i}", str(value))]:
                    rows.append(dict(question=f"@fact Charge{j} :: {prop}", answer=v, category="test"))
            for _ in range(2):
                rng.shuffle(rows)
                graph = FactGraph(rows)
                self.assertEqual(graph.resolve(f"Summe der Merkmal{i} aller Lose")["answer"], str(sum(values)))
                for op, func in (("Minimum", min), ("Maximum", max)):
                    hit = graph.resolve(f"{op} der Merkmal{i} aller Lose")
                    self.assertEqual(hit["answer"], f"Charge{values.index(func(values))} ({func(values)})")


def check():
    result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(PortableR8))
    if not result.wasSuccessful():
        raise RuntimeError("R8-Regressionstest fehlgeschlagen")


if __name__ == "__main__":
    check()
