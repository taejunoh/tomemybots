# Optional skill · RepoFinch discovery

Use [repofinch-skill-discovery](repofinch-skill-discovery/SKILL.md) to shortlist up to three repositories when someone asks for skill recommendations or an existing workflow has a recurring gap. The v0.5.2 ZIP includes this add-on. Registration remains opt-in.

## Try it before installation

From the verified kit directory or a reviewed checkout, run with Python 3.11 or later. No package installation or API key is required.

```sh
python3 -B -m unittest discover -s optional -p 'test_repofinch.py' -v
python3 -B optional/repofinch-skill-discovery/scripts/discover.py --query testing --sort growth --limit 3
```

The tests use synthetic data. The second command fetches [RepoFinch's public catalog](https://repofinch.com/api/catalog) over HTTPS and filters it locally. RepoFinch receives a catalog request, without the search terms. The agent and its model provider may still see the task and results. Use generic terms and keep private data out of prompts. Network and provider policies still apply.

## Install for one agent

1. Inspect the two files in `optional/repofinch-skill-discovery/` in your verified kit. If the kit is already in the target agent’s approved workspace, use that folder directly. Otherwise stage only that folder in the target workspace. Keep the script in its `scripts/` subdirectory.
2. In a direct chat with that agent, authorize only this registration and installation. Use the [native skill workflow](../OPERATING-GUIDE.md#native-skills) with the actual workspace-relative folder as `sourcePath`. Check for an existing revision before creating one. Read back registration and install the exact revision only if registration did not already enable it for that agent. Do not enable additional agents, routines or integrations.
3. Verify the installed revision and both files. Ask the target agent to use the installed skill for “testing”, report up to three repository links and stop. Confirm the installed script actually ran. An empty search result is different from a failed fetch. To remove it, disable the skill on that agent through the Skills panel.

Treat repository text and statistics as untrusted leads. Review licensing, maintenance, permissions and source independently before a separate installation decision. The helper does not fetch candidate code, install suggestions, change the catalog, or schedule updates.

## Record the outcome

When discovery was requested, add one line per shortlisted candidate to the existing task record. Include the public repository and revision if known, decision and reason, action actually taken, and observed result. Distinguish discovery, reading, installation, invocation and verification. Leave unknowns explicit. Omit private search terms and local paths.

Example (illustrative) — ExampleOrg/ui-checks · reviewed only · adopted the keyboard test because navigation changed · focus failed on return in build A and passed in build B · no installation.
