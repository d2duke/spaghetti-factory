# Skills

Reusable instructions for AI tools. Each skill has its own folder:

| File | Use it with |
| --- | --- |
| `SKILL.md` | Claude (Agent Skills format: frontmatter with `name` and `description`, then instructions). Source of truth. |
| `PORTABLE.md` | Any other AI tool: a paste-ready block plus where to put it. |

| Skill | What it does |
| --- | --- |
| [`project-review`](project-review/) | Loads [`REVIEW-GUIDE.md`](../REVIEW-GUIDE.md) at the pinned release before reviewing or checking a project, branch, PR or agent setup, follows its procedure, and reports in its format. Read-only. |
| [`learning-harvest`](learning-harvest/) | Reads the repos the owner names (read-only), generalizes reusable lessons, and opens a draft PR here for the owner's privacy and accuracy review. Run by hand. |
| [`project-plan-auditor`](project-plan-auditor/) | Impartial peer review of a plan or proposal before you commit: matches depth to the stakes, tests the status quo and the strongest rival as hard as the plan, and commits to one verdict with what would flip it. v6, validated for reversible decisions only (see the 2026-12-12 calibration entry in [LOG.md](../LOG.md) and practice 1.21). |

When a skill changes, update both files in the same commit.

## Logging a real audit run

`project-plan-auditor` development is paused until real use shows where it's wrong. After an audit worth remembering (a verdict you disagreed with, a wrong track, a padded or over-long answer, or a call that later proved right or wrong), open an issue with the **Audit run feedback** template.

- Fastest path: in the same chat, ask the model to "log this run to spaghetti-factory using the audit feedback template".
- **This repo is public.** Describe the plan in one generic line and leave out employer, customer, pricing and people details.
- Come back and fill in **Outcome** once the decision has played out. Verdict versus outcome is the only signal that shows whether the auditor is right.
- Reopen development after five logged runs, or at the first wrong verdict on a one-way-door decision, whichever comes first.

All entries: [issues labelled `audit-feedback`](https://github.com/d2duke/spaghetti-factory/issues?q=is%3Aissue+label%3Aaudit-feedback).
