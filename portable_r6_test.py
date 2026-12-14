"""Reproducible tests in temporary profiles, including the R5 field trial."""
import contextlib
import io
import unittest
from pathlib import Path
from unittest.mock import patch

import nova_shell as ns
from nova import paste
import portable_r3_test as base
from portable_r3_test import ROWS

HISTORY = [
    ("Welcher Druckort ist für Jikji überliefert?", "Cheongju in Korea"),
    ("Welches Druckjahr ist für Jikji überliefert?", "1377"),
    ("Welcher Druckort ist für Gutenberg-Bibel überliefert?", "Mainz"),
    ("Welches Druckjahr ist für Gutenberg-Bibel überliefert?", "Um 1455"),
    ("Wer druckte die Gutenberg-Bibel?", "Johannes Gutenberg"),
    ("Wer stellte die Texte des Jikji zusammen?", "Baegun"),
]
UNKNOWN = [
    "Wie viele Exemplare der Gutenberg-Bibel wurden gedruckt?",
    "Wie hieß der Vater von Johannes Gutenberg?",
    "Welche Druckfarbe verwendete Baegun?",
    "Wie teuer war der Druck des Jikji?",
]
BLOCK = ["atheria chat " + q for q in UNKNOWN]


class PortableR6(unittest.TestCase):
    command = base.PortableR3.command
    setUp = base.PortableR3.setUp

    def history(self):
        self.core.train_rows([*ROWS, ("Where is the equipment desk?", "desk", "Desk C")])
        for question, value in HISTORY:
            self.command(f'atheria train qa --question "{question}" --answer "{value}" --category buchdruck')
        self.assertEqual(len(self.core._loaded_training), 10)
        self.assertEqual(len(self.command("atheria facts")), 6)

    def answer(self, q):
        return self.command("atheria chat " + q)["primary_answer"]

    def fact(self, name, prop, value):
        self.command(f'atheria train fact "{name}" "{prop}" "{value}"')

    def test_exact(self):
        self.history()
        for q, value in HISTORY:
            self.assertEqual(self.answer(q), value)

    def test_paraphrases(self):
        self.history()
        for q, value in [
            ("Wann wurde das Jikji gedruckt?", "1377"),
            ("In welcher Stadt wurde die Gutenberg-Bibel gedruckt?", "Mainz"),
            ("Wo entstand das Jikji?", "Cheongju in Korea"),
            ("In welchem Jahr entstand die Gutenberg-Bibel?", "Um 1455"),
            ("Wer war der Drucker der Gutenberg-Bibel?", "Johannes Gutenberg"),
        ]:
            with self.subTest(q=q):
                self.assertEqual(self.answer(q), value)

    def test_premises(self):
        self.history()
        for q, expected in [
            ("Wurde die Gutenberg-Bibel in Korea gedruckt?", "Mainz"),
            ("Wurde das Jikji im Jahr 1455 gedruckt?", "1377"),
            ("Wurde die Gutenberg-Bibel 1377 in Mainz gedruckt?", "Um 1455")
        ]:
            with self.subTest(q=q):
                hit = self.command("atheria explain " + q)[0]
                self.assertEqual(hit["reason"], "contradiction")
                self.assertIn(expected, hit["answer"])
        self.assertFalse(self.answer("Hat Johannes Gutenberg das Jikji gedruckt?"))
        self.assertIn("Ja", self.answer("Wurde das Jikji 1377 gedruckt?"))

    def test_chronology(self):
        self.history()
        for q in ["Welches Buch wurde zuerst gedruckt?",
                  "Was wurde früher gedruckt, das Jikji oder die Gutenberg-Bibel?"]:
            self.assertIn("Jikji", self.answer(q))
        q = "Wie viele Jahre liegen zwischen dem Druck des Jikji und der Gutenberg-Bibel?"
        result = self.command("atheria explain " + q)[0]
        self.assertEqual(result["answer"], "etwa 78 Jahre")
        self.assertEqual(len(result["evidence"]), 2)
        self.assertIn("78", result["calculation"])
        self.assertIn("Ja", self.answer("Gab es bereits vor Gutenberg gedruckte Bücher in Korea?"))

    def test_unsupported(self):
        self.history()
        for q in UNKNOWN:
            self.assertFalse(self.answer(q))
        self.assertEqual(self.answer(ROWS[0][0]), ROWS[0][2])

    def test_different_events(self):
        for i, (verb, actor, role) in enumerate([
            ("gegründet", "gründete", "Gründer"),
            ("gebaut", "baute", "Erbauer"),
            ("komponiert", "komponierte", "Komponist"),
            ("entdeckt", "entdeckte", "Entdecker"),
        ]):
            name = f"Zenda {i}"
            year = str(1712 + i * 19)
            self.core.train_rows([(f"Wann wurde {name} {verb}?", "trial", year),
                                  (f"Wo wurde {name} {verb}?", "trial", f"Region {i}"),
                                  (f"Wer {actor} {name}?", "trial", f"Name {i}")])
            self.assertEqual(self.answer(f"In welchem Jahr wurde {name} {verb}?"), year)
            self.assertEqual(self.answer(f"In welcher Stadt wurde {name} {verb}?"), f"Region {i}")
            self.assertEqual(self.answer(f"Wer war der {role} von {name}?"), f"Name {i}")
            self.assertFalse(self.answer(f"Wann wurde {name} eröffnet?"))

    def test_measurements(self):
        for name, value in [("Sternfeld", "3,75 km"), ("Steinweg", "1.25 km"), ("Hafen", "800 m")]:
            self.fact(name, "Länge", value)
        self.assertEqual(self.answer("Wie lautet die Länge von Steinweg?"), "1.25 km")
        self.assertEqual(self.answer("Differenz der Länge zwischen Sternfeld und Steinweg"), "2.5 km")
        self.assertEqual(self.answer("Differenz der Länge zwischen Sternfeld und Hafen"), "2.95 km")

    def test_unknown_relations_and_names(self):
        self.fact("Orta", "Taktmaß", "3/4")
        self.fact("Orta Nord", "Taktmaß", "6/8")
        self.assertEqual(self.answer("Welches Taktmaß hat Orta Nord?"), "6/8")
        self.assertEqual(self.answer("Welches Taktmaß hat Orta?"), "3/4")
        self.assertFalse(self.answer("Welches Taktmaß hat Porto?"))
        self.assertFalse(self.answer("Welchen Dirigenten hat Orta?"))

    def test_persistence(self):
        self.fact("Quarz", "Startjahr", "1921")
        self.fact("Opal", "Startjahr", "1946")
        restored = ns.NovaAtheriaRuntime({}, Path.cwd())
        q = "Wie viele Jahre liegen zwischen Quarz und Opal?"
        self.assertEqual(restored.search_training(q)[0]["answer"], "25 Jahre")

    def test_conflicts(self):
        self.fact("Elva", "Geburtsjahr", "1980")
        self.fact("Elva", "Geburtsjahr", "1982")
        self.fact("Nora", "Geburtsjahr", "2000")
        self.assertFalse(self.answer("Wann wurde Elva geboren?"))
        self.assertFalse(self.answer("Wie viele Jahre liegen zwischen Elva und Nora?"))
        self.assertTrue(self.app.route('atheria train fact "Elva" "Geburtsjahr" "Lima"').error)

    def test_feedback(self):
        self.history()
        q = "Wann wurde das Jikji gedruckt?"
        self.command(f'atheria feedback reject "{q}" "{HISTORY[1][0]}"')
        self.assertFalse(self.answer(q))
        self.command(f'atheria feedback clear "{q}" "{HISTORY[1][0]}"')
        self.assertEqual(self.answer(q), "1377")

    def test_follow_up_qa(self):
        self.history()
        q = UNKNOWN[-1]
        self.assertFalse(self.answer(q))
        self.core.train_rows([(q, "trial", "Keine überlieferte Summe")])
        self.assertEqual(self.answer(q), "Keine überlieferte Summe")

    def test_year_boundaries_and_country(self):
        self.history()
        self.assertIn("Ja", self.answer("Wurde das Jikji vor 1500 gedruckt?"))
        self.assertIn("Nein", self.answer("Wurde das Jikji nach 1377 gedruckt?"))
        self.assertIn("ungefähr", self.answer("Wurde die Gutenberg-Bibel 1455 gedruckt?"))
        self.assertFalse(self.answer("In welchem Land wurde die Gutenberg-Bibel gedruckt?"))
        self.assertEqual(self.answer("In welchem Land wurde das Jikji gedruckt?"), "Korea")
        self.assertIn("1377, Cheongju", self.answer("Wann und wo wurde das Jikji gedruckt?"))

    def test_protect_names(self):
        self.fact("Aster", "Gründungsjahr", "1942")
        self.fact("Vega", "Gründungsjahr", "1999")
        self.fact("Vega", "Gründungsort", "Bonn")
        self.assertEqual(self.answer("When was Vega founded?"), "1999")
        self.assertEqual(self.answer("Where was Vega founded?"), "Bonn")
        self.assertEqual(self.answer("Wie viele Jahre liegen zwischen der Gründung von Aster und Vega?"), "57 Jahre")
        for q in ["Wann wurde Vega West gegründet?", "Wann wurde der Turm von Vega gegründet?",
                  "Wie viele Jahre liegen zwischen der Gründung von Vega West und Aster?",
                  "Wie viele Jahre liegen zwischen Vega und Aster und Max?"]:
            self.assertFalse(self.answer(q), q)

    def test_technical_claims(self):
        self.fact("Pylon", "Takt", "25 MHz")
        self.fact("Esker", "Takt", "80 MHz")
        self.assertEqual(self.answer("Differenz im Takt zwischen Pylon und Esker"), "55 MHz")
        self.assertIn("Ja", self.answer("Ist der Takt von Pylon 25 MHz?"))
        self.assertIn("Abweichender", self.answer("Ist der Takt von Pylon 44 MHz?"))
        self.assertEqual(self.command("atheria explain Ist der Takt von Pylon 25 mHz?")[0]["verdict"], "FALSE")

    def test_generated_comparisons(self):
        import random
        rng = random.Random(8016)
        trials = []
        rows = []
        for i in range(24):
            left, right = f"Xara {i}", f"Zoku {i}"
            a, b = rng.sample(range(800, 2050), 2)
            prop = rng.choice(["Gründungsjahr", "Startjahr", "Entdeckungsjahr", "Baujahr"])
            rows.extend([(f"Welches {prop} hat {name}?", "trial", str(value))
                         for name, value in [(left, a), (right, b)]])
            trials.append((left, right, a, b))
        self.core.train_rows(rows)
        for left, right, a, b in trials:
            for x, y in [(left, right), (right, left)]:
                with self.subTest(x=x, y=y):
                    self.assertEqual(self.answer(f"Wie viele Jahre liegen zwischen {x} und {y}?"),
                                     f"{abs(a-b)} Jahre")
                    self.assertIn((left if a < b else right) + " (", self.answer(f"Was war früher, {x} oder {y}?"))
                    self.assertFalse(self.answer(f"Wie viele Jahre liegen zwischen {x} West und {y}?"))

    def test_agents(self):
        self.history()
        self.command('agent create Historian "Analyze {{input}}" --provider atheria')
        self.command('mycelia population create Chronicle --goal history --seed Historian --target-size 2')
        for q, expected in [("Wie viele Jahre liegen zwischen dem Druck des Jikji und der Gutenberg-Bibel?", True),
                            (UNKNOWN[0], False)]:
            run = self.command(f'mycelia coevolve run Chronicle --cycles 2 --input "{q}"')
            for cycle in run["cycles"]:
                self.assertTrue(cycle["evaluations"])
                for member in cycle["evaluations"]:
                    self.assertFalse(member["error"])
                    self.assertEqual(member["fitness"] > 0, expected)
                    if expected:
                        self.assertIn("78", member["output"])

    def test_clipboard(self):
        self.history()
        for separator in ["\r\n", "\n", "\r", "\u2028", ""]:
            with self.subTest(separator=repr(separator)), patch.object(paste, "clipboard_text", return_value=separator.join(BLOCK)), patch("builtins.input", side_effect=["paste", "", "alle"]), contextlib.redirect_stdout(io.StringIO()):
                items = [self.app._read_repl_command() for _ in BLOCK]
                self.assertEqual(items, BLOCK)
                self.assertTrue(all(self.command(item)["abstained"] for item in items))

    def test_glued(self):
        with patch("builtins.input", side_effect=["".join(BLOCK), "alle"]), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual([self.app._read_repl_command() for _ in BLOCK], BLOCK)
        for text in ['py print("?atheria chat x")', 'atheria chat "Text?atheria chat x"', 'atheria chat text?sys echo x']:
            self.assertEqual(paste.separate(text), [text])

    def test_multiline(self):
        block = 'py if True:\n    x = 25\n    y = 17\npy print(x+y)'
        self.assertEqual(len(paste.commands(block)), 2)
        with patch("builtins.input", side_effect=["paste text", *BLOCK, ".end", "", "q"]), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(self.app._read_repl_command(), BLOCK[0])
            self.assertFalse(self.app._read_repl_command())
            self.assertFalse(self.app._paste.pending)


def check():
    result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(PortableR6))
    if not result.wasSuccessful():
        raise RuntimeError("R6-Regressionstest fehlgeschlagen")


if __name__ == "__main__":
    check()
