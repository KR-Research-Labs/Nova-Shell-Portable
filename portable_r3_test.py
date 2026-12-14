"""Offline R3 regression checks against an isolated, temporary memory store."""
import tempfile
import unittest
from contextlib import chdir
from pathlib import Path
from unittest.mock import patch

import nova_shell as ns
from nova.relevance import content_metrics, evidence

ROWS = [
    ("edge inference pressure rises", "edge", "Reduce inference latency through local caching and adaptive workload distribution."),
    ("How to maintain stability under computational pressure?", "stability", "Preserve stable invariants and dynamically redistribute computational resources."),
    ("How to improve distributed inference?", "inference", "Balance workloads across available nodes and minimize communication overhead."),
]
NETWORK = "How can an overloaded decentralized AI network maintain reliable operation?"
OAK = "Why do oak trees lose their leaves in autumn?"
NOISE = "XQZ9187PLM4439"


class PortableR3(unittest.TestCase):
    def setUp(self):
        tmp = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.enterContext(chdir(tmp))
        memory = tmp / "userdata" / ".nova_shell_memory"
        self.enterContext(patch.multiple(ns, MEMORY=memory, LENS=tmp / "lens", DATA=tmp / "userdata"))
        self.enterContext(patch.object(ns.NovaVectorMemory, "DEFAULT_PATH", memory / "vector_memory.db"))
        self.app = ns.NovaShell()
        self.addCleanup(self.app._close_loop)
        self.core = self.app.atheria

    def command(self, line):
        result = self.app.route(line)
        self.assertFalse(result.error, result.error)
        return result.data

    def test_empty_and_persistence(self):
        self.assertEqual(self.core.search_training(NETWORK), [])
        self.assertTrue(self.command("atheria chat " + NETWORK)["abstained"])
        self.core.train_rows([("Wie lautet der Testcode?", "general", "Komet-7319")])
        restored = ns.NovaAtheriaRuntime({}, Path.cwd())
        self.assertEqual(restored.search_training("Wie lautet der Testcode?")[0]["answer"], "Komet-7319")

    def test_retrieval(self):
        self.core.train_rows(ROWS)
        for question, category, answer in ROWS:
            hit = self.core.search_training(question)[0]
            self.assertEqual((hit["category"], hit["answer"], hit["exact"]), (category, answer, True))
        self.assertEqual(self.core.search_training(NETWORK)[0]["category"], "stability")
        for query in [OAK, NOISE, "Why do trees lose their leaves under pressure?", "Wie backe ich einen Kuchen?", ""]:
            self.assertEqual(self.core.search_training(query), [], query)
        self.assertTrue(self.command("atheria chat " + OAK)["abstained"])
        self.assertFalse(self.command("atheria chat " + NETWORK)["abstained"])

    def test_no_length_bonus(self):
        self.assertEqual(evidence(NOISE, "A", "B", "long " * 900).support, 0)
        self.assertEqual(content_metrics("echo echo echo", "echo", [])[1], 1 / 3)

    def test_controls(self):
        self.core.train_rows(ROWS)
        for query in ["How to balance distributed workloads?", "How to reduce inference latency?",
                      "Wie kann man bei Überlastung die Stabilität erhalten?"]:
            self.assertTrue(self.core.search_training(query), query)
        for query in ["oak stability", "distributed flowers", "Why is the sky blue?",
                      "Wo wachsen Eichen?", "ZX77331", "the and in", "123456789"]:
            self.assertEqual(self.core.search_training(query), [], query)
        self.assertEqual(evidence("C++", "C#", "language", "code").matches, 0)
        self.assertEqual(content_metrics("Nothing relevant", NETWORK, [{"answer": ROWS[0][2], "score": 1.0}])[2], 0)

    def test_population(self):
        self.command('agent create Analyst "Analyze {{input}}" --provider atheria')
        self.command('agent create Scientist "Identify invariants in {{input}}" --provider atheria')
        self.command('mycelia population create Lab --goal stability --seed Analyst,Scientist --target-size 8 --mutation-rate 0.25 --selection-pressure 0.6')
        for query, answerable in [(ROWS[0][0], False), (ROWS[0][0], True), (NETWORK, True), (OAK, False), (NOISE, False)]:
            if answerable and not self.core.search_training(ROWS[0][0]):
                self.core.train_rows(ROWS)
            result = self.command(f'mycelia coevolve run Lab --cycles 5 --input "{query}"')
            self.assertEqual(len(result["cycles"]), 5)
            evaluations = [e for c in result["cycles"] for e in c["evaluations"]]
            self.assertTrue(evaluations)
            for e in evaluations:
                self.assertFalse(e["error"])
                metrics = e["metrics"]
                self.assertEqual(metrics["success"], 1)
                self.assertEqual(metrics["abstained"], float(not answerable))
                self.assertEqual(metrics["invariant_alignment"], 0)
                self.assertEqual(e["fitness"] > 0, answerable)
                self.assertEqual(metrics["atheria_alignment"] > 0, answerable)
            print(query, len(evaluations), "Bewertungen, letzte Fitness", evaluations[-1]["fitness"])


def check():
    result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(PortableR3))
    if not result.wasSuccessful():
        raise RuntimeError("R3-Regressionstest fehlgeschlagen")


if __name__ == "__main__":
    check()
