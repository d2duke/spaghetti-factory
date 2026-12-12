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

When a skill changes, update both files in the same commit.
