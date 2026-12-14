"""Regression for a flattened block of three questions and a calculation."""
import contextlib
import io
import unittest
from unittest.mock import patch

from nova import paste
from portable_r9_test import PortableR9 as _Base

class PasteRegression(unittest.TestCase):
    command = _Base.command
    setUp = _Base.setUp
    fact = _Base.fact
    add = _Base.add
    setup_machines = _Base.setup_machines

    def test_windows_block(self):
        self.setup_machines()
        self.add("Titan","Webstuhl", Spulen="100", Garnverbrauch="4200 m", Leistung="10250 W")
        lines = [
            "atheria chat Welcher Webstuhl hat die geringste Leistung pro Spule?",
            "atheria chat Wie viel Energie benötigen alle Webstühle zusammen in acht Stunden?",
            "atheria chat Wie viel Garn verbraucht Titan pro Spule?",
            "atheria derive Titan Leistung / Spulen",
        ]
        block = "".join(lines)
        output = io.StringIO()
        with patch("builtins.input", side_effect=[block, "alle"]), contextlib.redirect_stdout(output):
            read = [self.app._read_repl_command() for _ in lines]
        self.assertIn("4 Befehle erkannt",output.getvalue())
        self.assertEqual(read, lines)
        results = [self.command(line) for line in read]
        self.assertEqual(results[0]["primary_answer"], "Titan (102.5 W/Spule)")
        self.assertIn("238 kWh",results[1]["primary_answer"])
        self.assertEqual(results[2]["primary_answer"], "42 m/Spule")
        self.assertEqual(results[3]["answer"], "102.5 W/Spulen")

    def test_boundaries(self):
        for text in ['atheria chat "Text?atheria derive A B / C"', 'py print("?atheria chat test")',
                     'atheria chat abc?atheria train fact a b c', 'atheria chat abc?atheria discover A',
                     'atheria chat abc?atheria validate A', 'atheria chat abc?sys echo x',
                     'atheria chat abc?atheria derive A B / C | py x = _']:
            self.assertEqual(paste.separate(text), [text])
        for following in ['derive A B / C', 'facts A', 'history A', 'explain abc', 'search abc']:
            self.assertEqual(paste.separate('atheria chat Test?atheria '+following),
                             ['atheria chat Test?', 'atheria '+following])

del _Base


def check():
    result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(PasteRegression))
    if not result.wasSuccessful():
        raise RuntimeError("R9a Eingabetest fehlgeschlagen")
