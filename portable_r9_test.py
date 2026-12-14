"""Portable R9 field replay, new domains and prospective validation."""
import random
import unittest

import portable_r7_test as old
from nova.discovery import generate, review
from nova.facts import FactGraph

MACHINES = [
    ("Atlas", "24", "1200 m", "4 kW"),
    ("Meridian", "48", "2.4 km", "6500 W"),
    ("Phoenix", "72", "3600 m", "9 kW"),
]


def graph(points, reverse=False):
    rows = [dict(question=f"@fact Lot {i} :: {prop}", answer=value, category="trial")
            for i,(x,y) in enumerate(points)
            for prop,value in [("Typ","Los"),("Anzahl",str(x)),("Masse",str(y)+" g")]]
    return FactGraph(rows[::-1] if reverse else rows)


class PortableR9(unittest.TestCase):
    command = old.PortableR7.command
    setUp = old.PortableR7.setUp
    fact = old.PortableR7.fact
    answer = old.PortableR7.answer
    explain = old.PortableR7.explain

    def add(self, name, kind, **properties):
        self.fact(name,"Typ",kind)
        for prop, value in properties.items():
            self.fact(name,prop,value)

    def setup_machines(self):
        for name, count, length, power in MACHINES:
            self.add(name,"Webstuhl", Spulen=count, Garnverbrauch=length, Leistung=power)

    def test_weberei(self):
        self.setup_machines()
        self.assertEqual(self.answer("Wie viel Garn verbraucht Atlas pro Spule?"), "50 m/Spule")
        ties = self.answer("Welcher Webstuhl verbraucht am wenigsten Garn pro Spule?")
        for name,*_ in MACHINES:
            self.assertIn(name, ties)
        self.assertEqual(self.answer("Welcher Webstuhl hat die geringste Leistung pro Spule?"), "Phoenix (125 W/Spule)")
        self.assertIn("72 kWh",self.answer("Wie viel Energie benötigt Phoenix in acht Stunden?"))
        self.assertIn("156 kWh",self.answer("Wie viel Energie benötigen alle Webstühle zusammen in acht Stunden?"))
        q = "Welche Gemeinsamkeit haben alle drei Webstühle hinsichtlich ihres Garnverbrauchs pro Spule?"
        hit = self.explain(q)
        self.assertEqual(set(hit["values"].values()), {"50"})
        self.assertEqual(len(hit["evidence"]),9)
        self.assertFalse(self.answer(q.replace("drei","vier")))

    def test_falsification(self):
        self.setup_machines()
        report = self.command("atheria discover Webstuhl")
        rid = report["id"]
        self.assertEqual(report["models"][0]["value"], "50")
        self.assertEqual(self.command("mycelia validate Webstuhl")["checks"][0]["status"],"no_new_data")
        self.add("Titan","Webstuhl", Spulen="100", Garnverbrauch="4200 m")
        retest = self.command(f"atheria validate Webstuhl {rid}")
        self.assertEqual(retest["checks"][0]["exceptions"],{"Titan":"42"})
        self.assertEqual(retest["checks"][0]["status"],"falsified")
        self.assertEqual(retest["checks"][1]["status"],"inconclusive")
        updated = self.command("mycelia discover Webstuhl")
        self.assertEqual(updated["models"][0]["status"],"counterexamples")
        self.assertEqual(updated["skipped"]["leistung"],"incomplete_group")
        self.assertEqual(self.command("atheria history Webstuhl")[-1],report)
        self.assertEqual(self.command(f"mycelia validate Webstuhl {rid}")["checks"],retest["checks"])

    def test_agent_delivery(self):
        self.setup_machines()
        self.command('agent create Auditor "Check {{input}}" --provider atheria')
        self.command('mycelia population create Lab --goal analysis --seed Auditor --target-size 2')
        result = self.command('mycelia coevolve run Lab --cycles 2 --input "Wie viel Garn verbraucht Atlas pro Spule?"')
        self.assertEqual(len(result["cycles"]), 2)
        for cycle in result["cycles"]:
            self.assertTrue(cycle["evaluations"])
            for agent in cycle["evaluations"]:
                self.assertFalse(agent["error"])
                self.assertIn("50 m/Spule",agent["output"])

    def test_new_domains(self):
        self.add("Rose","Druckerei", Ausgaben="10", Exemplare="500")
        self.add("Lilie","Druckerei", Ausgaben="3", Exemplare="180")
        self.assertEqual(self.answer("Wie viele Exemplare hat Rose pro Ausgabe?"),"50 Exemplare/Ausgabe")
        self.assertIn("Lilie", self.answer("Maximum Exemplare pro Ausgabe aller Druckereien"))
        self.assertFalse(self.answer("Wie viele Exemplare hat Rose Nord pro Ausgabe?"))

    def test_pottery(self):
        for name, n, clay in [("Terra", "10", "2 kg"), ("Siena","5","1000 g"), ("Sand","15","3000 g")]:
            self.add(name,"Charge", Gefässe=n, Tonverbrauch=clay)
        self.assertEqual(self.answer("Wie viel Ton verbraucht Terra pro Gefäss?"),"200 g/Gefäss")
        model=self.command("atheria discover Charge")["models"][0]
        self.assertEqual(model["value"],"200")
        self.add("Glasur","Charge", Gefässe="4", Tonverbrauch="800 g")
        review_result = self.command("atheria validate Charge")
        self.assertFalse(review_result["independent_validation"])
        self.assertEqual(review_result["checks"][0]["status"],"supported_on_new_data")

    def test_lighting(self):
        self.add("Auen","Leuchte", Leistung="75 W", Dauer="2 h")
        self.add("Moor","Leuchte", Leistung="0.025 kW")
        self.assertIn("0.05 kWh",self.answer("Wie viel Energie benötigen alle Leuchten in 30 Minuten?"))
        self.assertIn("0.15 kWh",self.answer("Wie viel Energie benötigt Auen in zwei Stunden?"))
        self.assertEqual(self.command("atheria derive Auen Leistung * Dauer")["answer"],"540000 J")
        self.assertFalse(self.answer("Wie viel Energie benötigt Auen Nord in zwei Stunden?"))
        self.assertFalse(self.answer("Wie viel Energie benötigt Auen in -3 Stunden?"))
        self.fact("Auen","Spitzenleistung","100 W")
        self.assertFalse(self.answer("Wie viel Energie benötigt Auen in drei Stunden?"))

    def test_print_shop(self):
        self.add("Rolle","Auftrag", Breite="70 cm", Rand="5 mm", Seiten="0")
        self.assertEqual(self.command("atheria derive Rolle Breite - Rand")["answer"],"0.695 m")
        self.assertEqual(self.command("atheria derive Rolle Breite + Rand")["answer"],"0.705 m")
        self.assertEqual(self.command("atheria derive Rolle Breite / Rand")["answer"],"140")
        for expression in ["Breite / Seiten", "Rand + Seiten","Breite ** Rand"]:
            self.assertTrue(self.app.route("atheria derive Rolle "+expression).error)

    def test_bad_groups(self):
        for i,v in enumerate(["0","2","4"]):
            self.add("Feld"+str(i),"Parzelle", Bäume=v, Menge="15 l")
        self.assertFalse(self.answer("Menge pro Bäume von Feld0"))
        self.assertFalse(self.answer("Maximum Menge pro Bäume aller Parzellen"))
        self.assertTrue(self.app.route("atheria discover Unbekannt").error)
        self.assertTrue(self.app.route("atheria validate Parzelle 987").error)
        self.assertFalse(self.command("atheria discover Parzelle")["models"])

    def test_random_holdouts(self):
        rng = random.Random(901)
        for _ in range(40):
            slope, offset = rng.randint(2,59), rng.randint(1,99)
            data = [(j,slope*j+offset) for j in rng.sample(range(1,100),6)]
            fit = generate(graph(data[:5]),"Los")
            self.assertEqual(fit,generate(graph(data[:5],True),"Los"))
            self.assertEqual(fit["models"][0]["slope"],str(slope))
            self.assertEqual(review(graph(data),fit)["checks"][0]["status"],"supported_on_new_data")
            data[-1] = (data[-1][0],data[-1][1]+1)
            self.assertEqual(review(graph(data),fit)["checks"][0]["status"],"falsified")

    def test_constant_product(self):
        result = generate(graph([(1,60),(2,30),(3,20),(4,15)]),"Los")
        self.assertEqual(result["models"][0]["operation"],"product")
        self.assertEqual(result["associations"][0]["order"],"nonincreasing")

    def test_changed_training(self):
        result = generate(graph([(1,3),(2,6),(3,9)]),"Los")
        changed = review(graph([(1,3),(2,7),(3,9)]),result)["checks"][0]
        self.assertEqual(changed["changed"],["Lot 1"])
        self.assertEqual(changed["status"],"inconclusive")


def check():
    result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(PortableR9))
    if not result.wasSuccessful():
        raise RuntimeError("R9-Regressionstest fehlgeschlagen")


if __name__ == "__main__":
    check()
