"""Offline planner checks. All supplied eligibility, capability and cost data are synthetic."""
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


class HandoffPolicyTests(unittest.TestCase):
    """Check the instructions delivered by setup. Runtime behavior needs host tests."""

    def owner_materials(self):
        planned = agents(result())
        for owner, skill in (("founder-interface", "founder-routing"),
                             ("engineering", "engineering-delivery")):
            yield owner, planned[owner]["instructions"]
            yield skill, (HERE / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")

    def test_interrupt_requires_an_isolated_target_and_effect_check(self):
        for name, text in self.owner_materials():
            with self.subTest(name=name):
                self.assertIn("interrupt_agent only for your sole outstanding assignment", text)
                self.assertIn("other assignments exist or the queue is unclear, do not interrupt", text)
                self.assertIn("Even on error, inspect cancelledMessages, interruptedTurnId", text)

    def test_question_or_stop_does_not_accept_a_result(self):
        for name, text in self.owner_materials():
            with self.subTest(name=name):
                self.assertIn("question leaves the result pending", text)
                self.assertIn("original receipt and revision", text)
                self.assertIn("Never restart a cancelled request", text)

    def test_owner_can_find_the_audit_or_fall_back_without_installing(self):
        for name, text in self.owner_materials():
            with self.subTest(name=name):
                self.assertIn("kit path and hashes", text)
                self.assertIn("run_audit.py", text)
                self.assertIn("count manually and mark incomplete totals unknown", text)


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


def example(name):
    return json.loads((HERE / "scenarios" / f"{name}.json").read_text(encoding="utf-8"))


class PresetTests(unittest.TestCase):
    def test_omitted_preset_means_standard(self):
        self.assertEqual(result(), result(preset="standard"))
        self.assertEqual(result()["preset"], "standard")

    def test_named_presets_select_exact_models_and_effort(self):
        routes = example("hybrid")["routes"] + [route("aaa")]
        for preset in ("codex", "claude", "hybrid"):
            with self.subTest(preset):
                output = result(preset=preset, routes=routes)
                self.assertEqual(output, result(preset=preset, routes=routes[::-1]))
                self.assertEqual(output["preset"], preset)
                self.assertEqual(output["status"], "ready-for-user-review")
                self.assertFalse(output["policy"]["automatic_fallback"])
                self.assertFalse(output["installation_authorized"])
                self.assertEqual(len(agents(output)), 10)
                for key, action in agents(output).items():
                    effort = "high" if key in {"architecture", "review"} else "medium"
                    codex = {"provider": "codex", "model": "gpt-6.3-astra", "effort": effort}
                    claude = {"provider": "claude", "model": "claude-opus-5-5", "effort": effort}
                    expected = {**(claude if preset == "claude" else codex), "alternatives": []}
                    if preset == "hybrid":
                        expected["manual_backup"] = claude
                    self.assertEqual(action["runtime"], expected)

    def test_design_first_routes_and_scoped_guidance(self):
        data = example("design-first")
        output = build_plan(MANIFEST, data)
        self.assertEqual(output["status"], "ready-for-user-review")
        self.assertFalse(output["installation_authorized"])
        self.assertFalse(output["policy"]["automatic_fallback"])
        data["routes"].reverse()
        self.assertEqual(output, build_plan(MANIFEST, data))
        baseline = agents(result())
        self.assertEqual(len(agents(output)), 10)
        for key, action in agents(output).items():
            visual = key in {"design", "frontend"}
            effort = "high" if visual or key in {"architecture", "review"} else "medium"
            codex = {"provider": "codex", "model": "gpt-6.3-astra", "effort": effort}
            opus = {"provider": "claude", "model": "claude-opus-5-6", "effort": effort}
            self.assertEqual(action["runtime"], {**(opus if visual else codex), "alternatives": [],
                                                 "manual_backup": codex if visual else opus})
            self.assertEqual(action["settings"], baseline[key]["settings"])
            self.assertEqual(action["instructions"] != baseline[key]["instructions"],
                             visual or key in {"founder-interface", "engineering"})

    def test_design_first_rejects_unavailable_primary_or_backup(self):
        for index in (0, 1):
            for change in (None, {"eligible": False}, {"no_additional_spend": False},
                           {"model": "claude-opus-5-5"}, {"capabilities": ["analysis"]},
                           {"effort_options": ["medium"]}, {"effort_options": ["high"]}):
                with self.subTest(index=index, change=change):
                    data = example("design-first")
                    if change is None:
                        data["routes"].pop(index)
                    else:
                        data["routes"][index].update(change)
                    output = build_plan(MANIFEST, data)
                    self.assertEqual(codes(output), ["role_not_covered"])
                    self.assertTrue(all(a["state"] == "blocked" for a in output["actions"]))
                    if change and change.get("effort_options") == ["medium"]:
                        self.assertEqual(set(output["blockers"][0]["items"]),
                                         {"architecture", "design", "frontend", "review"})

    def test_hybrid_requires_both_routes_without_substitution(self):
        for index in (0, 1):
            for change in ({"eligible": False}, {"no_additional_spend": False},
                           {"provider": "wrong-provider"}, {"model": "wrong-model"},
                           {"capabilities": ["analysis"]}):
                with self.subTest(index=index, change=change):
                    routes = example("hybrid")["routes"]
                    routes[index].update(change)
                    output = result(preset="hybrid", routes=routes + [route("aaa")])
                    self.assertEqual(codes(output), ["role_not_covered"])
                    self.assertIsNone(agents(output)["review"]["runtime"])
                    self.assertTrue(all(a["state"] == "blocked" for a in output["actions"]))

    def test_unsupported_effort_blocks_only_affected_roles(self):
        for preset in ("codex", "claude", "hybrid"):
            for entry in example(preset)["routes"]:
                with self.subTest(preset=preset, provider=entry["provider"]):
                    data = example(preset)
                    for candidate in data["routes"]:
                        if candidate["provider"] == entry["provider"]:
                            candidate["effort_options"] = ["medium"]
                    output = build_plan(MANIFEST, data)
                    self.assertEqual(codes(output), ["role_not_covered"])
                    self.assertEqual(output["blockers"][0]["items"], ["architecture", "review"])
                    self.assertIsNotNone(agents(output)["qa"]["runtime"])

    def test_custom_uses_the_exact_role_choices(self):
        data = example("custom")
        before = copy.deepcopy(data)
        output = build_plan(MANIFEST, data)
        self.assertEqual(data, before)
        self.assertEqual(output["status"], "ready-for-user-review")
        for key, role in agents(output).items():
            self.assertEqual(role["runtime"], {**data["custom_routes"][key], "alternatives": []})
        data["routes"].reverse()
        self.assertEqual(output, build_plan(MANIFEST, data))

    def test_custom_never_substitutes_an_unrequested_route(self):
        for change in ({"eligible": False}, {"no_additional_spend": False}, {"effort_options": []},
                       {"capabilities": ["code"]}, {"model": "different"}):
            with self.subTest(change=change):
                data = example("custom")
                data["routes"][1].update(change)
                output = build_plan(MANIFEST, data)
                self.assertEqual(codes(output), ["role_not_covered"])
                self.assertEqual(output["blockers"][0]["items"], ["review", "qa"])
                self.assertIsNone(agents(output)["qa"]["runtime"])

    def test_preset_input_is_strict(self):
        custom = example("custom")["custom_routes"]
        for preset in ("unknown", "Hybrid", [], None, True, "custom"):
            with self.subTest(preset=preset), self.assertRaises(Invalid):
                result(preset=preset)
        with self.assertRaises(Invalid):
            result(preset="standard", custom_routes=custom)
        for overrides in (None, [], {}, {**custom, "extra": custom["qa"]},
                          {k: v for k, v in custom.items() if k != "review"},
                          {**custom, "qa": {"model": "x"}},
                          {**custom, "qa": {**custom["qa"], "account_id": "secret"}},
                          {**custom, "qa": {**custom["qa"], "effort": False}}):
            with self.subTest(overrides=overrides), self.assertRaises(Invalid):
                result(preset="custom", custom_routes=overrides)

    def test_presets_respect_unknown_routes_and_existing_identity(self):
        for preset in ("codex", "claude", "hybrid", "design-first", "custom"):
            with self.subTest(preset=preset):
                data = example(preset)
                output = build_plan(MANIFEST, {**data, "routes": None})
                self.assertEqual(codes(output), ["routes_unknown"])
                self.assertEqual([q["about"] for q in output["questions"]], ["routes"])
                data.update(reuse_founder_interface=True, inventory=[{"kind": "agent", "name": "Existing"}])
                output = build_plan(MANIFEST, data)
                self.assertEqual(codes(output), ["founder_identity_unconfirmed"])
                self.assertIsNone(agents(output)["founder-interface"]["runtime"])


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

    def test_updated_handoff_instructions_change_only_text_and_manifest_digest(self):
        manifest = copy.deepcopy(MANIFEST)
        expected = build_plan(MANIFEST, example("hybrid"))
        updates = {}
        for kind, entries, keys in (("agent", manifest["roles"], {"founder-interface", "engineering", "qa"}),
                                    ("channel", manifest["channels"], {"delivery"})):
            for entry in entries:
                if entry["key"] in keys:
                    entry["instructions"] += f"\nCheckpoint for {entry['key']}."
                    updates[kind, entry["key"]] = entry["instructions"]
        self.assertEqual(len(updates), 4)
        for action in expected["actions"]:
            identity = action["kind"], action["key"]
            if identity in updates:
                action["instructions"] = updates.pop(identity)
        self.assertFalse(updates)
        actual = build_plan(manifest, example("hybrid"))
        self.assertNotEqual(actual["manifest"].pop("sha256"), expected["manifest"].pop("sha256"))
        self.assertEqual(actual, expected)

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

    def test_packaged_examples(self):
        for name in ("single-provider", "codex", "claude", "hybrid", "design-first", "custom", "collision", "unknown"):
            with self.subTest(name=name):
                done = self.run_plan(HERE / "standard.json", HERE / "scenarios" / f"{name}.json")
                self.assertEqual(done.returncode, 3 if name in ("collision", "unknown") else 0, done.stderr)
                self.assertEqual(json.loads(done.stdout), build_plan(MANIFEST, example(name)))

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
