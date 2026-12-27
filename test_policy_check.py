import tempfile
import unittest
from pathlib import Path

import policy_check as pc


class PolicyChecks(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.books = Path(tmp.name)
        self.agents = self.books / "roles"
        header = "# Operations v1.2\n## ToMeMyBots v1.2.3\n"
        model = "Codex GPT-6.3 Astra"
        other = "Claude Opus 5.6"
        table = header
        policy = header
        for role in pc.plan.ROLE_KEYS:
            primary, alt = (other, model) if role in ("design", "frontend") else (model, other)
            effort = "High" if role in ("architecture", "design", "review", "frontend") else "Medium"
            cols = [role, *primary.split(" ", 1), effort, *alt.split(" ", 1), effort]
            table += "| " + " | ".join(cols) + " |\n"
            policy += f"| {role} | {primary} | {alt} | {effort} |\n"
            folder = self.agents / role
            folder.mkdir(parents=True)
            (folder / "AGENTS.md").write_text(
                f"{pc.MANUAL} {pc.SHARED}\nDefault {primary} {effort}. Manual {alt} {effort}.\n")
        for f in (pc.MANUAL, pc.REPORT):
            (self.books / f).write_text(table)
        (self.books / pc.POLICY).write_text(policy)
        (self.books / pc.SHARED).write_text(header + f"[Manual]({pc.MANUAL})\n")

    def check(self):
        return pc.check(self.books, "1.2", "1.2.3", agents=self.agents)

    def test_valid_with_older_history_and_fenced_example(self):
        with (self.books / pc.REPORT).open("a") as out:
            out.write("\n~~~\n[example](gone.md)\n~~~\n## History\n")
            out.write("| design | Claude | Opus 5.5 | Medium | Codex | Astra | Medium |\n")
        self.assertEqual(self.check(), {"issues": [], "roles": 10, "agent_files": 10,
                                       "local_links_checked": 1, "unstaged_kit_links": 0})
        self.assertIsNone(pc.check(self.books, "1.2", "1.2.3")["agent_files"])

    def test_independent_drift(self):
        for file, old, new in [(pc.REPORT, "Opus 5.6", "Opus 5.5"),
                               (pc.MANUAL, "High", "Medium"),
                               (pc.POLICY, "design", "frontend"),
                               (pc.SHARED, "v1.2.3", "v1.2.4"),
                               (pc.MANUAL, "v1.2", "v1.1"),
                               ("roles/qa/AGENTS.md", "Opus 5.6", "Opus 5.5"),
                               ("roles/design/AGENTS.md", pc.SHARED, "old.md")]:
            with self.subTest(file=file, change=new):
                path = self.books / file
                text = path.read_text()
                path.write_text(text.replace(old, new, 1))
                self.assertTrue(self.check()["issues"])
                path.write_text(text)

    def test_links_and_stale_kit(self):
        with (self.books / pc.SHARED).open("a") as out:
            out.write("[missing](gone.md) [old](ToMeMyBots-v1.2.2/other.md) [out](../skip.md)\n")
        self.assertEqual(len(self.check()["issues"]), 2)

    def test_reject_ambiguous_and_escaping_roster(self):
        for name, folder in [("qa", "review"), ("review", "..")]:
            roster = {k: dict(name=k, folder=k) for k in pc.plan.ROLE_KEYS}
            roster["review"] = dict(name=name, folder=folder)
            with self.assertRaises(ValueError):
                pc.check(self.books, "1.2", "1.2.3", roster)

    def test_symlink_not_read(self):
        file = self.books / pc.SHARED
        file.unlink()
        file.symlink_to(self.books / pc.MANUAL)
        with self.assertRaises(ValueError):
            self.check()
