"""Portable R4 tests. All memories and populations live in temporary folders."""
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest.mock import patch

import nova_shell as ns
import portable_r3_test as previous
from nova import context_memory as cm

ROWS = previous.ROWS
SERVER = "How can we maintain stability during server overload?"
GERMAN = "Wie kann ich die Stabilität bei einer Überlastung erhalten?"
OAK = "How do oak trees maintain stability during strong winds?"
BODY = "How does the human body maintain stability under blood pressure changes?"
RELATED = (
    SERVER, GERMAN, previous.NETWORK,
    "How can we maintain stability during network overload?",
    "How to maintain stability under CPU overload?",
    "How to maintain stability under GPU pressure?",
    "How can a server maintain stability under high load?",
    "How to maintain stable systems under computational pressure?",
    "Wie bleibt das System bei Überlastung stabil?",
    "Wie lässt sich die Stabilität bei einer Serverüberlastung erhalten?",
    "What helps keep database servers stable under load?",
    "How do I keep my database stable during overload?",
    "How can overloaded servers maintain stability?",
    "How do I maintain stability and prevent crashes on an overloaded server?",
    "How can we maintain stability during memory pressure?",
    "How can we maintain stability during disk overload?",
)
UNRELATED = (
    OAK, BODY, previous.OAK, previous.NOISE,
    "How can we maintain stability during blood pressure changes?",
    "Maintain stability during tire pressure fluctuations",
    "Maintain stability under financial pressure",
    "Maintain stability under atmospheric pressure",
    "How can we maintain stability under pressure in a bank?",
    "Hydraulic pressure and stability",
    "How to maintain stability under water pressure?",
    "How to maintain stability under pressure in airplane cabins?",
    "Wie halten Bäume bei starkem Wind ihre Stabilität?",
    "Wie kann ich die Stabilität bei Blutdruck erhalten?",
    "How can we maintain stability during social pressure?",
    "How to maintain stability during XQZ9187PLM4439?",
    "How do we maintain stability during economic pressure?",
    "How to maintain stability under pressure in a car engine?",
    "How to maintain stability under pressure in a blood vessel?",
    "How to maintain stability during thunderstorms?",
    "How can I maintain stability under pressure from customers?",
    "How to maintain stability under wind pressure?",
    "How can we maintain stability under pressure during surgery?",
    "Wie kann man bei psychischem Druck die Stabilität erhalten?",
)


