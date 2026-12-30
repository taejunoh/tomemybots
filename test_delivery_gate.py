"""Synthetic negative controls, fault injection and deterministic ordering checks."""
import itertools
import json
from pathlib import Path
import subprocess
import sys
import unittest

from delivery_gate import evaluate

ROOT = Path(__file__).resolve().parent


def example(phase):
    content = (ROOT / "docs/DELIVERY-GATE.md").read_text(encoding="utf8")
    return json.loads(content.split("```json\n")[1 if phase == "preflight" else 2].split("```")[0])


class DeliveryGate(unittest.TestCase):
    def test_cli(self):
        for phase in ["preflight", "finish"]:
            raw = json.dumps(example(phase))
            for inp, code in [(raw, 0), (raw.replace('"current": true', '"current": false'), 1),
                              ("{}", 2), ('{"a":1,"a":2}', 2)]:
                p = subprocess.run([sys.executable, "-B", str(ROOT / "delivery_gate.py"), phase],
                                   input=inp, capture_output=True, text=True, cwd=ROOT)
                self.assertEqual(p.returncode, code, p.stdout + p.stderr)
                self.assertEqual(json.loads(p.stdout)["ready"], code == 0)

    def test_outside_scope(self):
        for phase in ("preflight", "finish"):
            row = example(phase)
            row["events"].append(dict(id="extra", type="start", ref="other"))
            self.assertIn("outside_scope", evaluate(phase, row)["reasons"])

    def test_inject_faults(self):
        for key, value in [("actor", "other"), ("scope", "different"), ("rounds", 3),
                           ("candidate", "b"*40), ("complete", False)]:
            self.assertFalse(evaluate("finish", dict(example("finish"), **{key:value}))["ready"])
        for key, value in [("by", "builder"), ("passed", False), ("candidate", "c"*40)]:
            row = example("finish")
            row["proof"]["qa"][key] = value
            self.assertFalse(evaluate("finish", row)["ready"])
        for kind in ["approval", "block", "delegate", "start", "cancel", "stop", "finish"]:
            row = example("finish")
            event = dict(id="late", type=kind)
            if kind in ("block", "approval", "start"):
                event["ref"] = "write"
            if kind == "delegate":
                row["assignments"]["late"] = "extra"
            row["events"].append(event)
            self.assertFalse(evaluate("finish", row)["ready"], kind)

    def test_one_owner_and_unique_work(self):
        row = example("preflight")
        row["events"].append(dict(id="started", type="start", ref="write"))
        self.assertFalse(evaluate("preflight", row)["ready"])
        row = example("finish")
        row["events"] += [dict(id="d2", type="delegate"), dict(id="r2", type="reply", ref="d2")]
        row["assignments"]["d2"] = row["assignments"]["d"]
        self.assertFalse(evaluate("finish", row)["ready"])

    def test_required_reply_and_block_all_orders(self):
        row = example("finish")
        row["events"] = [e for e in row["events"] if e["type"] != "reply"]
        row["events"].append(dict(id="b", type="block", ref="service"))
        for schedule in itertools.permutations([dict(id="u", type="unblock", ref="b"),
                                                dict(id="r", type="reply", ref="d"),
                                                dict(id="resume", type="auto_resume")]):
            for count in range(4):
                events = row["events"] + list(schedule[:count])
                ready = evaluate("finish", dict(row, events=events))["ready"]
                self.assertEqual(ready, {"r","u"} <= {e["id"] for e in events})

    def test_early_acceptance_before_write(self):
        row = dict(example("preflight"), level=4, acceptor="owner",
                   required=["qa", "review", "acceptance"],
                   events=[dict(id="a", type="accept", ref="acceptance")])
        self.assertIn("acceptance_order", evaluate("preflight", row)["reasons"])

    def test_risk_dependent_review_and_designated_acceptance(self):
        row = dict(example("finish"), level=3, consequential=False)
        self.assertTrue(evaluate("finish", row)["ready"])
        row["consequential"] = True
        self.assertFalse(evaluate("finish", row)["ready"])
        row.pop("consequential")
        row.update(level=4, acceptor="owner", rounds=1)
        for key, who in [("review", "peer"), ("acceptance", "owner")]:
            row["required"].append(key)
            row["events"].append(dict(id=key, type="accept", ref=key))
            row["proof"][key] = dict(by=who, candidate=row["candidate"], passed=True)
        self.assertTrue(evaluate("finish", row)["ready"])
        self.assertFalse(evaluate("finish", dict(row, acceptor="other"))["ready"])
        row["events"][-2:] = row["events"][-2:][::-1]
        self.assertFalse(evaluate("finish", row)["ready"])
