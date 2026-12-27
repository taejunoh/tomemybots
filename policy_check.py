"""Compare current operating documents with the Design First plan, offline."""
import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

import plan

HERE = Path(__file__).resolve().parent
REPORT, MANUAL = "OpenBot-Team-Report.ko.md", "OpenBot-Team-Playbook.ko.md"
SHARED, POLICY = "OPERATING_WORKFLOWS.md", "MODEL_AND_EFFORT_POLICY.md"
LABELS = {plan.ASTRA: ("Codex", "GPT-6.3 Astra"), plan.OPUS_56: ("Claude", "Opus 5.6")}


def routes():
    proposal = plan.build_plan(plan.read_json(HERE / "standard.json", "manifest"),
                               plan.read_json(HERE / "scenarios/design-first.json", "scenario"))
    if proposal["status"] != plan.READY or proposal["preset"] != "design-first":
        raise ValueError

    def display(route):
        return (*LABELS[route["provider"], route["model"]], route["effort"].title())

    return {a["key"]: (display(a["runtime"]), display(a["runtime"]["manual_backup"]))
            for a in proposal["actions"] if a["kind"] == "agent"}


def read(root, name):
    file = root / name
    if file.resolve() != file or not file.is_file():
        raise ValueError
    return file.read_text(encoding="utf-8")


def current(text):
    """Omit historical appendices and examples inside Markdown fences."""
    fence = None
    for line in text.splitlines():
        line = line.strip()
        if line.startswith(("```", "~~~")):
            fence = None if fence == line[:3] else fence or line[:3]
        elif not fence:
            if re.match(r"^#{1,6} (?:History|Historical|Archive|이전 버전|변경 이력)(?:\s|$)", line, re.I):
                break
            yield line


def check(books, policy_version, kit_version, roster=None, agents=None):
    target = routes()
    if roster is None:
        roster = {role: {"name": role, "folder": role} for role in target}
    if not isinstance(roster, dict) or roster.keys() != target.keys():
        raise ValueError
    for entry in roster.values():
        if not isinstance(entry, dict) or set(entry) != {"name", "folder"}:
            raise ValueError
        name, folder = entry["name"], entry["folder"]
        if (not isinstance(name, str) or not name.strip() or name != name.strip() or
                any(c in name for c in ",|\r\n") or not isinstance(folder, str) or
                Path(folder).name != folder or folder in ("", "..")):
            raise ValueError
    if any(len({v[k].casefold() for v in roster.values()}) != len(target) for k in ("name", "folder")):
        raise ValueError
    if not re.fullmatch(r"\d+\.\d+", policy_version) or not re.fullmatch(r"\d+\.\d+\.\d+", kit_version):
        raise ValueError
    issues = []
    skipped = 0
    checked = 0
    books = books.resolve()
    for filename in (REPORT, MANUAL, SHARED, POLICY):
        lines = list(current(read(books, filename)))
        text = "\n".join(lines)
        header = re.search(r"\bv(\d+\.\d+)(?![\d.])", text)
        if not header or header[1] != policy_version:
            issues.append(filename + ": policy version")
        if filename != POLICY:
            kit = re.search(r"ToMeMyBots v(\d+\.\d+\.\d+)\b", text)
            if not kit or kit[1] != kit_version:
                issues.append(filename + ": kit version")
        for n, line in enumerate(lines, 1):
            for raw in re.findall(r"\]\(([^)]+)\)", line):
                ref = unquote(raw.split("#")[0].strip("<>"))
                if not ref or ref.startswith("/") or re.match(r"\w+:", ref) or ".." in Path(ref).parts:
                    continue
                prefix = re.match(r"ToMeMyBots-v([^/]+)/", ref)
                if prefix and prefix[1] != kit_version:
                    issues.append(f"{filename}: stale kit link {n}")
                if prefix and not (books / ref.split("/")[0]).exists():
                    skipped += 1
                    continue
                path = books / ref
                if path.resolve() != path or not path.is_file():
                    issues.append(f"{filename}: missing local link {n}")
                checked += 1
        if filename == SHARED:
            if MANUAL not in text:
                issues.append(filename + ": missing manual reference")
            continue
        rows = [[cell.strip() for cell in line[1:-1].split("|")]
                for line in lines if line.startswith("|") and line.endswith("|")]
        for role, (primary, alternate) in target.items():
            name = roster[role]["name"]
            if filename == POLICY:
                matches = [r[1:] for r in rows if len(r) == 4 and name in map(str.strip, r[0].split(","))]
                expected = [" ".join(primary[:2]), " ".join(alternate[:2]), primary[2]]
            else:
                matches = [r[1:] for r in rows if len(r) == 7 and r[0] == name]
                expected = [*primary, *alternate]
            if matches != [expected]:
                issues.append(filename + ": route " + role)
    if agents is not None:
        for role, pair in target.items():
            lines = list(current(read(agents.resolve(), Path(roster[role]["folder"]) / "AGENTS.md")))
            primary, backup = map(" ".join, pair)
            prefix = f"Default {primary}. Manual {backup}"
            declarations = [line for line in lines if line.startswith("Default ")]
            if len(declarations) != 1 or not re.match(re.escape(prefix) + r"(?:\s|\.|$)", declarations[0]):
                issues.append("agent route " + role)
            for filename in (MANUAL, SHARED):
                if not any(filename in line for line in lines):
                    issues.append("agent reference " + role + ": " + filename)
    return {"issues": issues, "local_links_checked": checked, "unstaged_kit_links": skipped,
            "roles": len(target), "agent_files": len(target) if agents is not None else None}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("playbooks", type=Path)
    parser.add_argument("--policy-version", required=True)
    parser.add_argument("--kit-version", required=True)
    parser.add_argument("--roster", type=Path)
    parser.add_argument("--agents", type=Path)
    args = parser.parse_args()
    try:
        roster = plan.read_json(args.roster, "roster") if args.roster else None
        if args.roster and roster is None:
            raise ValueError
        result = check(args.playbooks, args.policy_version, args.kit_version, roster, args.agents)
    except (OSError, RuntimeError, ValueError, KeyError, plan.Invalid):
        print("Invalid policy inputs or missing file. See docs/POLICY-CHECK.md.", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return int(bool(result["issues"]))


if __name__ == "__main__":
    sys.exit(main())