class PortableR4(unittest.TestCase):
    command = previous.PortableR3.command

    def setUp(self):
        previous.PortableR3.setUp(self)
        self.core.train_rows(ROWS)

    def test_context_controls(self):
        for query in RELATED:
            with self.subTest(query=query):
                hits = self.core.search_training(query)
                self.assertEqual([x["category"] for x in hits], ["stability"])
        for query in UNRELATED:
            with self.subTest(query=query):
                self.assertEqual(self.core.search_training(query), [])
        print(f"R4: {len(RELATED)} positive und {len(UNRELATED)} negative Kontrollfragen")

    def test_cli_and_diagnostics(self):
        self.assertEqual(self.command("atheria search " + BODY), [])
        self.assertTrue(self.command("atheria chat " + OAK)["abstained"])
        self.assertEqual(self.command("atheria chat " + SERVER)["primary_answer"], ROWS[1][2])
        rows = self.command("atheria explain " + BODY)
        self.assertTrue(any(r["reason"] == "conflict" for r in rows))
        self.assertFalse(any(r["accepted"] for r in rows))
        self.assertEqual(self.command("doctor json")["portable_revision"], "R4")

    def test_temporal_noise(self):
        original = self.core.search_training(SERVER)
        for word in ("today", "now", "currently"):
            self.assertEqual(original, self.core.search_training(f"{SERVER[:-1]} {word}?"))

    def test_positive_feedback(self):
        query = "Wie können wir bei Überlastung die Stabilität im Rechenzentrum erhalten?"
        self.assertFalse(self.core.search_training(query))
        self.command(f'atheria feedback accept "{query}" "{ROWS[1][0]}"')
        restored = ns.NovaAtheriaRuntime({}, Path.cwd())
        self.assertTrue(restored.search_training(query))
        variant = "Stabilität im Rechenzentrum bei Überlastung erhalten"
        self.assertEqual(restored.search_training(variant)[0]["category"], "stability")
        self.assertFalse(restored.search_training(BODY))
        self.command(f'atheria feedback clear "{query}" "{ROWS[1][0]}"')
        self.assertFalse(self.core.search_training(query))

    def test_negative_feedback(self):
        self.command(f'atheria feedback reject "{SERVER}" "{ROWS[1][0]}"')
        self.assertFalse(self.core.search_training(SERVER))
        self.assertFalse(self.core.search_training(SERVER[:-1] + " today?"))
        self.assertTrue(self.core.search_training(GERMAN))
        self.command(f'atheria feedback clear "{SERVER}" "{ROWS[1][0]}"')
        self.assertTrue(self.core.search_training(SERVER))

    def test_competing_contexts(self):
        self.core.train_rows([(OAK, "biology", "Their roots provide support against wind."),
                              (BODY, "body", "Example for human body")])
        for question, category in [(OAK, "biology"), (BODY, "body"), (SERVER, "stability"),
                                   (previous.NETWORK, "stability"),
                                   ("How can trees maintain stability in winds?", "biology"),
                                   ("How can the body maintain stability under blood pressure?", "body")]:
            self.assertEqual([h["category"] for h in self.core.search_training(question)], [category])
        self.assertFalse(self.core.search_training("How to maintain stability under pressure?"))

    def test_identical_questions(self):
        self.core.train_rows([("Which port?", "one", "A"), ("Which port?", "two", "B")])
        self.assertEqual(self.core.search_training("Which port?"), [])
        self.assertEqual(self.core.search_training(SERVER, limit=0), [])

    def test_storage_rollback(self):
        old = self.core.training_store_path.read_bytes()
        with patch.object(cm, "write_json", side_effect=OSError("test")):
            with self.assertRaises(OSError):
                self.core.train_rows([("R4 offline storage test", "lab", "new")])
        self.assertEqual(old, self.core.training_store_path.read_bytes())
        self.assertEqual(len(self.core._loaded_training), len(ROWS))

    def test_unreadable_training_is_preserved(self):
        path = self.core.training_store_path
        path.write_bytes(b"{broken")
        restored = ns.NovaAtheriaRuntime({}, Path.cwd())
        with self.assertRaises(ValueError):
            restored.train_rows(ROWS)
        self.assertEqual(path.read_bytes(), b"{broken")

    def test_parallel_storage(self):
        def task(index):
            text = f"parallel write {index}"
            snap = self.app.lens.record("test", ns.CommandResult(output=text), "trace", text)
            self.app.memory.embed(text, entry_id=str(index))
            self.app.memory.search("parallel")
            return self.app.lens.get(snap) is not None

        with ThreadPoolExecutor(max_workers=8) as pool:
            self.assertTrue(all(pool.map(task, range(64))))
        self.assertEqual(self.app.memory.count(), 64)
        self.assertEqual(len(self.app.lens.list(limit=80)), 64)

    def test_mycelia(self):
        self.command('agent create Reviewer "Analyze {{input}}" --provider atheria')
        self.command('mycelia population create R4 --goal stability --seed Reviewer --target-size 2')
        for query, answerable in [(SERVER, True), (OAK, False), (BODY, False), (GERMAN, True)]:
            data = self.command(f'mycelia coevolve run R4 --cycles 2 --input "{query}"')
            for cycle in data["cycles"]:
                self.assertTrue(cycle["evaluations"])
                for e in cycle["evaluations"]:
                    self.assertFalse(e["error"])
                    self.assertEqual(e["metrics"]["abstained"], float(not answerable))
                    self.assertEqual(e["fitness"] > 0, answerable)
                    self.assertEqual(e["metrics"]["invariant_alignment"], 0)


def check():
    result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(PortableR4))
    if not result.wasSuccessful():
        raise RuntimeError("R4-Regressionstest fehlgeschlagen")


if __name__ == "__main__":
    check()
