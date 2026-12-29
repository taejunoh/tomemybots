"""Repository-only tests. No tags or remote connection required."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import release_record as rr


def snapshot(files, n):
    return dict(tag=f"v1.0.{n}", host=f"0.96.{n}", pin=str(n)*40, files=files)


def impact(a, b):
    return rr.impact(snapshot(a, 1), snapshot(b, 2))


class RecordTests(unittest.TestCase):
    def test_kit_only(self):
        old = {"OPERATING-GUIDE.md": b"v1.0.1, host 0.96.1"}
        new = {"OPERATING-GUIDE.md": b"v1.0.2, host 0.96.2", rr.RUNTIME+"manage.py": b"x"}
        old[rr.RUNTIME+"README.md"] = b"runtime v1.0.1"
        new[rr.RUNTIME+"README.md"] = b"runtime v1.0.2"
        self.assertFalse(impact(old, {**old, rr.RUNTIME+"README.md": b"runtime v1.0.2"})["review"])
        delta = impact(old, new)
        self.assertEqual(delta["review"], ["custom source compatibility only"])
        self.assertTrue(delta["refresh_versioned_kit"])
        self.assertFalse(delta["automatic_writes"])
        self.assertEqual(delta["compare_roles"], [])
        self.assertFalse(impact({}, {"README.md": b"new"})["refresh_versioned_kit"])

    def test_unknown_policy_and_roles(self):
        def config(text):
            return json.dumps({"roles": [{"key": "owner", "instructions": text}]}).encode()
        old = {"standard.json": config("a"), "BOOTSTRAP.md": b"before"}
        new = {"standard.json": config("b"), "BOOTSTRAP.md": b"after",
               "schema.sql": b"unknown", "skills/example": b"changed", "model_audit.py": b"x"}
        delta = impact(old, new)
        self.assertEqual(delta["compare_roles"], ["owner"])
        self.assertEqual(set(delta["review"]), {"shared instructions", "affected skills",
                             "manual review before rollout", "model policy comparison"})

    def test_no_partial_remote_evidence_or_path_tags(self):
        with self.assertRaises(ValueError):
            rr.assets(None, snapshot({}, 1), None, Path("x"), None)
        with self.assertRaises(ValueError):
            rr.snapshot("../v1.0.1", None)

    @patch("release_record.subprocess.run")
    def test_reuse_requires_same_bytes_target_environment_and_success(self, run):
        raw = rr.rc.build(None, [])
        run.return_value.returncode = 0
        run.return_value.stderr = "Ran 2 tests in 0.1s\n\nOK\n"
        with tempfile.TemporaryDirectory() as d:
            file = Path(d) / "record.json"
            original = rr.tests(raw, "local-only", None)
            file.write_text(json.dumps({"tests": original}))
            self.assertTrue(rr.tests(raw, "local-only", file)["reused"])
            self.assertEqual(run.call_count, 2)
            self.assertFalse(rr.tests(raw, "saved-public-evidence", file)["reused"])
            self.assertFalse(rr.tests(raw+b"extra", "local-only", file)["reused"])
            with patch("platform.release", return_value="other"):
                self.assertFalse(rr.tests(raw, "local-only", file)["reused"])
            file.write_text(json.dumps({"tests": {"result": "unchecked"}}))
            self.assertFalse(rr.tests(raw, "local-only", file)["reused"])
            original["result"] = "failed"
            file.write_text(json.dumps({"tests": original}))
            run.return_value.returncode = 1
            with self.assertRaises(ValueError):
                rr.tests(raw, "local-only", file)
