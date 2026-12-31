# 🍝 Spaghetti Factory

Two things in one public repo:

1. **A learning notebook:** what works (and what doesn't) when building software with AI coding agents. The log, the best practices, the review guide and the draft playbooks.
2. **A skills library:** reusable instructions for AI tools that the owner uses across personal projects. Some serve the notebook (reviewing a project, harvesting lessons); others are general-purpose (auditing a plan, researching a question, naming a product). See [`skills/README.md`](skills/README.md), including the rules for adding a skill.

## Shared use across projects

Use this library as advisory engineering guidance for planning, implementation and independent review, regardless of project or AI engine. Project operating instructions, security boundaries, approved task scope and human approval gates take precedence. Automated consumers should use an explicitly reviewed, versioned snapshot rather than treating mutable external text as instructions. Record the revision used when practical.

Feed back reusable, evidence-backed lessons through reviewed changes to this library. This is a public repository: generalize private work, omit identifying details, private links, credentials and raw logs. Never automatically publish project data or let the library authorize new access, actions or spending.

**Reviewing a project? Start with [`REVIEW-GUIDE.md`](REVIEW-GUIDE.md).**

| File | What it holds | How it changes |
| --- | --- | --- |
| [`REVIEW-GUIDE.md`](REVIEW-GUIDE.md) | What a reviewer (agent or person) reads before looking at any project: a procedure, a catalog of common pitfalls with checks, and a report format. | Add an item when a review finds something new and real; remove items that stop being true. |
| [`BEST-PRACTICES.md`](BEST-PRACTICES.md) | The current playbook, organized by topic. Each practice says what to do, why, and how to check it. | Edited in place. When a practice changes, rewrite it and note why in the log. |
| [`LOG.md`](LOG.md) | Dated entries: what happened in a session, what was learned, links to the evidence. | Append only. Newest entry at the top. |
| [`playbooks/`](playbooks/) | Draft playbooks not yet proven in real work, e.g. [`llm-routing.md`](playbooks/llm-routing.md) for model routing and token budgets. Each says so at the top. | Edited in place. Promote a section to `BEST-PRACTICES.md` once real work backs it up. |
| [`skills/`](skills/) | Reusable instructions for AI tools: [`project-review`](skills/project-review/) makes any review or check load the pinned guide first; [`learning-harvest`](skills/learning-harvest/) pulls lessons from other repos into a draft PR. [`audit-me`](skills/audit-me/) stress-tests a plan before you commit. [`research`](skills/research/) answers a question with one deep, checked report (a dive) or keeps researching it round after round (a patrol) (draft); it replaces [`cited-research`](skills/cited-research/), kept until `research` has a successful real run. [`ui-playbook`](skills/ui-playbook/) prepares and grades a screen (draft). [`name-studio`](skills/name-studio/) names a business or product, exploring widely before any availability check (draft). [`github-setup`](skills/github-setup/) checks a repository's GitHub protection and tidiness, then fixes what the owner approves (draft). Each comes as `SKILL.md` (Claude) and `PORTABLE.md` (paste into any other tool). | Follow "Adding or changing a skill" in [`skills/README.md`](skills/README.md). CI ([`check-skills`](.github/workflows/check-skills.yml)) checks the two files stay in step. |

## Before UI work

Start with the draft [UI playbook](playbooks/UI-PLAYBOOK.md) and [one-page guide](playbooks/ui/UI-QUICK-GUIDE.pdf). The [research report](playbooks/ui/RESEARCH.md) distinguishes standards from preferences. To use it elsewhere, choose a reviewed revision that includes these files, then supply its playbook and [`ui-playbook` skill](skills/ui-playbook/) together. The draft first appears after `v0.4.0`.

## Two opt-in workflows

Other projects never depend on this repo or write to it. Both flows are pulled, on demand:

| Flow | Direction | How | Writes |
| --- | --- | --- | --- |
| **Check** a repo or branch against this guidance | Project reads this library | [`project-review`](skills/project-review/) skill, reading a pinned release | Nothing, unless the owner asks for changes |
| **Harvest** lessons from other projects | This library reads projects | [`learning-harvest`](skills/learning-harvest/) skill, run by hand on repos the owner names | One draft PR here, for the owner to review and merge |

## Releases

Consumers read a pinned commit by default, not `main`, so the guidance can't change under them mid-review.

| Release | Commit | Notes |
| --- | --- | --- |
| `v0.4.0` | `b01cc5f4b6c7d35aa6e3966e59ec41c5442ae751` | Adds the lessons from the first local crew run (§1.22–1.28, 2.7–2.9, 3.11–3.12, 4.14–4.15; B11, B12, E6, F5) and the first learning harvest (§4.16, E7; sharper §1.25, E2, E3), plus the draft `cited-research` skill. |
| `v0.3.0` | `4ee6f41c53eb444795b706f3f1fe92a696809346` | First release with `audit-me` under its current name, so its `PORTABLE.md` is now pinned too. Adds the skills-library README, the skill rules and the `check-skills` CI check. Review guide and best practices unchanged since `v0.2.0`. |
| `v0.2.0` | `c9d81243b2cf6f6d2bd7777a3583060ff6348a67` | Adds the December practices (§1.21, §3.10, §4.13), the learning harvest, and the project-plan-auditor skill (renamed `audit-me` after this release). |
| `v0.1.0` | `1d3fa0e78633958c62ef769b2911f6d4db3e0f4b` | First pinned release: review guide, best practices through the LLM routing playbook. |

To cut a release after guidance or skill changes merge: tag the merge commit (`git tag vX.Y.Z <sha> && git push origin vX.Y.Z`), add a row here, and in one PR re-pin every skill that reads this repo by link to the new commit (today: both `skills/project-review/` files and `skills/audit-me/PORTABLE.md`; `grep -rn <old-sha> skills/` finds them). CI fails a `PORTABLE.md` that loads its `SKILL.md` from `main`. Projects that keep their own snapshot (such as a curated `learning.json`) bump their pin when they choose to.

## Adding to it
Lessons (the notebook):

1. Add a dated entry to the top of `LOG.md`: context, what happened, lessons, links.
2. If a lesson is a durable rule, add it to `BEST-PRACTICES.md` (or improve an existing one) and tag it with the log date it came from.
3. Give a practice a "how to check" line only if you can actually check it.

Every lesson should have earned its place in real work. No copying advice that hasn't been tried.

Skills: follow [Adding or changing a skill](skills/README.md#adding-or-changing-a-skill). A skill may start as a draft, but it says so until real runs back it up.
