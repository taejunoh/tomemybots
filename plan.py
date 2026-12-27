"""Turn a role manifest and a supplied environment snapshot into one reviewable setup plan.

This reads two files and prints JSON. It writes no files, uses no network and changes no product.
Exit codes: 0 ready for user review, 2 invalid input, 3 blocked (the plan is still printed).
"""
import argparse
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

ROLE_KEYS = ("founder-interface", "product", "engineering", "architecture", "design",
             "frontend", "backend", "platform", "review", "qa")
FOUNDER = "founder-interface"
PRESETS = ("standard", "codex", "claude", "hybrid", "design-first", "custom")
ASTRA = ("codex", "gpt-6.3-astra")
OPUS = ("claude", "claude-opus-5-5")
OPUS_56 = ("claude", "claude-opus-5-6")
MANUAL_PRESETS = ("hybrid", "design-first")
VISUAL_ROLES = ("design", "frontend")
DESIGN_FIRST_GUIDANCE = {
    FOUNDER: "Route routine interface changes directly to Frontend. Involve Design only for unresolved "
             "visual decisions and QA only when independent verification is required.",
    "engineering": "Keep routine L1 interface work with Frontend alone. Reuse existing evidence and review limits.",
    "design": "Resolve only the open visual decision. Use the existing design system to specify typography, "
              "layout, responsive behavior and accessible states. Return the decision to Frontend.",
    "frontend": "Handle routine L1 interface changes independently. Reuse design tokens, inspect the rendered "
                "result at relevant widths and check keyboard access. Correct only observed issues in scope.",
}
IMPLEMENTERS = ("frontend", "backend", "platform")
KINDS = ("agent", "section", "channel")  # Also the order of the proposed actions.
POLICY = {
    "access": "workspace",
    "computer_use": False,
    "routines": False,
    "integrations": False,
    "additional_api_spend": 0,
    "automatic_paid_routing": False,
    "automatic_fallback": False,
}
READY, BLOCKED = "ready-for-user-review", "blocked"
EXIT_READY, EXIT_INVALID, EXIT_BLOCKED = 0, 2, 3


class Invalid(Exception):
    """The input does not follow the schema, so there is no plan."""


def require(condition, message):
    if not condition:
        raise Invalid(message)


# Validation

def read_json(path, label):
    def unique(pairs):
        result = dict(pairs)
        require(len(result) == len(pairs), f"{label} repeats a key")
        return result

    try:
        return json.loads(path.read_bytes().decode("utf-8"), object_pairs_hook=unique)
    except OSError:
        raise Invalid(f"{label} cannot be read") from None
    except (ValueError, RecursionError):
        raise Invalid(f"{label} is not valid JSON") from None


def check_fields(value, fields, label):
    require(isinstance(value, dict) and set(value) == set(fields), f"{label} must have exactly: {', '.join(fields)}")


def check_text(value, label, lines=False):
    """Hidden control and direction characters could make a reviewed plan misleading."""
    require(isinstance(value, str) and value.strip(), f"{label} must be non-empty text")
    require(all(part.isprintable() for part in (value.split("\n") if lines else [value])),
            f"{label} has unsupported characters")


def check_names(values, label, empty=False):
    require(isinstance(values, list) and (values or empty), f"{label} must be a list" + ("" if empty else " with entries"))
    for value in values:
        check_text(value, label)
    require(len(set(values)) == len(values), f"{label} repeats an entry")


def comparable(name):
    """Compare names without case, spacing and punctuation."""
    return re.sub(r"[\W_]+", " ", unicodedata.normalize("NFKC", name).casefold()).strip()


def check_entries(entries, fields, label):
    """Check what roles, sections and channels have in common."""
    require(isinstance(entries, list) and entries, f"{label} must be a list with entries")
    for entry in entries:
        check_fields(entry, fields, f"each entry in {label}")
        check_text(entry["key"], f"{label} key")
        check_text(entry["title"], f"{label} title")
        require(re.fullmatch(r"[a-z][a-z0-9-]*", entry["key"]), f"{label} key must use a-z, 0-9 and hyphens")
        require(comparable(entry["title"]), f"{label} title needs letters or digits")
        if "instructions" in fields:
            check_text(entry["instructions"], f"{label} instructions", lines=True)
    for values in ([entry["key"] for entry in entries], [comparable(entry["title"]) for entry in entries]):
        require(len(set(values)) == len(values), f"{label} repeats a key or title")


