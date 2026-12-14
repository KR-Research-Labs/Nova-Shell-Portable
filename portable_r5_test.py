"""Portable R5 regression tests in a fresh, disposable profile."""
import unittest
from pathlib import Path
import nova_shell as ns
import portable_r4_test as r4

CLUSTER = "How can a computing cluster remain stable when thousands of requests arrive simultaneously?"
CAPACITY = "How can we prevent system instability when processing capacity is exhausted?"
BRAIN = "How does the human brain distribute computational resources under cognitive overload?"
GENERIC = "How can we maintain stability under pressure?"
TARGET = r4.ROWS[1][0]
LABELS = ((CLUSTER, "accept"), (CAPACITY, "accept"), (BRAIN, "reject"), (GENERIC, "reject"))


class PortableR5(unittest.TestCase):
    command = r4.previous.PortableR3.command

    def setUp(self):
        r4.previous.PortableR3.setUp(self)
        self.core.train_rows(r4.ROWS)

    def label(self, query, value):
        self.command(f'atheria feedback {value} "{query}" "{TARGET}"')

    def check_cases(self, runtime):
        for query in [CLUSTER, CAPACITY, CLUSTER.replace("thousands", "millions"),
                      CAPACITY.replace("exhausted", "depleted"),
                      "How can a compute cluster stay stable during a sudden burst of requests?",
                      "Wie bleibt ein Server bei vielen gleichzeitigen Anfragen stabil?",
                      "How do I keep a server reliable during traffic spikes?",
                      "How do I avoid instability when CPU capacity runs out?",
                      *r4.RELATED]:
            with self.subTest(query=query):
                hits = runtime.search_training(query)
                self.assertEqual([x["category"] for x in hits], ["stability"])
        for query in [BRAIN, BRAIN.replace("distribute", "allocate"), GENERIC,
                      GENERIC.replace("?", " today?"), GENERIC.replace("can we", "do we"),
                      "How can a biological neural network maintain stability under excessive stimulation?",
                      "How can a submarine maintain stability under increasing external pressure?",
                      "How can a government maintain economic stability during an international crisis?",
                      "How can we distribute resources more efficiently?",
                      "Can a cardiac network remain stable during overload?",
                      "Wie bleibt der Kreislauf bei körperlicher Überlastung stabil?",
                      "How can we maintain stability under market pressure?",
                      *r4.UNRELATED]:
            with self.subTest(query=query):
                self.assertEqual(runtime.search_training(query), [])

    def test_unassisted(self):
        self.check_cases(self.core)

    def test_imported_feedback(self):
        for query, label in LABELS:
            self.label(query, label)
        restored = ns.NovaAtheriaRuntime({}, Path.cwd())
        self.check_cases(restored)
        for query, expected in [(CLUSTER.replace("thousands", "millions"), True),
                                (CAPACITY.replace("exhausted", "depleted"), True),
                                (GENERIC.replace("?", " today?"), False),
                                (BRAIN.replace("distribute", "allocate"), False)]:
            hit = next(h for h in restored.search_training(query, explain=True) if h["question"] == TARGET)
            self.assertEqual(hit["accepted"], expected)
            self.assertEqual(hit["reason"], "feedback_variant")

    def test_clarify(self):
        result = self.command("atheria chat " + GENERIC)
        self.assertTrue(result["abstained"])
        self.assertIn("?", result["clarification"])
        self.assertFalse(result["primary_answer"])

    def test_unrelated_topic_and_clear(self):
        question = "Where is my bicycle?"
        self.core.train_rows([(question, "travel", "Garage B")])
        query = "Where did I park my bike?"
        self.command(f'atheria feedback accept "{query}" "{question}"')
        self.assertEqual(self.core.search_training("Where did I park my bike today?")[0]["answer"], "Garage B")
        self.assertFalse(self.core.search_training("Where did I park my car today?"))
        self.command(f'atheria feedback clear "{query}" "{question}"')
        self.assertFalse(self.core.search_training(query))

    def test_cross_domain_aliases(self):
        independent = [
            ("How to repair a violin bridge?", "music", "fix", "repair", "violin", "guitar"),
            ("How to reduce warehouse delivery delays?", "logistics", "decrease", "reduce", "warehouse", "school"),
            ("How to protect tomato seedlings from frost?", "garden", "shield", "protect", "tomato", "pepper"),
            ("Where can I find the cobalt invoice?", "office", "locate", "find", "cobalt", "silver"),
            ("Wie kann man die Lautstärke reduzieren?", "audio", "senken", "reduzieren", "Lautstärke", "Drehzahl"),
            ("How to remove marks on linen?", "textile", "delete", "remove", "linen", "glass"),
        ]
        for question, category, new, old, target, changed in independent:
            self.core.train_rows([(question, category, category)])
            variant = question.replace(old, new)
            with self.subTest(question=question):
                self.assertEqual([x["category"] for x in self.core.search_training(variant)], [category])
                self.assertFalse(self.core.search_training(variant.replace(target, changed)))

    def test_slots(self):
        pairs = [
            ("Where is locker 27?", "Where is locker 72?"),
            ("Send crates from Oxford to Dover", "Send crates from Dover to Oxford"),
            ("Is the limit above 12 kg?", "Is the limit below 12 kg?"),
            ("Which mix uses 1.5 liters?", "Which mix uses 15 liters?"),
            ("Should I enable recording?", "Should I disable recording?"),
            ("Should I water the herbs?", "Should I not water the herbs?"),
            ("How do I increase guitar volume?", "How do I reduce guitar volume?"),
            ("How do I open the archive?", "How do I close the archive?"),
        ]
        for source, opposite in pairs:
            self.core.train_rows([(source, "control", "A")])
            with self.subTest(question=source):
                self.assertTrue(self.core.search_training(source))
                self.assertFalse(self.core.search_training(opposite))

    def test_feedback_other_domains(self):
        for i, subject in enumerate(["violet parcels", "saxophone reeds", "basil seeds",
                                     "ceramic bowls", "track switches", "quartz prisms"]):
            target = f"Where is shelf {i}?"
            self.core.train_rows([(target, "invented", f"Room {i}")])
            query = f"How can we locate the {subject}?"
            variant = f"How do we find the {subject} today?"
            self.assertFalse(self.core.search_training(variant))
            for action, expected in [("accept", True), ("reject", False), ("clear", False)]:
                self.command(f'atheria feedback {action} "{query}" "{target}"')
                self.assertEqual(bool(self.core.search_training(variant)), expected)
                self.assertFalse(self.core.search_training(variant.replace(subject, "novel tools")))

    def test_conflicting_labels(self):
        self.label("How do we locate the blue widget?", "accept")
        self.label("How can we find the blue widget?", "reject")
        q = "How do we find the blue widget today?"
        self.assertFalse(self.core.search_training(q))
        self.assertTrue(self.command("atheria chat " + q)["clarification"])

    def test_competing_domains(self):
        self.core.train_rows([
            ("How can we protect a violin during transport?", "music", "Use a violin case"),
            ("How can we protect a painting during transport?", "art", "Use a crate")])
        self.assertFalse(self.core.search_training("How can we protect during transport?"))
        for item, category in [("violin", "music"), ("painting", "art")]:
            result = self.core.search_training(f"How do we shield a {item} during transport?")
            self.assertEqual([h["category"] for h in result], [category])

    def test_combine_unseen_terms(self):
        target = "Where is the equipment desk?"
        self.core.train_rows([(target, "desk", "Desk C")])
        query = "Locate blue neralux units"
        for text in ["Locate red velora units", "Locate blue velora units", "Locate red neralux units"]:
            self.command(f'atheria feedback accept "{text}" "{target}"')
        restored = ns.NovaAtheriaRuntime({}, Path.cwd())
        self.assertEqual(restored.search_training(query)[0]["reason"], "learned_slot")
        self.assertFalse(restored.search_training("Locate green neralux units"))
        self.assertFalse(restored.search_training("Locate blue neralux files"))
        self.command(f'atheria feedback reject "{query}" "{target}"')
        self.assertFalse(self.core.search_training(query))
        self.assertFalse(self.core.search_training(query + " today"))
        self.command(f'atheria feedback clear "{query}" "{target}"')
        self.assertTrue(self.core.search_training(query))
        self.command(f'atheria feedback clear "Locate red neralux units" "{target}"')
        self.assertFalse(self.core.search_training(query))

    def test_original_r4_location(self):
        query = "Wie können wir bei Überlastung die Stabilität im Rechenzentrum erhalten?"
        self.assertEqual(self.core.search_training(query)[0]["category"], "stability")
        self.label(query, "accept")
        self.assertEqual(self.core.search_training("Stabilität im Rechenzentrum bei Überlastung erhalten")[0]["category"], "stability")
        self.label(query, "clear")
        self.assertEqual(self.core.search_training(query)[0]["category"], "stability")

    def test_numeric_feedback(self):
        for phrase, other in [("Box 25", "Box 52"), ("Limit < 25", "Limit > 25"),
                              ("Parcel 2.5", "Parcel 25"), ("price of thousands of items", "price of millions of items")]:
            self.label(phrase, "accept")
            self.assertTrue(self.core.search_training(phrase))
            self.assertFalse(self.core.search_training(other))

    def test_extra_controls(self):
        for query in ["How does a CPU maintain stable voltage under load?",
                      "How can an overloaded power network remain stable?",
                      "How can a bridge maintain stability under heavy load?",
                      "How can a compute cluster lose stability under pressure?",
                      "How to measure server stability under pressure?",
                      "How does a tennis server maintain stability under pressure?",
                      "How to prevent stability under excessive server load?",
                      "How can I maintain stability under pressure from my boss?"]:
            self.assertFalse(self.core.search_training(query), query)
        for query in ["Wie bleibt ein Rechner bei sehr hoher Last stabil?",
                      "How can a backend stay stable with an influx of connections?",
                      "How can a cluster handle a traffic spike without crashing?",
                      "How can a web service remain stable when bombarded by parallel queries?"]:
            self.assertEqual(self.core.search_training(query)[0]["category"], "stability")

    def test_unseen_slots(self):
        pairs = [
            ('Is a dax compatible with a miv?', 'Is a dax compatible with a zup?'),
            ('What does the violet lever control?', 'What does the silver lever control?'),
            ('Which route links Quito and Lima?', 'Which route links Quito and Rome?'),
            ('How do I care for a red rose?', 'How do I care for a blue rose?'),
            ('When does train K17 arrive?', 'When does train K18 arrive?'),
            ('What is the code for the west storage room?', 'What is the code for the east storage room?'),
            ('Where can I find the access key for building Indigo?', 'Where can I find the access key?'),
            ('What is the capacity of an AA battery?', 'What is the capacity of an AAA battery?'),
            ('When does the tram leave for Dresden?', 'When does the tram leave?'),
            ('Where are the blue gloves stored?', 'Where are the gloves stored?'),
            ('How do I ship a parcel to Paris?', 'How do I ship a parcel from Paris?'),
            ('How do we convert meters to feet?', 'How do we convert feet to meters?'),
            ('Is the voltage -5 V?', 'Is the voltage +5 V?'),
            ('Where is the project report for Luna?', 'Where is the project report for Sol?'),
            ('Can I replace plastic with metal?', 'Can I replace metal with plastic?'),
            ('What is the price for thousands of stamps?', 'What is the price for millions of stamps?'),
        ]
        for index, (question, other) in enumerate(pairs):
            self.core.train_rows([(question, "hold", str(index))])
            with self.subTest(query=other):
                self.assertFalse(self.core.search_training(other))
                self.assertEqual(self.core.search_training(question)[0]["answer"], str(index))

    def test_invented_vocabulary(self):
        """24 independent sets of six trials each, after a disk round trip."""
        import string
        from random import Random

        rng = Random(513)
        def name():
            return "".join(rng.choices(string.ascii_lowercase, k=7))

        rows = [tuple(name() for _ in range(8)) for _ in range(24)]
        self.core.train_rows([(f"Who owns {row[0]}?", row[0], row[0]) for row in rows])
        for owner, a, b, x, y, _, z, _ in rows:
            target = f"Who owns {owner}?"
            for prefix, kind in [(a, x), (b, x), (a, y)]:
                self.command(f'atheria feedback accept "Find {owner} {prefix} {kind}" "{target}"')
            self.command(f'atheria feedback reject "Find {owner} {b} {z}" "{target}"')

        restored = ns.NovaAtheriaRuntime({}, Path.cwd())
        for owner, a, b, x, y, other, z, unknown in rows:
            trials = [
                (f"Find {owner} {b} {y}", [owner]),
                (f"Locate {owner} {a} {y} today", [owner]),
                (f"Locate {owner} {b} {z}", []),
                (f"Find {owner} {b} {unknown}", []),
                (f"Find {other} {b} {y}", []),
                (f"Find {owner} {a} {y} 56", []),
            ]
            for question, expected in trials:
                with self.subTest(question=question):
                    self.assertEqual([r["answer"] for r in restored.search_training(question)], expected)

    def test_metadata_is_not_a_quantity(self):
        self.core.train_rows([
            ("turquoise_archive segment 1", "notes", "Stored in room T."),
            ("Architect feedback 1799999999", "architect_feedback", "urban_camera_j7 needs a filter."),
            ("Shelf 19", "inventory", "Tray C"),
        ])
        self.assertEqual(self.core.search_training("turquoise_archive")[0]["answer"], "Stored in room T.")
        self.assertIn("needs a filter", self.core.search_training("urban_camera_j7")[0]["answer"])
        self.assertFalse(self.core.search_training("turquoise_archive segment 2"))
        self.assertFalse(self.core.search_training("urban_camera_j8"))
        self.assertFalse(self.core.search_training("Shelf 18"))

    def test_mycelia(self):
        self.command('agent create Reviewer "Analyze {{input}}" --provider atheria')
        self.command('mycelia population create R5 --goal stability --seed Reviewer --target-size 2')
        for query, expected in [(CLUSTER, True), (GENERIC, False), (BRAIN, False), (CAPACITY, True)]:
            result = self.command(f'mycelia coevolve run R5 --cycles 2 --input "{query}"')
            for cycle in result["cycles"]:
                self.assertTrue(cycle["evaluations"])
                for evaluation in cycle["evaluations"]:
                    self.assertFalse(evaluation["error"])
                    self.assertEqual(evaluation["fitness"] > 0, expected)
                    self.assertEqual(evaluation["metrics"]["abstained"], float(not expected))


def check():
    result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(PortableR5))
    if not result.wasSuccessful():
        raise RuntimeError("R5-Regressionstest fehlgeschlagen")


if __name__ == "__main__":
    check()
