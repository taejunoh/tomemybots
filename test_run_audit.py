import unittest

from run_audit import summarize, unique_fields


class AuditTests(unittest.TestCase):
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
