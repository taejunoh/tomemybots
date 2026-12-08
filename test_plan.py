"""Offline planner checks. Providers, models and names are fictional."""
import ast
import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import plan
from plan import Invalid, build_plan

HERE = Path(__file__).resolve().parent
MANIFEST = json.loads((HERE / "standard.json").read_text(encoding="utf-8"))
EVERYTHING = sorted({name for role in MANIFEST["roles"] for name in role["capabilities"]})


def route(provider="sample-provider", model="sample-model", **change):
    return {"provider": provider, "model": model, "effort_options": ["low", "medium"], "capabilities": EVERYTHING,
            "eligible": True, "no_additional_spend": True, **change}


def scenario(**change):
    return {"namespace": "Sample Org", "objective": "Ship one synthetic change.", "routes": [route()],
            "inventory": [], "reuse_founder_interface": False, **change}


def result(**change):
    return build_plan(MANIFEST, scenario(**change))


def codes(output):
    return [blocker["code"] for blocker in output["blockers"]]


def agents(output):
    return {action["key"]: action for action in output["actions"] if action["kind"] == "agent"}


class RouteTests(unittest.TestCase):
    def test_one_provider_can_cover_all_ten_separate_roles(self):
        output = result()
        self.assertEqual((output["status"], output["blockers"], output["questions"]), ("ready-for-user-review", [], []))
        self.assertEqual(len(agents(output)), 10)
        self.assertEqual(len({action["name"] for action in agents(output).values()}), 10)
        for action in agents(output).values():
            self.assertEqual(action["runtime"], {"provider": "sample-provider", "model": "sample-model",
                                                 "effort": "medium", "alternatives": []})

    def test_effort_is_left_open_when_medium_is_not_listed(self):
        for options in ([], ["low", "high"], ["Medium"]):
            runtime = agents(result(routes=[route(effort_options=options)]))["qa"]["runtime"]
            self.assertIsNone(runtime["effort"])

    def test_unusable_routes_are_never_selected(self):
        usable = route("z-provider")
        for change in ({"eligible": False}, {"no_additional_spend": False},
                       {"capabilities": [name for name in EVERYTHING if name != "review"]}):
            with self.subTest(change=change):
                output = result(routes=[route("a-provider", **change), usable])
                review = agents(output)["review"]["runtime"]
                self.assertEqual((review["provider"], review["alternatives"]), ("z-provider", []))
                alone = result(routes=[route("a-provider", **change)])
                self.assertEqual((alone["status"], codes(alone)), ("blocked", ["role_not_covered"]))
                self.assertIn("review", alone["blockers"][0]["items"])
                self.assertIsNone(agents(alone)["review"]["runtime"])
                self.assertEqual(alone["questions"], [])

    def test_capabilities_are_not_combined_across_routes(self):
        output = result(routes=[route("a", capabilities=["code"]), route("b", capabilities=["review"])])
        self.assertIn("review", output["blockers"][0]["items"])
        self.assertNotIn("backend", output["blockers"][0]["items"])

    def test_input_order_does_not_matter(self):
        routes = [route("b"), route("a", "two"), route("a", "one")]
        inventory = [{"kind": "agent", "name": "Sample Org - Backend Engineer"}, {"kind": "channel", "name": "Sample Org"}]
        first = result(routes=routes, inventory=inventory)
        self.assertEqual(first, result(routes=routes[::-1], inventory=inventory[::-1]))
        chosen = agents(first)["qa"]["runtime"]
        self.assertEqual((chosen["provider"], chosen["model"], len(chosen["alternatives"])), ("a", "one", 2))


