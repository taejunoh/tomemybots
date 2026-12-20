"""Read the public RepoFinch catalog and filter it locally."""
import argparse
import http.client
import json
import re
import sys
import urllib.request

SOURCE = "https://repofinch.com/api/catalog"
MAX_BYTES = 8 * 1024 * 1024
REPO = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9._-]{1,100}")


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def load_catalog():
    opener = urllib.request.build_opener(NoRedirect())
    with opener.open(SOURCE, timeout=15) as response:
        payload = response.read(MAX_BYTES + 1)
    if len(payload) > MAX_BYTES:
        raise ValueError("oversize catalog")
    return json.loads(payload.decode("utf-8"))


def clean(value, size):
    if not isinstance(value, str):
        return ""
    return "".join(c if c.isprintable() else " " for c in value[:size]).strip()


def search(catalog, query="", category="", sort="growth", limit=3):
    projects = catalog.get("projects") if isinstance(catalog, dict) else None
    if not isinstance(projects, list):
        raise ValueError("expected a projects list")
    if sort not in ("growth", "stars") or not 1 <= limit <= 3:
        raise ValueError("invalid selection")
    words = query.casefold().split()
    category = category.strip().casefold()
    seen = set()
    results = []
    for item in projects:
        if not isinstance(item, dict):
            continue
        repo = item.get("repo")
        if not isinstance(repo, str) or not REPO.fullmatch(repo):
            continue
        if repo.split("/")[1] in (".", "..") or repo.casefold() in seen:
            continue
        seen.add(repo.casefold())
        primary = clean(item.get("category"), 40)
        tags = item.get("categories")
        categories = [primary.casefold()]
        if isinstance(tags, list):
            categories.extend(clean(tag, 40).casefold() for tag in tags[:32])
        if category and category not in categories:
            continue
        description = clean(item.get("description"), 1000)
        fields = [repo, clean(item.get("name"), 160), description, *categories]
        text = " ".join(fields).casefold()
        if not all(word in text for word in words):
            continue
        metrics = item.get("metrics")
        github = metrics.get("github") if isinstance(metrics, dict) else None
        github = github if isinstance(github, dict) else {}
        stars, growth = github.get("total"), github.get("delta7")
        label = item.get("verification")
        results.append({
            "repo": repo,
            "url": "https://github.com/" + repo,
            "description": description[:240],
            "category": primary,
            "verification": label if label in ("tested", "pending") else "unknown",
            "stars": stars if type(stars) is int and stars >= 0 else None,
            "growth7d": growth if type(growth) is int else None,
            "as_of": clean(github.get("asOf"), 40) or None,
        })
    if projects and not seen:
        raise ValueError("no valid projects")
    key = "growth7d" if sort == "growth" else "stars"
    results.sort(key=lambda row: (row[key] is None, -(row[key] or 0), row["repo"].casefold()))
    return {"source": SOURCE, "sort": sort, "matched": len(results), "results": results[:limit]}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--query", default="")
    parser.add_argument("--category", default="")
    parser.add_argument("--sort", choices=("growth", "stars"), default="growth")
    parser.add_argument("--limit", type=int, choices=(1, 2, 3), default=3)
    args = parser.parse_args(argv)
    if not (args.query.strip() or args.category.strip()):
        parser.error("supply --query or --category")
    try:
        result = search(load_catalog(), **vars(args))
    except (OSError, ValueError, RecursionError, http.client.HTTPException):
        print("RepoFinch catalog unavailable or invalid.", file=sys.stderr)
        return 1
    print(json.dumps(result, allow_nan=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
