import json
import subprocess
import sys
import unittest
from pathlib import Path

from run_audit import summarize, unique_fields


class AuditTests(unittest.TestCase):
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