class UnknownTests(unittest.TestCase):
    def test_each_unknown_blocks_and_asks_once(self):
        for field, code in (("routes", "routes_unknown"), ("objective", "objective_unknown"),
                            ("inventory", "inventory_unknown")):
            with self.subTest(field):
                output = result(**{field: None})
                self.assertEqual((output["status"], codes(output)), ("blocked", [code]))
                self.assertEqual([question["about"] for question in output["questions"]], [field])

    def test_never_more_than_three_questions_and_none_about_budget(self):
        output = result(routes=None, objective=None, inventory=None, reuse_founder_interface=True)
        self.assertEqual([question["about"] for question in output["questions"]], ["routes", "objective", "inventory"])
        self.assertEqual(output["policy"]["additional_api_spend"], 0)

    def test_known_empty_routes_are_not_unknown(self):
        output = result(routes=[])
        self.assertEqual((codes(output), output["questions"]), (["role_not_covered"], []))
        self.assertEqual(len(output["blockers"][0]["items"]), 10)


class CollisionTests(unittest.TestCase):
    def test_planned_names_collide_despite_case_and_punctuation(self):
        for kind, name in (("agent", "Sample Org - Backend Engineer"), ("agent", "  sample org · BACKEND  engineer"),
                           ("section", "Sample Org - Operations"), ("channel", "sample_org-delivery")):
            with self.subTest(name):
                output = result(inventory=[{"kind": kind, "name": name}])
                self.assertEqual((output["status"], codes(output)), ("blocked", ["name_collision"]))
                self.assertEqual(output["blockers"][0]["items"], [{"kind": kind, "name": name}])
                self.assertEqual(output["questions"], [])

    def test_other_resources_in_the_namespace_also_block(self):
        for item in ({"kind": "agent", "name": "Sample Org"}, {"kind": "agent", "name": "Sample Org helper"},
                     {"kind": "channel", "name": "Sample Org - Backend Engineer"}):
            with self.subTest(item=item):
                self.assertEqual(codes(result(inventory=[item])), ["namespace_in_use"])

    def test_unrelated_resources_are_left_out_of_the_plan(self):
        output = result(inventory=[{"kind": "agent", "name": "Backend Engineer"}, {"kind": "agent", "name": "Sample Organic"}])
        self.assertEqual(output["status"], "ready-for-user-review")
        self.assertNotIn("Organic", json.dumps(output))


class FounderReuseTests(unittest.TestCase):
    OTHER = {"kind": "agent", "name": "Existing Helper"}

    def test_reuse_is_only_proposed(self):
        output = result(inventory=[self.OTHER], reuse_founder_interface=True)
        founder = agents(output)["founder-interface"]
        self.assertEqual((output["status"], codes(output)), ("blocked", ["founder_identity_unconfirmed"]))
        self.assertEqual((founder["operation"], founder["name"], founder["runtime"]), ("propose-reuse", None, None))
        self.assertIn("exact existing agent", founder["approval"])
        self.assertNotIn("Existing Helper", json.dumps(output))
        self.assertEqual(sum(action["operation"] == "create" for action in agents(output).values()), 9)

    def test_reused_agent_keeps_its_own_route(self):
        routes = [route(capabilities=[name for name in EVERYTHING if name != "coordination"]),
                  route("other", capabilities=["coordination", "code"])]
        routes[1]["eligible"] = False
        for reuse, missing in ((False, ["founder-interface", "engineering"]), (True, ["engineering"])):
            output = result(routes=routes, inventory=[self.OTHER], reuse_founder_interface=reuse)
            self.assertEqual(output["blockers"][0]["items"], missing)

    def test_matching_name_needs_identity_confirmation(self):
        for name, expected in (("Founder Interface", ["founder_identity_unconfirmed"]),
                               ("Sample Org - Founder Interface", ["name_collision", "founder_identity_unconfirmed"])):
            with self.subTest(name):
                output = result(inventory=[{"kind": "agent", "name": name}], reuse_founder_interface=True)
                self.assertEqual((output["status"], codes(output)), ("blocked", expected))
                self.assertEqual(agents(output)["founder-interface"]["operation"], "propose-reuse")

    def test_reuse_does_not_hide_other_collisions(self):
        output = result(inventory=[{"kind": "agent", "name": "Founder Interface"},
                                   {"kind": "agent", "name": "Sample Org - Independent QA"}], reuse_founder_interface=True)
        self.assertEqual(codes(output), ["name_collision", "founder_identity_unconfirmed"])
        self.assertEqual(output["blockers"][0]["items"][0]["name"], "Sample Org - Independent QA")

    def test_matching_name_without_request_is_a_plain_collision(self):
        output = result(inventory=[{"kind": "agent", "name": "Sample Org - Founder Interface"}])
        self.assertEqual(codes(output), ["name_collision"])
        self.assertEqual(agents(output)["founder-interface"]["operation"], "create")

    def test_reuse_without_any_agent_is_blocked(self):
        output = result(inventory=[{"kind": "channel", "name": "Other"}], reuse_founder_interface=True)
        self.assertEqual(codes(output), ["founder_agent_missing"])