def check_manifest(manifest):
    check_fields(manifest, ("schema_version", "profile", "roles", "sections", "channels", "policy"), "manifest")
    require(type(manifest["schema_version"]) is int and manifest["schema_version"] == 1,
            "manifest schema_version must be 1")
    require(manifest["profile"] == "standard", "manifest profile must be standard")
    # Compared as JSON, because Python treats 0 and false as equal.
    require(canonical(manifest["policy"]) == canonical(POLICY), "manifest policy must keep the safe defaults")

    roles = manifest["roles"]
    check_entries(roles, ("key", "title", "capabilities", "instructions"), "roles")
    require({role["key"] for role in roles} == set(ROLE_KEYS), f"roles must be exactly: {', '.join(ROLE_KEYS)}")
    needs = {}
    for role in roles:
        check_names(role["capabilities"], f"{role['key']} capabilities")
        needs[role["key"]] = set(role["capabilities"])
    for capability, owner in (("review", "review"), ("verification", "qa")):
        require([key for key in needs if capability in needs[key]] == [owner],
                f"only the {owner} role may have the {capability} capability")
    require("coordination" in needs[FOUNDER] and "code" not in needs[FOUNDER],
            f"{FOUNDER} must coordinate and not implement")
    require(all("code" in needs[key] for key in IMPLEMENTERS), "implementation roles need the code capability")

    check_entries(manifest["sections"], ("key", "title", "members"), "sections")
    check_entries(manifest["channels"], ("key", "title", "lead", "members", "instructions"), "channels")
    for entry in manifest["sections"] + manifest["channels"]:
        check_names(entry["members"], f"{entry['key']} members")
        require(set(entry["members"]) <= set(ROLE_KEYS), f"{entry['key']} has an unknown member")
    placed = [key for section in manifest["sections"] for key in section["members"]]
    require(sorted(placed) == sorted(ROLE_KEYS), "each role must be in exactly one section")
    require(all(channel["lead"] in channel["members"] for channel in manifest["channels"]),
            "a channel lead must be a member")


def check_scenario(scenario):
    require(isinstance(scenario, dict), "scenario must be an object")
    fields = ["namespace", "objective", "routes", "inventory", "reuse_founder_interface"]
    preset = scenario.get("preset", "standard")
    require(preset in PRESETS, f"preset must be one of: {', '.join(PRESETS)}")
    if "preset" in scenario:
        fields.append("preset")
    if preset == "custom":
        fields.append("custom_routes")
    check_fields(scenario, fields, "scenario")
    if preset == "custom":
        check_fields(scenario["custom_routes"], ROLE_KEYS, "custom_routes")
        for role, selection in scenario["custom_routes"].items():
            check_fields(selection, ("provider", "model", "effort"), f"custom_routes.{role}")
            for field, value in selection.items():
                check_text(value, f"custom_routes.{role}.{field}")
    check_text(scenario["namespace"], "namespace")
    require(comparable(scenario["namespace"]), "namespace needs letters or digits")
    require(type(scenario["reuse_founder_interface"]) is bool, "reuse_founder_interface must be true or false")
    if scenario["objective"] is not None:
        check_text(scenario["objective"], "objective", lines=True)
    if scenario["routes"] is not None:
        require(isinstance(scenario["routes"], list), "routes must be null or a list")
        for route in scenario["routes"]:
            check_fields(route, ("provider", "model", "effort_options", "capabilities", "eligible",
                                 "no_additional_spend"), "each route")
            check_text(route["provider"], "route provider")
            check_text(route["model"], "route model")
            check_names(route["effort_options"], "route effort_options", empty=True)
            check_names(route["capabilities"], "route capabilities", empty=True)
            require(type(route["eligible"]) is bool and type(route["no_additional_spend"]) is bool,
                    "route eligible and no_additional_spend must be true or false")
        names = [route_name(route) for route in scenario["routes"]]
        require(len(set(names)) == len(names), "routes repeat a provider and model")
    if scenario["inventory"] is not None:
        require(isinstance(scenario["inventory"], list), "inventory must be null or a list")
        for item in scenario["inventory"]:
            check_fields(item, ("kind", "name"), "each inventory item")
            require(item["kind"] in KINDS, f"inventory kind must be one of: {', '.join(KINDS)}")
            check_text(item["name"], "inventory name")


# Planning

def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def digest(value):
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def route_name(route):
    return route["provider"], route["model"]


