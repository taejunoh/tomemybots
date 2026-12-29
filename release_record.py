"""Prepare private release notes from reviewed local tags. No network or installation."""
import argparse
from hashlib import sha256
import io
import json
from pathlib import Path
import platform
import re
import subprocess
import sys
import tempfile
import zipfile

import release_check as rc

ROOT = Path(__file__).resolve().parent
RUNTIME = "enhancements/openbot/"
GUIDES = {"BOOTSTRAP.md", "OPERATING-GUIDE.md", "docs/FOUNDER-GUIDE.md"}


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def snapshot(tag, root):
    rc.require(re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", tag), "bad tag")
    commit = git("rev-parse", "--verify", f"refs/tags/{tag}^{{commit}}").decode().strip()
    with zipfile.ZipFile(io.BytesIO(git("archive", "--format=zip", commit))) as z:
        for item in z.infolist():
            if item.is_dir():
                continue
            dst = root / item.filename
            rc.require(dst.resolve().is_relative_to(root) and "\\" not in item.filename,
                       "bad archive path")
            dst.parent.mkdir(parents=True, exist_ok=True)
            with dst.open("xb") as out:
                out.write(z.read(item))
            if item.external_attr >> 16 & 0o111:
                dst.chmod(0o700)
    names = rc.inventory(root, tag)
    manager = (root / RUNTIME / "manage.py").read_text()
    version = re.search(r"Expected OpenBot ([0-9.]+) at", manager)
    pin = re.search(r'PIN = "([0-9a-f]{40})"', manager)
    rc.require(version and pin, "unknown host pin")
    manifest = json.loads((root / RUNTIME / "manifest.json").read_text())["patches"]
    actual = {k.removeprefix(RUNTIME): sha256((root / k).read_bytes()).hexdigest()
              for k in names if k.startswith(RUNTIME + "patches/")}
    rc.require(actual and actual == manifest, "patch manifest mismatch")
    guide = (root / RUNTIME / "README.md").read_text()
    rc.require(pin[1] in guide and "OpenBot " + version[1] in guide, "inconsistent host pin")
    return dict(tag=tag, commit=commit, host=version[1], pin=pin[1], patches=actual,
                files={n: (root / n).read_bytes() for n in names})


def impact(old, new):
    a, b = old["files"], new["files"]
    changes = sorted(k for k in a.keys() | b.keys() if a.get(k) != b.get(k))
    def normalized(s, key):
        return (s["files"][key].replace(s["tag"][1:].encode(), b"<release>")
                .replace(s["host"].encode(), b"<host>").replace(s["pin"].encode(), b"<pin>"))
    review = set()
    roles = []
    for k in changes:
        if k == "standard.json" and k in a and k in b:
            left, right = json.loads(a[k]), json.loads(b[k])
            def by_role(d):
                values = d.pop("roles")
                result = {v["key"]: v for v in values}
                rc.require(len(values) == len(result), "duplicate role")
                return result
            x, y = by_role(left), by_role(right)
            roles = sorted(i for i in x.keys() | y.keys() if x.get(i) != y.get(i))
            if left != right or list(x) != list(y):
                review.add("shared policy and structure")
        elif k in GUIDES and k in a and k in b:
            if normalized(old, k) != normalized(new, k):
                review.add("shared instructions")
        elif (k == RUNTIME + "README.md" and k in a and k in b and
              a[k].replace(old["tag"].encode(), new["tag"].encode(), 1) == b[k]):
            continue
        elif k.startswith(RUNTIME):
            review.add("custom source compatibility only")
        elif k.startswith(("skills/", "optional/")) and not k.endswith("README.md"):
            review.add("affected skills")
        elif k.startswith("model") or k == "docs/MODEL-AUDIT.md":
            review.add("model policy comparison")
        elif k.startswith(("test_", "scenarios/", "docs/readme/")) or k in {
                "README.md", "QUICKSTART.md", "RELEASE-NOTES.md", "REFERENCES.md",
                "optional/README.md", "docs/VERIFICATION.md", "run_audit.py",
                "docs/RUN-AUDIT.md", "release_check.py"}:
            continue
        else:
            review.add("manual review before rollout")
    docs_only = all(k in {"README.md", "RELEASE-NOTES.md"} for k in changes)
    return dict(changed=changes, refresh_versioned_kit=not docs_only,
                review=sorted(review), compare_roles=roles, automatic_writes=False)


def assets(root, new, directory, metadata, commit):
    tag = new["tag"]
    names = list(new["files"])
    name = f"tomemybots-{tag[1:]}.zip"
    rc.require(bool(directory) == bool(metadata) == bool(commit), "incomplete public evidence")
    if directory:
        sums = name + ".sha256"
        rc.require((directory / name).stat().st_size <= 524288 and
                   (directory / sums).stat().st_size < 256, "oversize assets")
        data = {n: (directory / n).read_bytes() for n in (name, sums)}
        raw = data[name]
        rc.require(data[sums] == f"{sha256(raw).hexdigest()}  {name}\n".encode(), "checksum")
        rc.published(json.loads(metadata.read_text()), tag, commit, new["commit"], data)
    else:
        raw = rc.build(root, names)
    rc.verify(root, names, raw)
    return raw


def tests(raw, mode, prior):
    key = dict(zip=sha256(raw).hexdigest(), mode=mode, python=sys.version,
               os=platform.system(), release=platform.release(), machine=platform.machine(),
               runner=sha256(Path(__file__).read_bytes()+Path(rc.__file__).read_bytes()).hexdigest())
    if prior:
        prev = json.loads(prior.read_text())["tests"]
        if (prev.get("result") == "passed" and prev.get("key") == key
                and type(prev.get("count")) is int and prev["count"] > 0):
            return dict(prev, reused=True)
    count = 0
    with tempfile.TemporaryDirectory() as d:
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            z.extractall(d)
        for folder in (".", "optional"):
            out = subprocess.run([sys.executable, "-B", "-E", "-s", "-m", "unittest",
                                  "discover", "-s", folder], cwd=d, capture_output=True,
                                 text=True, timeout=180)
            match = re.search(r"^Ran (\d+) tests? in ", out.stderr, re.M)
            if out.returncode or not match or not int(match[1]) or not out.stderr.rstrip().endswith("\nOK"):
                raise ValueError(f"check {folder} tests independently")
            count += int(match[1])
    return dict(key=key, result="passed", count=count, reused=False)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("previous")
    p.add_argument("target")
    p.add_argument("output", type=Path)
    p.add_argument("--downloads", type=Path)
    p.add_argument("--metadata", type=Path)
    p.add_argument("--commit")
    p.add_argument("--reuse", type=Path)
    p.add_argument("--run-reviewed-tests", action="store_true")
    args = p.parse_args()
    dest = args.output.resolve()
    rc.require(not dest.exists() and not dest.is_relative_to(ROOT), "need fresh external output")
    rc.require(not args.reuse or args.run_reviewed_tests, "reuse requires test mode")
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp).resolve()
        old = snapshot(args.previous, root / "old")
        new = snapshot(args.target, root / "new")
        rc.require(old["commit"] != new["commit"], "identical commits")
        git("merge-base", "--is-ancestor", old["commit"], new["commit"])
        delta = impact(old, new)
        raw = assets(root / "new", new, args.downloads, args.metadata, args.commit)
    mode = "saved-public-evidence" if args.downloads else "local-only"
    result = tests(raw, mode, args.reuse) if args.run_reviewed_tests else {"result": "unchecked"}
    digest = sha256(raw).hexdigest()
    pins = [{k: s[k] for k in ("tag", "host", "pin", "commit")} for s in (old, new)]
    hashes = {k: sha256(new["files"][k]).hexdigest() for k in ("run_audit.py", "docs/RUN-AUDIT.md")}
    patch_review = {}
    for path in sorted(old["patches"].keys() | new["patches"].keys()):
        change = ("added" if path not in old["patches"] else "removed" if path not in new["patches"]
                  else "changed" if old["patches"][path] != new["patches"][path] else "unchanged")
        patch_review[path] = dict(change=change, check_upstream=change != "unchanged" or
                                  old["pin"] != new["pin"])
    record = dict(versions=pins, patches=patch_review, impact=delta, audit=hashes, evidence=mode, sha256=digest,
                  files=len(new["files"]), tests=result, live_site="unchecked", rollout="unchecked")
    label = "저장된 공개 자료 대조" if args.downloads else "로컬 후보"
    tag = new["tag"]
    intro = f"{tag} · {label} · OpenBot {new['host']} 소스 기준 · 키트 {record['files']}개 파일"
    if args.downloads:
        intro += f" · [릴리스](https://github.com/taejunoh/tomemybots/releases/tag/{tag})"
    status = result["result"]
    if status == "passed":
        status += f" {result['count']} " + ("(기록 재사용)" if result["reused"] else "(새 실행)")
    patch_lines = [f"- {k} · {v['change']} · " +
                   ("공식 소스와 대조 필요" if v["check_upstream"] else "동일 기준")
                   for k, v in patch_review.items()]
    review_names = {"custom source compatibility only": "사용자 빌드용 소스 패치 호환성",
                    "shared policy and structure": "공통 정책과 조직 구조",
                    "manual review before rollout": "적용 전 직접 대조",
                    "shared instructions": "공유 지침", "affected skills": "변경된 스킬",
                    "model policy comparison": "모델 정책"}
    reviews = [review_names[k] for k in delta["review"]] + delta["compare_roles"]
    details = [intro, "\n".join(patch_lines), f"이전 기준 {old['tag']} · OpenBot {old['host']}", new["commit"],
               "ZIP SHA-256 " + digest, "검사 " + status,
               "변경 파일 " + ", ".join(delta["changed"]),
               "검토 대상 " + (", ".join(reviews) or "없음"),
               "버전별 키트 및 참조 갱신 권장" if delta["refresh_versioned_kit"] else "기존 팀 유지",
               "실시간 공개 화면 및 실제 적용 미확인. 공식 앱 수정 제외.",
               "적용 전 유휴 상태와 대상 문서·설정 백업을 확인하고 기존 키트를 보존한다. "
               "문제가 생기면 이후 편집과 충돌하지 않는 이번 변경만 복구하고 참조와 해시를 대조한다."]
    dest.mkdir(mode=0o700)
    for name, text in {"record.json": json.dumps(record, indent=2, ensure_ascii=False),
                       "README.draft.md": intro, "CHANGELOG.draft.md": "- " + intro + " · 검사 " + status,
                       "report.ko.md": "\n\n".join(details)}.items():
        (dest / name).write_text(text + "\n", encoding="utf8")


if __name__ == "__main__":
    main()
