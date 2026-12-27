# Check Design First documents

Use an offline copy of your operating documents. The checker reads the bundled manifest and Design First scenario through the planner. Its targets are proposed routes, not evidence of saved settings or model use.

```sh
python3 -B policy_check.py ./Playbooks --policy-version 1.2 --kit-version 1.2.3
```

Replace both example numbers. Use the operating policy version and the kit version that the team actually adopted. A new public release can coexist with an older installed kit.

## Supported layout

Place these four files directly in the selected folder. Use UTF-8 and plain Markdown cells. The first policy version is written as `v1.2`. The first kit declaration in the report, manual and workflow is written as `ToMeMyBots v1.2.3`.

- `OpenBot-Team-Report.ko.md` and `OpenBot-Team-Playbook.ko.md` each need one row per role. Example row for the frontend role

  ```text
  | frontend | Claude | Opus 5.6 | High | Codex | GPT-6.3 Astra | High |
  ```

- `MODEL_AND_EFFORT_POLICY.md` groups roles with identical routes and effort. Example

  ```text
  | design, frontend | Claude Opus 5.6 | Codex GPT-6.3 Astra | High |
  ```

- `OPERATING_WORKFLOWS.md` references the manual. Keep historical tables below a final History, Historical or Archive heading. Fenced examples are ignored.

For individual instructions, add `--agents ./Agents`. Each role folder holds an `AGENTS.md` referencing both the manual and the shared workflow by filename. Include one line starting with the default and manual routes, for example `Default Claude Opus 5.6 High. Manual Codex GPT-6.3 Astra High.`

By default the names and folders are the ten role keys in `standard.json`. To customize them locally, add `--roster ./roster.json` with one entry per role. An example entry is `"frontend": {"name": "UI", "folder": "client"}`. Keep the roster and private operating documents outside the public kit.

## Interpret results

Exit 0 means the supported checks passed. Exit 1 means drift. Exit 2 means an unreadable or invalid input. Results use role keys and document names. A null agent count means the optional agent check was omitted.

Inline relative file links within the selected playbooks are checked without following symlinks. Omitted kit subfolders appear as `unstaged_kit_links`. Include the referenced kit folder to verify those targets. Parent paths, absolute paths, remote destinations and anchors are out of scope. The tool does not interpret arbitrary prose, run agents or change files.