class AuthorityTests(unittest.TestCase):
    def test_plan_never_authorizes_installation(self):
        for output in (result(), result(routes=None)):
            self.assertIs(output["installation_authorized"], False)
            self.assertEqual(output["policy"], MANIFEST["policy"])
            state = "awaiting-user-approval" if output["status"] == "ready-for-user-review" else "blocked"
            for action in output["actions"]:
                self.assertEqual(action["state"], state)
                self.assertTrue(action["approval"] and action["manual_fallback"] and action["verify"])

    def test_actions_repeat_the_manifest_definitions(self):
        output = result()
        for role in MANIFEST["roles"]:
            action = agents(output)[role["key"]]
            self.assertEqual((action["name"], action["instructions"]),
                             (f"Sample Org - {role['title']}", role["instructions"]))
            self.assertEqual(action["settings"], {"access": "workspace", "computer_use": False})
        for kind, entries in (("section", MANIFEST["sections"]), ("channel", MANIFEST["channels"])):
            actions = [action for action in output["actions"] if action["kind"] == kind]
            self.assertEqual([(a["key"], a["members"], a.get("lead"), a.get("instructions")) for a in actions],
                             [(e["key"], e["members"], e.get("lead"), e.get("instructions")) for e in entries])
            if kind == "channel":
                for action in actions:
                    self.assertIs(action["isolated"], True)
                    self.assertIn("human-origin", action["approval"])
                    self.assertIn("isolated channel memories", action["verify"])

    def test_manifest_cannot_widen_authority_or_merge_roles(self):
        def role(key, /, **change):
            def edit(manifest):
                next(entry for entry in manifest["roles"] if entry["key"] == key).update(change)
            return edit

        edits = {
            "version": lambda m: m.update(schema_version=2),
            "version as true": lambda m: m.update(schema_version=True),
            "profile": lambda m: m.update(profile="lean"),
            "extra field": lambda m: m.update(command="echo"),
            "full access": lambda m: m["policy"].update(access="full"),
            "spend": lambda m: m["policy"].update(additional_api_spend=1),
            "spend as false": lambda m: m["policy"].update(additional_api_spend=False),
            "computer use": lambda m: m["policy"].update(computer_use=True),
            "computer use as zero": lambda m: m["policy"].update(computer_use=0),
            "fallback": lambda m: m["policy"].update(automatic_fallback=True),
            "missing policy": lambda m: m["policy"].pop("routines"),
            "nine roles": lambda m: m["roles"].pop(),
            "duplicate role": lambda m: m["roles"].append(m["roles"][0]),
            "renamed key": role("qa", key="tester"),
            "same title": role("qa", title="independent REVIEWER"),
            "model default": role("qa", model="sample"),
            "no capabilities": role("qa", capabilities=[]),
            "builder verifies": role("backend", capabilities=["code", "verification"]),
            "builder reviews": role("frontend", capabilities=["code", "review"]),
            "review without review": role("review", capabilities=["code"]),
            "reviewer also QA": role("review", capabilities=["code", "review", "verification"]),
            "founder codes": role("founder-interface", capabilities=["coordination", "code"]),
            "role in two sections": lambda m: m["sections"][0]["members"].append("qa"),
            "role in no section": lambda m: m["sections"][1]["members"].pop(),
            "unknown member": lambda m: m["channels"][0]["members"].append("someone"),
            "member twice": lambda m: m["channels"][0]["members"].append("product"),
            "lead is not a member": lambda m: m["channels"][0].update(lead="qa"),
            "lead is a list": lambda m: m["channels"][0].update(lead=["qa"]),
            "same channel title": lambda m: m["channels"][0].update(title="DELIVERY"),
        }
        for label, edit in edits.items():
            with self.subTest(label), self.assertRaises(Invalid):
                manifest = copy.deepcopy(MANIFEST)
                edit(manifest)
                build_plan(manifest, scenario())

    def test_invalid_scenarios_are_refused(self):
        changes = {
            "account id": {"account_id": "x"}, "blank namespace": {"namespace": " "},
            "punctuation namespace": {"namespace": "--"}, "namespace with a line break": {"namespace": "A\nB"},
            "empty objective": {"objective": ""}, "reuse as text": {"reuse_founder_interface": "true"},
            "routes as object": {"routes": {}}, "route twice": {"routes": [route(), route(eligible=False)]},
            "eligible as text": {"routes": [route(eligible="yes")]}, "eligible unknown": {"routes": [route(eligible=None)]},
            "spend as number": {"routes": [route(no_additional_spend=1)]},
            "route with account": {"routes": [route(account="x")]},
            "capabilities as text": {"routes": [route(capabilities="code")]},
            "unknown kind": {"inventory": [{"kind": "routine", "name": "x"}]},
            "kind as list": {"inventory": [{"kind": ["agent"], "name": "x"}]},
            "inventory id": {"inventory": [{"kind": "agent", "name": "x", "id": "1"}]},
        }
        for label, change in changes.items():
            with self.subTest(label), self.assertRaises(Invalid):
                result(**change)
        with self.assertRaises(Invalid):
            build_plan(MANIFEST, {"namespace": "x"})