def choose_runtime(role, scenario):
    """Use only routes that alone cover the role and are confirmed eligible without extra spend."""
    matches = sorted((route for route in scenario["routes"] or []
                      if route["eligible"] and route["no_additional_spend"]
                      and set(role["capabilities"]) <= set(route["capabilities"])), key=route_name)
    if not matches:
        return None
    preset = scenario.get("preset", "standard")
    if preset != "standard":
        key = role["key"]
        backup = OPUS if preset == "hybrid" else None
        if preset == "design-first":
            primary, backup = (OPUS_56, ASTRA) if key in VISUAL_ROLES else (ASTRA, OPUS_56)
            effort = "high" if key in (*VISUAL_ROLES, "architecture", "review") else "medium"
        elif preset == "custom":
            choice = scenario["custom_routes"][key]
            primary, effort = route_name(choice), choice["effort"]
        else:
            primary = OPUS if preset == "claude" else ASTRA
            effort = "high" if key in ("architecture", "review") else "medium"

        # Each requested route must meet the entire role and effort on its own.
        available = {route_name(r) for r in matches if effort in r["effort_options"]}
        if primary not in available or (backup is not None and backup not in available):
            return None
        runtime = {"provider": primary[0], "model": primary[1], "effort": effort, "alternatives": []}
        if backup is not None:
            runtime["manual_backup"] = {"provider": backup[0], "model": backup[1], "effort": effort}
        return runtime

    return {
        "provider": matches[0]["provider"],
        "model": matches[0]["model"],
        "effort": "medium" if "medium" in matches[0]["effort_options"] else None,
        "alternatives": [{"provider": route["provider"], "model": route["model"]} for route in matches[1:]],
    }


def reuses(role, scenario):
    """A reused agent keeps its own route, so none is proposed for it."""
    return role["key"] == FOUNDER and scenario["reuse_founder_interface"]


def planned_name(namespace, entry):
    return f"{namespace} - {entry['title']}"


def find_questions(scenario):
    """At most three, and only about unknown facts. Extra spend stays at zero without asking."""
    questions = (
        ("routes", "Which AI subscriptions or providers can you use for this without extra cost?"),
        ("objective", "What do you want this organization to accomplish?"),
        ("inventory", "May the names of your existing agents, sections and channels be read, or can you list them?"),
    )
    return [{"about": field, "question": text} for field, text in questions if scenario[field] is None]


def find_blockers(manifest, scenario):
    blockers = []

    def block(code, resolution, items=()):
        blockers.append({"code": code, "resolution": resolution, "items": list(items)})

    if scenario["objective"] is None:
        block("objective_unknown", "The user states the objective.")
    if scenario["routes"] is None:
        block("routes_unknown", "Confirm which provider routes are eligible without extra spend.")
    else:
        uncovered = [role["key"] for role in manifest["roles"]
                     if not reuses(role, scenario) and not choose_runtime(role, scenario)]
        if uncovered:
            block("role_not_covered", "Confirm an eligible route without extra spend that has every capability "
                                      "of each listed role. Explicit presets require exact models and effort, "
                                      "including the manual backup for hybrid or design-first.", uncovered)
    if scenario["inventory"] is None:
        block("inventory_unknown", "Read or list the existing names before anything is created.")
    else:
        block_on_inventory(manifest, scenario, block)
    return blockers


def block_on_inventory(manifest, scenario, block):
    namespace = comparable(scenario["namespace"])
    planned = {(kind, comparable(planned_name(scenario["namespace"], entry)))
               for kind, entries in zip(KINDS, (manifest["roles"], manifest["sections"], manifest["channels"]))
               for entry in entries}
    existing = [{"kind": kind, "name": name}
                for kind, name in sorted({(item["kind"], item["name"]) for item in scenario["inventory"]})]
    collisions = [item for item in existing if (item["kind"], comparable(item["name"])) in planned]
    related = [item for item in existing if item not in collisions
               and f"{comparable(item['name'])} ".startswith(f"{namespace} ")]
    if collisions:
        block("name_collision", "The user resolves each existing resource or chooses another namespace. "
                                "Nothing is adopted, renamed or replaced.", collisions)
    if related:
        block("namespace_in_use", "The user chooses another namespace or explains these resources.", related)

    if scenario["reuse_founder_interface"]:
        founder = next(role for role in manifest["roles"] if role["key"] == FOUNDER)
        names = {comparable(founder["title"]), comparable(planned_name(scenario["namespace"], founder))}
        agents = [item for item in existing if item["kind"] == "agent"]
        matches = [item for item in agents if comparable(item["name"]) in names]
        if agents:
            block("founder_identity_unconfirmed", "The user confirms the exact agent in the product. "
                                                  "A matching name does not prove identity.", matches)
        else:
            block("founder_agent_missing", "Reuse was requested, but the inventory has no agent. "
                                           "Correct the inventory or plan a new founder interface.")


