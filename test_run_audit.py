import json
import subprocess
import sys
import unittest
from pathlib import Path

from run_audit import summarize, unique_fields, window


class AuditTests(unittest.TestCase):
    def test_window_keeps_unknown_coverage(self):
        early = {"required": ["qa"], "events": [{"id": "p", "type": "approval", "ref": "read"}],
                 "complete": ["requests"]}
        other = {"required": ["qa"], "observed": {"requests": [], "clicks": []},
                 "complete": ["requests", "clicks"]}
        result = window({"r1": early, "r2": other})
        self.assertEqual(result["states"], {"waiting_approval": 1, "unknown": 1})
        self.assertEqual(result["counts"]["requests"]["total"], 1)
        self.assertEqual(result["counts"]["clicks"], {"observed": 0, "complete_records": 1, "total": None})
        self.assertIsNone(result["counts"]["duplicates"]["total"])
        for invalid in ({}, [], {"bad id": early}):
            with self.assertRaises(ValueError):
                window(invalid)

    def test_documented_input_from_verified_kit(self):
        root = Path(__file__).resolve().parent
        guide = (root / "docs" / "RUN-AUDIT.md").read_text(encoding="utf-8")
        record = guide.split("python3 -B run_audit.py <<'JSON'\n", 1)[1].split("\nJSON", 1)[0]
        output = subprocess.run([sys.executable, "-B", "run_audit.py"], cwd=root,
                                input=record, text=True, capture_output=True, check=True)
        report = json.loads(output.stdout)
        self.assertEqual(report["counts"]["requests"], {"observed": 2, "total": None})
        self.assertIsNone(report["counts"]["clicks"]["total"])
        self.assertEqual(report["counts"]["resumes"]["total"], 0)
        self.assertEqual(report["outstanding"], ["independent-test"])

    def test_worker_done_with_late_prompts_and_open_qa(self):
        result = summarize(dict(required=["fix", "load"], accepted=["fix"],
                                worker_done=["w1"], observed=dict(
                                    requests=["report", "report", "cleanup"])))
        self.assertEqual(result["counts"]["requests"], {"observed": 2, "total": None})
        self.assertIsNone(result["counts"]["clicks"]["total"])
        self.assertEqual(result["outstanding"], ["load"])
        self.assertFalse(result["ready_for_owner_review"])

    def test_explicit_coverage_is_per_metric(self):
        result = summarize(dict(required=["qa"], accepted=["qa"],
                                observed=dict(requests=["denied"], resumes=[],
                                              interruptions=["stop"], retries=["r"]),
                                complete=["requests", "resumes", "interruptions"]))
        self.assertTrue(result["ready_for_owner_review"])
        counts = result["counts"]
        self.assertEqual(counts["requests"]["total"], 1)
        self.assertEqual(counts["resumes"]["total"], 0)
        self.assertEqual(counts["interruptions"]["total"], 1)
        self.assertIsNone(counts["retries"]["total"])

    def test_invalid_records(self):
        for data in [{}, dict(required=[]), dict(accepted=["other"]),
                     dict(complete=["clicks"]), dict(observed=dict(clicks=1)),
                     dict(observed=dict(typo=[])), dict(worker_done=["/private"]),
                     dict(done=True)]:
            with self.subTest(data=data), self.assertRaises(ValueError):
                summarize(dict({"required": ["qa"]}, **data) if data else data)
        with self.assertRaises(ValueError):
            unique_fields([("requests", ["one"]), ("requests", [])])

    def replay(self, *rows, complete=()):
        events = [dict(zip(("id", "type", "ref"), row)) for row in rows]
        return summarize(dict(required=["qa"], events=events, complete=list(complete)))

    def test_repeat_scopes_clicks_and_wait(self):
        rows = [("a", "approval", "scope"), ("a", "approval", "scope"),
                ("c", "click", "a"), ("g", "grant", "a"),
                ("b", "approval", "scope"), ("d", "decision"),
                ("x", "approval", "new-scope"), ("f", "finish")]
        result = self.replay(*rows, complete=["repeat_approvals", "resumes"])
        self.assertEqual(result["state"], "waiting_approval")
        self.assertEqual(result["pending_approvals"], ["b", "x"])
        counts = result["counts"]
        self.assertEqual(counts["requests"]["observed"], 3)
        self.assertEqual(counts["repeat_approvals"]["total"], 1)
        self.assertEqual(counts["clicks"], {"observed": 1, "total": None})
        self.assertEqual(counts["decisions"]["observed"], 1)
        self.assertEqual(counts["resumes"]["total"], 0)
        self.assertEqual(counts["premature_finishes"]["observed"], 1)

    def test_approval_blocker_distinct_from_keep_working(self):
        rows = [("a", "approval", "scope"), ("x", "accept", "qa"),
                ("k", "keep_working"), ("f", "finish")]
        result = self.replay(*rows)
        self.assertEqual(result["state"], "waiting_approval")
        self.assertFalse(result["ready_for_owner_review"])
        self.assertEqual(result["counts"]["keep_working"]["observed"], 1)
        self.assertEqual(result["counts"]["resumes"]["observed"], 0)
        denied = self.replay(*rows, ("d", "deny", "a"), ("r", "auto_resume"), ("end", "finish"))
        self.assertEqual(denied["state"], "denied")
        self.assertEqual(denied["counts"]["auto_completions"]["observed"], 0)

    def test_required_replies_chain_and_followup(self):
        chain = [("a", "delegate"), ("b", "delegate", "a"), ("c", "delegate"),
                 ("q", "question", "a"), ("m", "followup", "a"),
                 ("pass", "accept", "qa"), ("f", "finish"), ("b1", "reply", "b")]
        result = self.replay(*chain)
        self.assertEqual(result["state"], "waiting_reply")
        self.assertEqual(result["pending_replies"], ["a", "c"])
        self.assertFalse(result["ready_for_owner_review"])
        result = self.replay(*chain, ("a1", "reply", "a"), ("c1", "reply", "c"),
                             ("r", "auto_resume"), ("ok", "finish"), ("ok2", "finish"))
        self.assertEqual(result["state"], "completed")
        self.assertEqual(result["counts"]["auto_completions"]["observed"], 1)
        self.assertEqual(result["counts"]["premature_finishes"]["observed"], 1)

    def test_duplicate_attempt_vs_retry_and_user_resume(self):
        result = self.replay(("s", "start", "work"), ("s", "start", "work"),
                             ("s2", "start", "work"), ("s3", "retry", "work"),
                             ("a", "auto_resume"), ("k", "keep_working"), ("r", "resume"),
                             ("q", "accept", "qa"), ("z", "finish"))
        for name in ["duplicates", "retries", "auto_resumes", "resumes"]:
            self.assertEqual(result["counts"][name]["observed"], 1)
        self.assertEqual(result["counts"]["auto_completions"]["observed"], 0)
        self.assertEqual(result["state"], "completed")

    def test_invalid_or_ambiguous_links(self):
        for rows in [[("a", "delegate"), ("b", "delegate", "a"), ("c", "reply", "a")],
                     [("a", "delegate"), ("a", "finish")], [("x", "reply", "missing")],
                     [("x", "cancel"), ("y", "resume")], [("x", "accept", "wrong")],
                     [("x", "start")], [("x", "retry", "missing")], [("x", "unknown")]]:
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                self.replay(*rows)
        for extra in [{"accepted": []}, {"observed": {}}, {"events": [None]},
                      {"events": [{}]}, {"events": [{"id": "q", "type": "finish", "text": ""}]}]:
            with self.assertRaises(ValueError):
                summarize({"required": ["qa"], "events": [], **extra})

    def test_stop_fail_and_cancellation(self):
        for kind, expected in [("stop", "interrupted"), ("fail", "failed"),
                               ("cancel", "cancelled")]:
            result = self.replay(("x", "accept", "qa"), ("z", kind))
            self.assertEqual(result["state"], expected)
            self.assertFalse(result["ready_for_owner_review"])

    def test_documented_replay(self):
        guide = (Path(__file__).resolve().parent / "docs" / "RUN-AUDIT.md").read_text(encoding="utf-8")
        record = guide.split("python3 -B run_audit.py <<'JSON'\n", 2)[2].split("\nJSON", 1)[0]
        result = summarize(json.loads(record, object_pairs_hook=unique_fields))
        self.assertEqual(result["state"], "completed")
        self.assertEqual(result["counts"]["auto_completions"]["total"], 1)
        self.assertEqual(result["counts"]["resumes"]["total"], 0)
        self.assertIsNone(result["counts"]["clicks"]["total"])
