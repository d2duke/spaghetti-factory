# Skills

Reusable instructions for AI tools, used across the owner's personal projects. Some serve the learning notebook (`project-review`, `learning-harvest`); others are general-purpose (`audit-me`, `research`, `name-studio`, `github-setup`). Each skill has its own folder:

| File | Use it with |
| --- | --- |
| `SKILL.md` | Claude (Agent Skills format: frontmatter with `name` and `description`, then instructions). Source of truth. |
| `PORTABLE.md` | Any other AI tool: a paste-ready block plus where to put it. |
| `references/` (optional) | Longer material that `SKILL.md` loads by relative path when a step needs it. |

| Skill | What it does |
| --- | --- |
| [`project-review`](project-review/) | Loads [`REVIEW-GUIDE.md`](../REVIEW-GUIDE.md) at the pinned release before reviewing or checking a project, branch, PR or agent setup, follows its procedure at a depth that matches the risk, and commits to one of four verdicts with tagged evidence. Read-only. Draft: the depth, evidence and verdict rules haven't been tested on a real project yet; log those runs in [LOG.md](../LOG.md). |
| [`learning-harvest`](learning-harvest/) | Reads the repos the owner names (read-only), generalizes reusable lessons, and opens a draft PR here for the owner's privacy and accuracy review. Run by hand. Draft: one run so far (2026-12-26); log runs in [LOG.md](../LOG.md). |
| [`audit-me`](audit-me/) | Impartial peer review of a plan or proposal before you commit: matches depth to the stakes, tests the status quo and the strongest rival as hard as the plan, and commits to one verdict with what would flip it. v6, validated for reversible decisions only (see the 2026-12-12 calibration entry in [LOG.md](../LOG.md) and practice 1.21). |
| [`research`](research/) | One research method with two modes. **Dive**: one deep run that ends in a cited report. **Patrol**: repeating research that carries open questions forward, governed by the owner's own approved standing-loop method. Read-only. Draft: no runs yet under this name; log runs in [LOG.md](../LOG.md). |
| [`cited-research`](cited-research/) | **Replaced by [`research`](research/)** (its Dive mode); remove after `research` has had a successful real run. Researches a question and returns a sourced report: matches depth to the stakes, looks for evidence against the expected answer, tags key claims, and re-checks every citation before reporting. Read-only. Draft: one self-checked run so far, no comparison against a bare prompt; log runs in [LOG.md](../LOG.md). |
| [`ui-playbook`](ui-playbook/) | Before building or reviewing a screen, load the [UI playbook](../playbooks/UI-PLAYBOOK.md) from the same reviewed snapshot. Establish the identity, exercise the task and report evidence against the rubric. Draft. Log anonymized real runs and missed defects in [LOG.md](../LOG.md). |
| [`name-studio`](name-studio/) | Names a business, product or brand: writes a brief, explores separate creative territories, generates several hundred candidates, chooses on merit and stress-tests them, and only then screens collisions, trademarks and domains. Hands finalists to clearance and never calls a name clear. The depth is in its `references/` folder. Draft: one real run so far (2026-12-28), no comparison against a bare prompt; log runs in [LOG.md](../LOG.md). |
| [`github-setup`](github-setup/) | Checks how a GitHub repository is protected and how tidy it is, compares it with one of three levels (light, protected, guarded), and applies only the changes the owner approves, with an undo for each. The first pass is read-only. Draft: one read-only check so far (2026-12-30), no changes applied with it yet; log runs in [LOG.md](../LOG.md). |

## Adding or changing a skill

1. **It belongs here only if it's general and public-safe.** It helps in more than one project, and nothing in it is private: no employer, customer, people or personal details, private repo links or secret names. Skills that are personal stay in your own Claude account, not in this public repo. (REVIEW-GUIDE `E5`)
2. **One folder, two files, plus optional references.** `skills/<name>/SKILL.md` with frontmatter `name` equal to the folder name and a `description` that says when to use it. `PORTABLE.md` says `SKILL.md` is the source of truth, and either loads it by link (preferred: nothing to keep in sync) or carries a hand-written version. A long skill may add a `references/` folder of Markdown files that `SKILL.md` points to by relative path; nothing else goes in the folder.
3. **Change both files in the same PR.** If `PORTABLE.md` copies the content rather than linking to `SKILL.md`, a `SKILL.md` change needs a matching `PORTABLE.md` change. A change to the frontmatter alone (`name`, `description`) doesn't, since `PORTABLE.md` has its own wording for when to use it. A pinned commit must be the same in both.
4. **List it** in the table above and in the [`README.md`](../README.md) `skills/` row.
5. **Say how proven it is.** Mark a new skill as a draft in its table row until real runs back it up, and say how runs get logged (an issue template, or a `LOG.md` entry).
6. **Log it.** Add a dated entry to [`LOG.md`](../LOG.md) when a skill is added, renamed or meaningfully changed: what changed and why.
7. **Install it.** After merge, upload `SKILL.md` to your Claude account (or copy the folder to `~/.claude/skills/<name>/`) so it's actually used. The repo copy is the source of truth; re-upload after each change.
8. **Pin it if other tools read it by link.** Link to a release commit, not `main`, once a release includes the skill under its current name (see "Releases" in the [README](../README.md)).

[`scripts/check-skills.py`](../scripts/check-skills.py) checks rules 2 to 4, and that a linked `PORTABLE.md` isn't reading `main` (rule 8), in CI on every PR that touches `skills/`. Run it locally with `python3 scripts/check-skills.py origin/main`.

## Logging a real audit run

`audit-me` development is paused until real use shows where it's wrong. After an audit worth remembering (a verdict you disagreed with, a wrong track, a padded or over-long answer, or a call that later proved right or wrong), open an issue with the **Audit run feedback** template.

- Fastest path: in the same chat, ask the model to "log this run to spaghetti-factory using the audit feedback template".
- **This repo is public.** Describe the plan in one generic line and leave out employer, customer, pricing and people details.
- Come back and fill in **Outcome** once the decision has played out. Verdict versus outcome is the only signal that shows whether the auditor is right.
- Reopen development after five logged runs, or at the first wrong verdict on a one-way-door decision, whichever comes first.

All entries: [issues labelled `audit-feedback`](https://github.com/d2duke/spaghetti-factory/issues?q=is%3Aissue+label%3Aaudit-feedback).
