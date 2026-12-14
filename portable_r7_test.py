"""Portable R7. Artificial fixtures test retrieval, not historical truth."""
import random
import unittest

import portable_r6_test as previous
from nova.facts import FactGraph


class PortableR7(unittest.TestCase):
    command = previous.PortableR6.command
    setUp = previous.PortableR6.setUp
    fact = previous.PortableR6.fact
    answer = previous.PortableR6.answer
    history = previous.PortableR6.history

    def explain(self, question):
        return self.command("atheria explain " + question)[0]

    def test_windows_replay(self):
        self.history()
        for name, year, origin in [
            ("Sputnik 1", "1957", "Sowjetunion"), ("Apollo 11", "1969", "USA"),
            ("Voyager 1", "1977", "USA"), ("Hubble", "1990", "USA")
        ]:
            self.fact(name, "Startjahr", year)
            self.fact(name, "Herkunftsland", origin)
        self.fact("Pylon", "Takt", "25 MHz")
        self.fact("Esker", "Takt", "80 MHz")
        for question, expected in [
            ("Welches Startjahr hat Sputnik 1?", "1957"),
            ("Wann startete Apollo 11?", "1969"),
            ("In welchem Jahr wurde Voyager 1 gestartet?", "1977"),
            ("Aus welchem Land stammt Sputnik 1?", "Sowjetunion"),
            ("Was startete früher, Sputnik 1 oder Apollo 11?", "Sputnik 1 (1957)"),
            ("Wie viele Jahre liegen zwischen Sputnik 1 und Apollo 11?", "12 Jahre"),
            ("Differenz im Startjahr zwischen Sputnik 1 und Hubble", "33 Jahre"),
            ("Differenz im Startjahr zwischen Apollo 11 und Voyager 1", "8 Jahre"),
            ("Welches Startjahr hat Hubble?", "1990"),
            ("Wie viele Jahre liegen zwischen dem Druck des Jikji und dem Start von Sputnik 1?", "580 Jahre"),
        ]:
            with self.subTest(question=question):
                self.assertEqual(self.answer(question), expected)
        for q in ["Startete Apollo 11 im Jahr 1957?", "Stammt Sputnik 1 aus den USA?",
                  "Wurde Hubble vor Sputnik 1 gestartet?"]:
            self.assertEqual(self.explain(q)["verdict"], "FALSE")
            self.assertTrue(self.answer(q).startswith("Nein."))
        result = self.explain("Wurde die Gutenberg-Bibel vor Apollo 11 gedruckt?")
        self.assertIn("ja", result["answer"])
        self.assertEqual(result["reason"], "approximate")
        self.assertEqual(len(result["evidence"]), 2)
        for q in [
            "Wer war der Kommandant von Apollo 11?", "Wie schwer war Sputnik 1?",
            "Wie teuer war Voyager 1?", "Welche Farbe hatte die Rakete von Apollo 11?",
            "Hat Johannes Gutenberg Sputnik 1 entwickelt?", "Wurde Apollo 11 in Mainz gedruckt?",
            "Welchen Takt hat die Gutenberg-Bibel?", "Welches Druckjahr hat Voyager 1?",
            "Wie viele MHz liegen zwischen dem Jikji und Hubble?", "Welches Startjahr hat Pylon?"
        ]:
            with self.subTest(q=q):
                self.assertFalse(self.answer(q))

    def test_origins(self):
        self.command('atheria train qa --question "Woher kommt Safira?" --answer "Norwegen"')
        self.assertEqual(self.answer("Aus welchem Staat stammt Safira?"), "Norwegen")
        self.assertEqual(self.explain("Kommt Safira aus Norwegen?")["verdict"], "TRUE")
        self.assertFalse(self.answer("Kommt Safira nicht aus Norwegen?"))

    def test_archeology_music(self):
        self.fact("Mosaik", "Entdeckungsjahr", "1923")
        self.fact("Sonate", "Kompositionsjahr", "1812")
        self.assertEqual(self.answer("Wie viele Jahre liegen zwischen der Komposition der Sonate und der Entdeckung von Mosaik?"), "111 Jahre")
        self.assertEqual(self.explain("Wurde Sonate vor Mosaik komponiert?")["verdict"], "TRUE")
        self.assertFalse(self.answer("Wurde Sonate vor Mosaik eröffnet?"))

    def test_infrastructure(self):
        self.fact("Kai", "Baujahr", "1874")
        self.fact("Kai", "Eröffnungsjahr", "1890")
        self.fact("Depot", "Gründungsjahr", "1919")
        self.assertFalse(self.answer("Wie viele Jahre liegen zwischen Kai und Depot?"))
        self.assertEqual(self.answer("Wie viele Jahre liegen zwischen dem Bau von Kai und der Gründung von Depot?"), "45 Jahre")
        self.assertEqual(self.explain("Wurde Depot nach der Eröffnung von Kai gegründet?")["verdict"], "TRUE")

    def test_shape_and_units(self):
        for name, height, year in [("Flanke", "2 m", "1950"), ("Gipfel", "3 m", "1960")]:
            self.fact(name, "Höhe", height)
            self.fact(name, "Startjahr", year)
        self.assertEqual(self.answer("Differenz der Höhe zwischen Gipfel und Flanke"), "1 m")
        for q in ["Wann startete Gipfel Ost?", "Differenz im Preis zwischen Gipfel und Flanke",
                  "Wie viele Jahre liegen zwischen Flanke und Gipfel Ost?",
                  "Wie viele Jahre liegen zwischen der Höhe von Flanke und Gipfel?",
                  "Ist die Höhe von Gipfel 3 kg?", "Ist die Höhe von Gipfel grün?",
                  "Wann wurde die Bahn von Flanke gestartet?"]:
            self.assertFalse(self.answer(q), q)

    def test_unknown_modifiers(self):
        self.fact("Nordtor", "Baujahr", "1850")
        self.assertFalse(self.answer("Wurde Nordtor Süd 1850 gebaut?"))
        for name, value in [("Rotsee", "57 m"), ("Blausee", "65 m")]:
            self.fact(name, "Tiefe", value)
        self.assertFalse(self.answer("Differenz der Tiefe in kg zwischen Rotsee und Blausee"))
        self.assertEqual(self.answer("Differenz der Tiefe zwischen Rotsee und Blausee"), "8 m")

    def test_ties(self):
        for name in ("Kern", "Schale"):
            self.fact(name, "Baujahr", "1930")
        self.assertFalse(self.answer("Wurde Kern vor Schale gebaut?"))
        self.assertEqual(self.answer("Wie viele Jahre liegen zwischen Kern und Schale?"), "0 Jahre")

    def test_unseen_properties(self):
        rng = random.Random(901234)
        for i in range(60):
            a, b = rng.sample(range(900, 2100), 2)
            rows = [dict(question=f"@fact {n} :: {prop}", answer=str(y), category="experiment")
                    for n, prop, y in [(f"Modul {i}", "Prüfjahr", a), (f"Serie {i}", "Lieferjahr", b)]]
            for order in [rows, rows[::-1]]:
                graph = FactGraph(order)
                self.assertEqual(graph.resolve(f"Wie viele Jahre liegen zwischen Modul {i} und Serie {i}?")["answer"], f"{abs(a-b)} Jahre")
                self.assertEqual(graph.resolve(f"War Serie {i} vor Modul {i}?")["verdict"], str(b < a).upper())
                self.assertFalse(graph.resolve(f"Differenz im Prüfjahr zwischen Modul {i} und Serie {i}")["accepted"])


def check():
    result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(PortableR7))
    if not result.wasSuccessful():
        raise RuntimeError("R7-Regressionstest fehlgeschlagen")


if __name__ == "__main__":
    check()
