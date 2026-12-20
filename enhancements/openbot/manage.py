"""Check, apply or remove the ToMeMyBots runtime patch set in a disposable source tree."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent
PIN = "f157072416baf85ad56fedc92facb197c5762df3"


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("command", choices=["check", "apply", "verify", "revert"])
    cli.add_argument("source", type=Path)
    args = cli.parse_args()
    source = args.source.resolve(strict=True)

    def git(*options):
        return subprocess.check_output(["git", *options], cwd=source).decode().strip()

    require(Path(git("rev-parse", "--show-toplevel")).resolve() == source, "Specify the checkout root.")
    require(git("rev-parse", "HEAD") == PIN, "Expected OpenBot v0.92.0 at " + PIN)
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    patches = []
    for name, digest in manifest["patches"].items():
        patch = ROOT / name
        require(hashlib.sha256(patch.read_bytes()).hexdigest() == digest, "Changed patch " + name)
        patches.append(str(patch))

    def clean():
        require(not git("status", "--porcelain", "--untracked-files=all"), "Use a clean, disposable checkout.")

    def patched():
        require(not git("diff", "--cached", "--name-only"), "Staged changes detected.")
        for name, digest in manifest["patched"].items():
            file = source / name
            require(file.is_file() and not file.is_symlink() and
                    hashlib.sha256(file.read_bytes()).hexdigest() == digest, "Unexpected file " + name)
        git("apply", "--reverse", "--check", *patches)

    if args.command in ("apply", "check"):
        clean()
        git("apply", "--check", *patches)
        if args.command == "apply":
            git("apply", *patches)
            patched()
    else:
        patched()
        if args.command == "revert":
            git("apply", "--reverse", *patches)
    print(args.command + " OK")


if __name__ == "__main__":
    main()