def build_actions(manifest, scenario, state):
    actions = []

    def add(operation, kind, entry, approval, manual, verify, **details):
        reuse = operation == "propose-reuse"
        actions.append({
            "step": len(actions) + 1,
            "state": state,
            "operation": operation,
            "kind": kind,
            "key": entry["key"],
            "name": None if reuse else planned_name(scenario["namespace"], entry),
            **details,
            "approval": approval,
            "manual_fallback": manual,
            "verify": verify,
        })

    for role in manifest["roles"]:
        details = {
            "instructions": role["instructions"],
            "required_capabilities": role["capabilities"],
            "settings": {name: manifest["policy"][name] for name in ("access", "computer_use")},
        }
        if scenario.get("preset") == "design-first" and role["key"] in DESIGN_FIRST_GUIDANCE:
            details["instructions"] += " " + DESIGN_FIRST_GUIDANCE[role["key"]]
        if reuses(role, scenario):
            add("propose-reuse", "agent", role,
                "The user identifies the exact existing agent and approves each change to it.",
                "The user compares these instructions with that agent's own and adds only what they choose.",
                ["confirmed identity", "its current model covers the required capabilities",
                 "existing instructions, memories, work and permissions are preserved"],
                runtime=None, **details)
            continue
        checks = ["name", "instructions", "provider and model", "effort", "workspace access", "Computer Use off"]
        if scenario.get("preset") in MANUAL_PRESETS:
            checks.append("manual backup provider, model and effort, automatic fallback off")
        if scenario.get("preset") == "design-first":
            checks.append("Max and Persistent off, subscription capacity confirmed for both routes")
        add("create", "agent", role,
            "The user approves this agent in a conversation they started, and any card the product shows. "
            "Creating an agent can start a first model turn, so check that first.",
            "Create the agent in the app with this name, instructions, provider, model and settings.",
            checks,
            runtime=choose_runtime(role, scenario), **details)
    for section in manifest["sections"]:
        add("create", "section", section,
            "The user approves this section and its members.",
            "Create the section in the app and place the agents with these role keys in it.",
            ["name", "members"], members=section["members"])
    for channel in manifest["channels"]:
        add("create", "channel", channel,
            "The user approves the channel, members and lead in a supported human-origin context.",
            "Create the channel in the app with these members, lead, instructions and isolated memories.",
            ["name", "members", "lead", "instructions", "isolated channel memories"],
            members=channel["members"], lead=channel["lead"], instructions=channel["instructions"], isolated=True)
    return actions


def build_plan(manifest, scenario):
    """Return the plan for valid input. The same facts in another order give the same plan."""
    check_manifest(manifest)
    check_scenario(scenario)
    blockers = find_blockers(manifest, scenario)
    preset = scenario.get("preset", "standard")
    route_note = ("The first matching route by provider and model name is proposed. This is not a quality ranking."
                  if preset == "standard" else "Explicit model and effort requirements must match eligible routes.")
    if preset in MANUAL_PRESETS:
        route_note += (" A manual backup is a proposal only. Check approval, scope, capacity and data boundaries "
                       "before switching. Replace only the required step and restore the primary afterward.")
    return {
        "plan_version": 1,
        "preset": preset,
        "status": BLOCKED if blockers else READY,
        "installation_authorized": False,
        "manifest": {"profile": manifest["profile"], "schema_version": manifest["schema_version"],
                     "sha256": digest(manifest)},
        "namespace": scenario["namespace"],
        "objective": scenario["objective"],
        "questions": find_questions(scenario),
        "blockers": blockers,
        "policy": manifest["policy"],
        "notes": [
            "Routes and inventory come from the supplied scenario. This tool did not verify them.",
            route_note,
            "Roles stay separate agents when they share a provider. When required, review and QA must be independent of implementation and each other.",
            "An effort of null means that the user decides it.",
        ],
        "actions": build_actions(manifest, scenario, "blocked" if blockers else "awaiting-user-approval"),
    }


def main(arguments=None):
    parser = argparse.ArgumentParser(description="Print a reviewable setup plan. Nothing is installed or written.")
    parser.add_argument("manifest", type=Path)
    parser.add_argument("scenario", type=Path)
    options = parser.parse_args(arguments)
    try:
        plan = build_plan(read_json(options.manifest, "manifest"), read_json(options.scenario, "scenario"))
    except Invalid as error:
        print(f"error: {error}", file=sys.stderr)
        return EXIT_INVALID
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(plan, indent=2, ensure_ascii=False))
    return EXIT_READY if plan["status"] == READY else EXIT_BLOCKED


if __name__ == "__main__":
    sys.exit(main())
