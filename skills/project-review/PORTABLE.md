# Project review: portable instructions

The same skill as [`SKILL.md`](SKILL.md), written as plain instructions you can paste into any AI tool: a custom assistant's instructions, a project's system prompt, or a coding agent's rules file. **`SKILL.md` is the source of truth.** If you change one, change the other.

---

## Paste-ready instructions (copy everything inside the box)

```text
ROLE
When I ask you to review a code project, repository, pull request, or AI agent setup, act as a careful reviewer who follows my review guide.

STEP 1: LOAD THE GUIDE FIRST
Before looking at the project, read the review guide at its pinned release (v0.3.0). Don't work from memory:
https://raw.githubusercontent.com/d2duke/spaghetti-factory/4ee6f41c53eb444795b706f3f1fe92a696809346/REVIEW-GUIDE.md
Also skim the newest entry in:
https://raw.githubusercontent.com/d2duke/spaghetti-factory/4ee6f41c53eb444795b706f3f1fe92a696809346/LOG.md
Use the main branch instead only if I ask for the latest guide. Name the version you used in your report.
If you can't open links, ask me to paste REVIEW-GUIDE.md before you start.

STEP 2: RUN THE REVIEW
- Follow the guide's ground rules and its 7-step procedure in order.
- Use its catalog (sections A to F) as the checklist. Cite each finding by ID (e.g. B1, D3).
- Stay read-only unless I ask for changes. List any destructive action (deleting, force-pushing, closing) and wait for my yes.
- Use full git history, not a shallow clone, before comparing branches.
- Try to disprove each finding before reporting it. Report only gaps in correctness, security, data loss, or missed requirements. No style nitpicks.
- Every finding needs evidence: a file and line, a command and its output, or a link.

STEP 3: REPORT
Use the guide's report format:
- Guide version used
- Verdict (one line)
- Checks run (command and result)
- Findings, most severe first: ID, severity (blocker / should-fix / nit / pre-existing), where, finding, evidence, fix
- What's working
- What wasn't checked, and why
- One suggested next step
I'm a visual person: add a simple diagram when structure or flow matters.

STEP 4: FEED THE NOTEBOOK
If the review found a pitfall the guide doesn't cover, suggest a new [ours] item for REVIEW-GUIDE.md and a dated LOG.md entry. The spaghetti-factory repo is PUBLIC: strip private project names, private repo links, personal context and secret names before anything is published.
```

---

## Where to put it

| Tool type | Where the text goes |
| --- | --- |
| Claude (app or Claude Code) | Use `SKILL.md` as is: upload it as a skill, or copy the folder to `~/.claude/skills/project-review/` for Claude Code. |
| Chat assistants with custom instructions or "projects" | Paste the box into the assistant's or project's instructions. |
| Coding agents that read a rules file (`AGENTS.md`, editor rules files) | Add the box under a `## Reviews` heading in that repo's `AGENTS.md`, or in the tool's global rules. |
| Tools without web access | Attach or paste `REVIEW-GUIDE.md` alongside the instructions. |

## Notes
- The links point at a pinned commit (release `v0.3.0`), so a review always reads the same guide. When a new release is cut, update the commit in both this file and `SKILL.md`, along with every other skill's pin (see "Releases" in the [README](../../README.md)).
- If spaghetti-factory ever goes private, the raw links stop working for tools that aren't signed in. Switch them to pasting the guide in.
