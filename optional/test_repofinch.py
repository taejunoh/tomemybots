"""Offline tests for the optional RepoFinch discovery skill."""
import importlib.util
import io
import json
import unittest
import urllib.error
import urllib.request
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parent / "repofinch-skill-discovery" / "scripts" / "discover.py"
spec = importlib.util.spec_from_file_location("repofinch_discover", SCRIPT)
discover = importlib.util.module_from_spec(spec)
spec.loader.exec_module(discover)


def project(name, growth, stars, category="dev"):
    return {
        "name": name,
        "repo": f"example/{name}",
        "description": "Mobile testing tools",
        "category": category,
        "categories": [category],
        "verification": "tested",
        "metrics": {"github": {"delta7": growth, "total": stars, "asOf": "2026-01-01"}},
    }


class DiscoveryTests(unittest.TestCase):
    def setUp(self):
        self.catalog = {"projects": [
            project("a", 1, 80),
            project("b", 5, 40),
            project("c", 2, 60),
            project("d", 3, 10, "design"),
        ]}

    def test_growth_limit_and_match_count(self):
        found = discover.search(self.catalog, query="testing")
        self.assertEqual(4, found["matched"])
        self.assertEqual(["example/b", "example/d", "example/c"],
                         [item["repo"] for item in found["results"]])

    def test_category_and_all_query_terms(self):
        result = discover.search(self.catalog, query="TESTING mobile", category="dev",
                                 sort="stars", limit=2)
        self.assertEqual(3, result["matched"])
        self.assertEqual(["example/a", "example/c"], [r["repo"] for r in result["results"]])
        self.assertEqual([], discover.search(self.catalog, query="mobile unavailable")["results"])

    def test_only_github_repository_identifiers(self):
        projects = [None, {}, 42]
        for repo in ("../other", "example/../bad", "https://bad.example/p", "user/repo?token",
                     "user/repo#anchor", "bad name/repo", "example/a\nrun", "owner/repo/extra"):
            projects.append(dict(project("fake", 999, 999), repo=repo))
        projects.append(dict(project("good", 0, 0), url="https://bad.example/",
                             install="untrusted instruction", command="untrusted command"))
        result = discover.search({"projects": projects}, query="testing")
        self.assertEqual(1, result["matched"])
        self.assertEqual("https://github.com/example/good", result["results"][0]["url"])
        self.assertNotIn("untrusted", json.dumps(result))

    def test_duplicate_repositories_and_tie_break(self):
        catalog = {"projects": [project("b", 3, 4), project("a", 3, 4), project("A", 3, 4)]}
        found = discover.search(catalog, query="testing")
        self.assertEqual(2, found["matched"])
        self.assertEqual(["example/a", "example/b"], [r["repo"].lower() for r in found["results"]])

    def test_missing_metrics_stay_unknown(self):
        item = project("a", 1, 1)
        del item["metrics"], item["verification"]
        result = discover.search({"projects": [item]}, query="testing")["results"][0]
        self.assertIsNone(result["stars"])
        self.assertIsNone(result["growth7d"])
        self.assertEqual("unknown", result["verification"])

    def test_cli_uses_fixed_url_without_search_terms(self):
        out = io.StringIO()
        with patch("urllib.request.build_opener") as build, redirect_stdout(out):
            opener = build.return_value
            opener.open.return_value = io.BytesIO(json.dumps(self.catalog).encode())
            self.assertEqual(0, discover.main(["--query", "private-phrase"]))
        opener.open.assert_called_once()
        args, kwargs = opener.open.call_args
        request = urllib.request.Request(args[0]) if isinstance(args[0], str) else args[0]
        self.assertEqual("https://repofinch.com/api/catalog", request.full_url)
        self.assertEqual("GET", request.get_method())
        self.assertIsNone(request.data)
        self.assertNotIn("private-phrase", str(request.header_items()))
        self.assertGreater(kwargs["timeout"], 0)

    def test_external_redirect_rejected(self):
        request = urllib.request.Request(discover.SOURCE)
        with patch("urllib.request.build_opener") as build:
            build.return_value.open.return_value = io.BytesIO(b'{"projects":[]}')
            discover.load_catalog()
        handler = build.call_args.args[0]
        self.assertIsInstance(handler, urllib.request.HTTPRedirectHandler)
        self.assertIsNone(handler.redirect_request(request, None, 302, "Found", {},
                                                   "https://bad.example/"))

    def test_response_size_limit(self):
        with patch("urllib.request.build_opener") as build, patch.object(discover, "MAX_BYTES", 20):
            build.return_value.open.return_value = io.BytesIO(json.dumps(self.catalog).encode())
            with self.assertRaises(ValueError):
                discover.load_catalog()

    def test_invalid_catalog(self):
        for catalog in (None, [], {}, {"projects": "unknown"}, {"projects": {}}, {"projects": [{"repo": "user/.."}]}):
            with self.subTest(catalog=catalog), self.assertRaises(ValueError):
                discover.search(catalog, query="testing")

    def test_reject_invalid_arguments_before_fetch(self):
        with patch.object(discover, "load_catalog") as fetch, redirect_stderr(io.StringIO()):
            for args in ([], ["--query", "testing", "--limit", "4"],
                         ["--category", "dev", "--limit", "0"],
                         ["--query", "testing", "--sort", "unknown"]):
                with self.subTest(args=args), self.assertRaises(SystemExit) as error:
                    discover.main(args)
                self.assertEqual(2, error.exception.code)
            fetch.assert_not_called()

    def test_cli_no_match(self):
        stdout = io.StringIO()
        with patch.object(discover, "load_catalog", return_value=self.catalog), redirect_stdout(stdout):
            self.assertEqual(0, discover.main(["--query", "unavailable"]))
        result = json.loads(stdout.getvalue())
        self.assertEqual(0, result["matched"])
        self.assertEqual([], result["results"])

    def test_cli_network_and_data_errors(self):
        for error in (urllib.error.URLError("offline"), ValueError("bad response")):
            out, err = io.StringIO(), io.StringIO()
            with self.subTest(error=error), patch.object(discover, "load_catalog", side_effect=error), \
                    redirect_stdout(out), redirect_stderr(err):
                self.assertEqual(1, discover.main(["--category", "dev"]))
                self.assertEqual("", out.getvalue())
                self.assertTrue(err.getvalue())


if __name__ == "__main__":
    unittest.main()
