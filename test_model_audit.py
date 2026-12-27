"""Synthetic profile, route and invocation evidence. No CLI or provider access."""
import json
from pathlib import Path
import unittest

from model_audit import summarize, unique
from plan import build_plan

ROOT = Path(__file__).resolve().parent
MANIFEST = json.loads((ROOT / "standard.json").read_text())
DESIGN = json.loads((ROOT / "scenarios/design-first.json").read_text())
PRIMARY = dict(provider="claude", model="claude-opus-5-6", effort="high")
BACKUP = dict(provider="codex", model="gpt-6.3-astra", effort="high")
SAVED = dict(**PRIMARY, automatic=False, manual_backup=BACKUP)
SCOPE = dict(request="request-a", revision="candidate-a")
CALL = dict(**SCOPE, **PRIMARY, id="event-a", role="frontend", mode="primary", success=True)
ENV = dict(provider="claude", model="claude-opus-5-6", version="1.10.0", minimum="1.9.9",
           subscription=True, model_available=True, no_additional_spend=True, supported_efforts=["high"])


class ModelAuditTests(unittest.TestCase):
    def setUp(self):
        self.plan = build_plan(MANIFEST, DESIGN)

    def frontend(self, **changes):
        return summarize(self.plan, {**SCOPE, **changes})["roles"]["frontend"]

    def test_saved_does_not_imply_called(self):
        result = summarize(self.plan, {"profiles": {"frontend": SAVED}})
        self.assertEqual(len(result["roles"]), 10)
        self.assertEqual(result["roles"]["frontend"]["saved"], "match")
        self.assertTrue(all(row["invocation"] == "unknown" for row in result["roles"].values()))
        self.assertEqual(result["distinct_calls"], 0)

    def test_partial_profile_and_drift(self):
        self.assertEqual(self.frontend(profiles={"frontend": PRIMARY})["saved"], "unknown")
        for edits in (dict(automatic=True), dict(manual_backup=None), dict(effort="max"),
                      dict(provider="codex"), dict(manual_backup={**BACKUP, "effort": "medium"})):
            self.assertEqual(self.frontend(profiles={"frontend": {**SAVED, **edits}})["saved"], "mismatch")

    def test_preflight_is_specific_to_provider_model_and_effort(self):
        row = self.frontend(preflight=[ENV])
        self.assertEqual(row["preflight"]["status"], "match")
        self.assertEqual(row["backup_preflight"]["status"], "unknown")
        for edits in (dict(version="1.9.8"), dict(subscription=False), dict(no_additional_spend=False),
                      dict(supported_efforts=["medium"])):
            row = self.frontend(preflight=[{**ENV, **edits}])
            self.assertEqual(row["preflight"]["status"], "mismatch")
        for edits in (dict(minimum=None), dict(model="different")):
            self.assertEqual(self.frontend(preflight=[{**ENV, **edits}])["preflight"]["status"], "unknown")

    def test_catalog_denial_overrides_subscription_and_effort(self):
        unavailable = self.frontend(preflight=[{**ENV, "model_available": False}])["preflight"]
        self.assertEqual(unavailable["status"], "mismatch")
        self.assertFalse(unavailable["model_available"])
        omitted = {k: v for k, v in ENV.items() if k != "model_available"}
        self.assertEqual(self.frontend(preflight=[omitted])["preflight"]["status"], "unknown")

    def test_no_inference_from_outcome(self):
        row = self.frontend(calls=[{**CALL, "success": False}])
        self.assertEqual(row["invocation"], "match")
        self.assertFalse(row["calls"][0]["success"])
        self.assertEqual(row["saved"], "unknown")
        self.assertEqual(self.frontend(calls=[{**CALL, "effort": None}])["invocation"], "unknown")

    def test_manual_requires_authorization_and_no_automatic(self):
        switch = {**CALL, **BACKUP, "mode": "manual"}
        for edits, status in (({}, "unknown"), (dict(authorized=False), "mismatch"),
                              (dict(authorized=True), "match"),
                              (dict(mode="automatic", authorized=True), "mismatch"),
                              (dict(authorized=True, effort="medium"), "mismatch")):
            self.assertEqual(self.frontend(calls=[{**switch, **edits}])["invocation"], status)

    def test_no_stale_mixed_or_contradictory_calls(self):
        for changes in (dict(revision="stale"), dict(request="other"), dict(success=False),
                        dict(role="unknown"), dict(raw_prompt="redacted")):
            with self.assertRaises((ValueError, KeyError)):
                self.frontend(calls=[CALL, {**CALL, **changes}])
        self.assertEqual(len(self.frontend(calls=[CALL, CALL])["calls"]), 1)
        second = {**CALL, "id": "event-b", "model": "other"}
        row = self.frontend(calls=[CALL, second])
        self.assertEqual(row["invocation"], "mismatch")
        self.assertNotIn("event-b", json.dumps(row))

    def test_malformed_inputs_fail_closed(self):
        with self.assertRaises(ValueError):
            json.loads('{"calls":[],"calls":[]}', object_pairs_hook=unique)
        for evidence in ({"profiles": {"qa": {"automatic": 0}}}, {"preflight": [ENV, ENV]},
                         {"preflight": [{**ENV, "version": "invalid"}]}, {"credential": "redacted"}):
            with self.assertRaises(ValueError):
                summarize(self.plan, evidence)
        with self.assertRaises(ValueError):
            summarize({**self.plan, "status": "blocked"}, {})

    def test_single_subscription(self):
        single = json.loads((ROOT / "scenarios/single-provider.json").read_text())
        plan = build_plan(MANIFEST, single)
        self.assertIsNone(summarize(plan, {})["roles"]["frontend"]["backup_preflight"])


if __name__ == "__main__":
    unittest.main()
