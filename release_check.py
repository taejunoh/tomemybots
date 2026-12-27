"""Build a deterministic local kit, or compare downloaded assets to a trusted checkout."""
import argparse
from hashlib import sha256
import io
import json
from pathlib import Path, PurePosixPath
import re
import stat
import zipfile
import zlib


def require(ok, message):
    if not ok:
        raise ValueError(message)


def inventory(root, tag):
    require(re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", tag), "invalid release tag")
    guide = (root / "QUICKSTART.md").read_text(encoding="utf8")
    match = re.search(r"Expected ZIP entries\s+```text\n([^`]+)```", guide)
    require(match, "missing kit inventory")
    files = match[1].splitlines()
    require(files and len(set(files)) == len(files) and
            f"exactly the {len(files)} regular files" in guide, "inventory count or duplicate")
    zipname = "tomemybots-" + tag[1:] + ".zip"
    notes = (root / "RELEASE-NOTES.md").read_text(encoding="utf8").split("\n## Historical", 1)[0]
    readme = (root / "README.md").read_text(encoding="utf8")
    require(notes.startswith("# ToMeMyBots release notes\n\n## ToMeMyBots " + tag + " ") and
            f"{len(files)} files" in notes, "release notes mismatch")
    for text in (guide, readme, notes):
        require(zipname in text and zipname + ".sha256" in text and tag in text,
                "missing versioned asset references")
        require(set(re.findall(r"tomemybots-([0-9.]+)\.zip", text)) == {tag[1:]},
                "stale ZIP reference")
    for name in files:
        p = PurePosixPath(name)
        require(name and not p.is_absolute() and str(p) == name and ".." not in p.parts
                and "\\" not in name and ":" not in name and (root / name).resolve() == root / name
                and (root / name).is_file(), "unsafe or missing inventory entry")
    return files


def build(root, names):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        for name in names:
            info = zipfile.ZipInfo(name)
            info.create_system = 3
            mode = 0o755 if (root / name).stat().st_mode & 0o111 else 0o644
            info.external_attr = (stat.S_IFREG | mode) << 16
            z.writestr(info, (root / name).read_bytes(), compress_type=zipfile.ZIP_DEFLATED,
                       compresslevel=9)
    return buf.getvalue()


def verify(root, names, raw):
    require(len(raw) <= 524288, "ZIP exceeds limit")
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        require(z.namelist() == names, "unexpected inventory or order")
        require(sum(i.file_size for i in z.infolist()) <= 1048576, "expanded size exceeds limit")
        for i in z.infolist():
            require(stat.S_ISREG(i.external_attr >> 16) and i.orig_filename == i.filename
                    and i.compress_type in (0, 8) and not i.flag_bits & 1, "unsafe archive entry")
            require(z.read(i) == (root / i.filename).read_bytes(), "file differs from checkout")


def published(meta, tag, commit, ref, assets):
    require(re.fullmatch("[0-9a-f]{40}", commit) and ref == commit, "tag commit mismatch")
    require(meta["tag_name"] == tag and meta["draft"] is False and meta["prerelease"] is False
            and meta["published_at"], "release is not published as expected")
    require(len(meta["assets"]) == 2 and {a["name"] for a in meta["assets"]} == set(assets),
            "wrong release assets")
    for item in meta["assets"]:
        name = item["name"]
        raw = assets[name]
        url = f"https://github.com/taejunoh/tomemybots/releases/download/{tag}/{name}"
        require(item["browser_download_url"] == url and item["size"] == len(raw)
                and item["digest"] == "sha256:" + sha256(raw).hexdigest(), "asset mismatch")


def check_status(summary, tag):
    # Inspect only the lead summary, leaving dated release history intact.
    lead = re.split(r"^###? ", summary.lstrip("# ").split("\n", 1)[-1], flags=re.M)
    current = lead[0] if tag in lead[0] else (lead[1] if len(lead) > 1 else "")
    require(f"/releases/tag/{tag}" in current, "missing current public tag link")
    stale = r"(?i)" + re.escape(tag) + r"(?:은|는)?\s+(?:(?:is|remains|a|local|로컬)\s+)*(?:candidate|후보|draft)"
    require(not re.search(stale, current), "stale candidate status")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tag")
    parser.add_argument("directory", type=Path)
    parser.add_argument("--build", action="store_true", help="create a new local directory")
    parser.add_argument("--metadata", type=Path)
    parser.add_argument("--status-readme", type=Path)
    parser.add_argument("--commit")
    parser.add_argument("--tag-commit")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    names = inventory(root, args.tag)
    if args.status_readme:
        check_status(args.status_readme.read_text(encoding="utf8"), args.tag)
    name = "tomemybots-" + args.tag[1:] + ".zip"
    sums = name + ".sha256"
    dest = args.directory
    remote = [args.metadata, args.commit, args.tag_commit]
    require(not any(remote) or (all(remote) and not args.build), "need all remote evidence together")
    if args.build:
        raw = build(root, names)
        verify(root, names, raw)
        dest.mkdir()
        with (dest / name).open("xb") as f:
            f.write(raw)
        with (dest / sums).open("xb") as f:
            f.write(f"{sha256(raw).hexdigest()}  {name}\n".encode())
    require((dest / name).stat().st_size <= 524288 and (dest / sums).stat().st_size < 256,
            "asset too large")
    assets = {n: (dest / n).read_bytes() for n in (name, sums)}
    verify(root, names, assets[name])
    digest = sha256(assets[name]).hexdigest()
    require(assets[sums] == f"{digest}  {name}\n".encode(), "checksum record mismatch")
    if args.metadata:
        published(json.loads(args.metadata.read_text()), args.tag, args.commit, args.tag_commit, assets)
    print(json.dumps(dict(tag=args.tag, files=len(names), sha256=digest,
                          status_checked=bool(args.status_readme),
                          release_evidence="matched" if args.metadata else "unchecked",
                          commit=args.commit)))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError, TypeError, zipfile.BadZipFile, zlib.error, EOFError):
        raise SystemExit("Release check failed. Inspect the trusted checkout, inventory and evidence.")
