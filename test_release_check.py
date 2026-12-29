import hashlib
import json
from pathlib import Path
import tempfile
import unittest

import release_check as rc

ROOT = Path(__file__).resolve().parent
TAG = "v0.4.8"


class ReleaseCheck(unittest.TestCase):
    def test_runtime_target_and_patch_inventory(self):
        runtime = ROOT / "enhancements/openbot"
        manager = (runtime / "manage.py").read_text(encoding="utf8")
        pin = "60d3e8fad1b308de5e7bd7ee894a781b5f8abc26"
        self.assertIn(f'PIN = "{pin}"', manager)
        self.assertIn("OpenBot 0.96.9", manager)
        for path in (runtime / "README.md", ROOT / "REFERENCES.md", ROOT / "OPERATING-GUIDE.md"):
            text = path.read_text(encoding="utf8")
            self.assertIn(pin, text)
            self.assertIn("OpenBot 0.96.9", text)
        patches = json.loads((runtime / "manifest.json").read_text(encoding="utf8"))["patches"]
        names = [name.removeprefix("enhancements/openbot/") for name in rc.inventory(ROOT, TAG)
                 if name.startswith("enhancements/openbot/patches/")]
        self.assertEqual(list(patches), names)
        self.assertEqual(len(names), 2)
        for name in names:
            self.assertEqual(hashlib.sha256((runtime / name).read_bytes()).hexdigest(), patches[name])

    def test_current_kit(self):
        names = rc.inventory(ROOT, TAG)
        raw = rc.build(ROOT, names)
        self.assertEqual(raw, rc.build(ROOT, names))
        rc.verify(ROOT, names, raw)
        for incorrect in [names[::-1], names[:-1], names + [names[0]]]:
            with self.assertRaises(ValueError):
                rc.verify(ROOT, incorrect, raw)
        with self.assertRaises(ValueError):
            rc.verify(ROOT, names, bytes(524289))

    def test_unsafe_path_or_stale_guide(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            for f in ("QUICKSTART.md", "README.md", "RELEASE-NOTES.md"):
                (root / f).write_bytes((ROOT / f).read_bytes())
            guide = root / "QUICKSTART.md"
            original = guide.read_text()
            for altered in (original.replace("BOOTSTRAP.md", "../BOOTSTRAP.md"),
                            original.replace("tomemybots-0.4.8.zip", "tomemybots-0.4.7.zip")):
                guide.write_text(altered)
                with self.assertRaises(ValueError):
                    rc.inventory(root, TAG)

    def test_current_release_summary(self):
        link = f"[{TAG}](https://github.com/taejunoh/tomemybots/releases/tag/{TAG})"
        rc.check_status("# Product\n\n## Current\n" + link + "\n## History\nv0.4.7 is a candidate", TAG)
        for text in (link + "\nv0.4.8은 로컬 후보입니다.", link + "\nv0.4.8 is a local candidate", "old"):
            with self.assertRaises(ValueError):
                rc.check_status("# Product\n" + text, TAG)

    def test_evidence(self):
        commit = "a" * 40
        assets = {"test.zip": b"blob", "test.zip.sha256": b"hash"}
        meta = dict(tag_name=TAG, draft=False, prerelease=False, published_at="2026-01-01",
                    assets=[dict(name=n, size=len(b), digest="sha256:" + hashlib.sha256(b).hexdigest(),
                                 browser_download_url=f"https://github.com/taejunoh/tomemybots/releases/download/{TAG}/{n}")
                            for n, b in assets.items()])
        rc.published(meta, TAG, commit, commit, assets)
        for bad in (dict(draft=True), dict(prerelease=True), dict(tag_name="old"), dict(assets=[])):
            with self.assertRaises(ValueError):
                rc.published(meta | bad, TAG, commit, commit, assets)
        with self.assertRaises(ValueError):
            rc.published(meta, TAG, commit, "b"*40, assets)
        with self.assertRaises(ValueError):
            rc.published(meta, TAG, commit, commit, assets | {"test.zip": b"bad!"})


if __name__ == "__main__":
    unittest.main()