class CommandTests(unittest.TestCase):
    def run_plan(self, *arguments, cwd=HERE):
        return subprocess.run([sys.executable, "-B", str(HERE / "plan.py"), *map(str, arguments)],
                              cwd=cwd, capture_output=True, timeout=30)

    def test_output_is_repeatable_and_nothing_is_written(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "standard.json").write_text(json.dumps(MANIFEST), encoding="utf-8")
            cases = {"ready": (scenario(namespace="Beispiel Büro"), 0), "blocked": (scenario(routes=None), 3)}
            for name, (content, _) in cases.items():
                (root / f"{name}.json").write_text(json.dumps(content), encoding="utf-8")

            def files():
                return {path.name: (path.stat().st_mtime_ns, path.read_bytes()) for path in root.iterdir()}

            before = files()
            for name, (_, code) in cases.items():
                first, second = (self.run_plan("standard.json", f"{name}.json", cwd=root) for _ in range(2))
                self.assertEqual((first.returncode, first.stderr, first.stdout), (code, b"", second.stdout))
                self.assertNotIn(directory, first.stdout.decode("utf-8"))
            self.assertEqual(files(), before)

    def test_bad_files_give_one_line_and_no_plan(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "scenario.json"
            good = json.dumps(scenario())
            for content in (b"", b"{", b"\xff", b"[]", b"[" * 100000,
                            good.replace("{", '{"namespace": "Other", ', 1).encode()):
                path.write_bytes(content)
                done = self.run_plan(HERE / "standard.json", path)
                self.assertEqual((done.returncode, done.stdout), (2, b""))
                self.assertRegex(done.stderr.decode(), r"\Aerror: [^\n]+\n\Z")
            path.unlink()
            self.assertEqual(self.run_plan(HERE / "standard.json", path).returncode, 2)

    def test_module_only_reads_and_prints(self):
        tree = ast.parse((HERE / "plan.py").read_text(encoding="utf-8"))
        imported = {name.name for node in ast.walk(tree) if isinstance(node, ast.Import) for name in node.names}
        imported |= {node.module for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)}
        self.assertLessEqual(imported, {"argparse", "hashlib", "json", "pathlib", "re", "sys", "unicodedata"})
        called = {node.attr for node in ast.walk(tree) if isinstance(node, ast.Attribute)}
        self.assertFalse(called & {"write_text", "write_bytes", "open", "mkdir", "unlink", "rename", "touch"})


if __name__ == "__main__":
    unittest.main()
