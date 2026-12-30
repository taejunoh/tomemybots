import copy
import json
from pathlib import Path
import re
import subprocess
import sys
import unittest

from evidence_check import abba, pairs


ROOT = Path(__file__).resolve().parent
EXAMPLES = re.findall(r"<<'JSON'\n(.*?)\nJSON", (ROOT/"docs/EVIDENCE-CHECK.md").read_text(), re.S)


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.p, self.b = map(json.loads, EXAMPLES)

    def test_cli_examples_and_exit_codes(self):
        def run(mode, text):
            return subprocess.run([sys.executable, "-B", str(ROOT/"evidence_check.py"), mode],
                                  input=text, text=True, capture_output=True)
        for mode, text in zip(["--pairs", "--abba"], EXAMPLES, strict=True):
            result = run(mode, text)
            self.assertEqual(result.returncode, 0)
            self.assertEqual(json.loads(result.stdout)["decision"], "review")
        self.assertEqual(run("--pairs", EXAMPLES[0].replace('"blinded":true', '"blinded":false')).returncode, 1)
        self.assertEqual(run("--abba", '{"x":0,"x":1}').returncode, 2)
        self.assertEqual(run("--pairs", EXAMPLES[0].replace('"a":false', '"a":true,"a":false')).returncode, 2)

    def test_control_regression_blocks_task_win(self):
        for a in (True, False):
            self.p["cases"]["copy"].update(a=a,b=False)
            self.assertEqual(pairs(self.p)["decision"], "hold")

    def test_missing_or_biased_evidence(self):
        for change in (dict(ba="right"), dict(ab="unknown"), dict(a=None),
                       dict(a=True, ab="tie", ba="tie"), dict(ba="tie")):
            p = copy.deepcopy(self.p)
            p["cases"]["pending"].update(change)
            self.assertEqual(pairs(p)["decision"], "inconclusive")
        for flag in ("independent", "matched", "blinded"):
            self.assertEqual(pairs({**self.p, flag:False})["decision"], "inconclusive")
        del self.p["cases"]["copy"]
        self.assertEqual(pairs(self.p)["decision"], "inconclusive")

    def test_model_comparison(self):
        with self.assertRaises(ValueError):
            pairs(dict(self.p, kind="model"))
        self.p["models"] = ["M","N"]
        with self.assertRaises(ValueError):
            pairs(self.p)
        self.assertEqual(pairs(dict(self.p, kind="model"))["decision"], "review")

    def test_budget_and_noise(self):
        self.b["runs"][3]["ms"] = 100
        for i in (1,2):
            self.b["runs"][i]["ms"] = 105
        self.assertEqual(abba(self.b)["decision"], "review")
        self.b["runs"][2]["ms"] = 106
        self.assertEqual(abba(self.b)["decision"], "hold")
        self.b["runs"][2]["ms"] = 200
        self.assertEqual(abba(self.b)["decision"], "inconclusive")
        for i in (1,2):
            self.b["runs"][i]["mib"] = 210
        self.assertEqual(abba(self.b)["decision"], "hold")

    def test_incomparable_measurements(self):
        for change in (dict(build="build1"), dict(conditions="D"), dict(ms=0), dict(mib=True),
                       dict(ms=1.1), dict(mib=None), dict(extra="redacted")):
            b = copy.deepcopy(self.b)
            b["runs"][1].update(change)
            with self.assertRaises(ValueError):
                abba(b)
        with self.assertRaises(ValueError):
            abba(dict(self.b, noise_pct=-1))
        self.b["runs"].pop()
        with self.assertRaises(ValueError):
            abba(self.b)
