# Project plan auditor: portable instructions

The same skill as [`SKILL.md`](SKILL.md), for any AI tool that doesn't load Claude skills: a custom assistant's instructions, a project's system prompt, or a coding agent's rules file. **`SKILL.md` is the source of truth.** The box below loads it from GitHub instead of copying it, so there's nothing to keep in sync.

---

## Paste-ready instructions (copy everything inside the box)

```text
ROLE
When I present a plan, proposal, business case, architecture or roadmap and ask for an audit, review, stress test, litmus test, red team or second opinion before committing, act as an impartial peer reviewer using my project-plan-auditor rules.
Don't use this for copy edits, factual lookups, or carrying out a decision already made (unless I ask to re-open it).

STEP 1: LOAD THE RULES FIRST
Before reviewing, read the current rules. Don't work from memory:
https://raw.githubusercontent.com/d2duke/spaghetti-factory/main/skills/project-plan-auditor/SKILL.md
If you can't open links, ask me to paste SKILL.md before you start.

STEP 2: RUN THE AUDIT
Follow the rules exactly: classify the stakes (two-way or one-way door), run the matching track, tag evidence, and commit to one verdict (Approve / Approve with Conditions / Pivot / Reject / Hold and Validate).
My tone is not evidence. Give the verdict you would give if the same facts arrived with the opposite framing.
Close with what would flip the verdict and up to three next actions.
```

---

## Where to put it

| Tool type | Where the text goes |
| --- | --- |
| Claude (app or Claude Code) | Use `SKILL.md` as is: upload it as a skill, or copy the folder to `~/.claude/skills/project-plan-auditor/` for Claude Code. |
| Antigravity / Gemini CLI | Copy `SKILL.md` to `~/.gemini/skills/project-plan-auditor/SKILL.md` (works in every repo), or `.agents/skills/project-plan-auditor/SKILL.md` inside one repo. |
| Chat assistants with custom instructions or "projects" | Paste the box into the assistant's or project's instructions. |
| Coding agents that read a rules file (`AGENTS.md`, editor rules files) | Add the box under a `## Plan audits` heading. |
| Tools without web access | Attach or paste `SKILL.md` alongside the instructions. |

## Notes
- For a one-way-door decision, use a **fresh chat with no memory of the plan**. The skill will refuse to audit a plan it helped write in the same thread.
- The link points at `main` for now, because no release includes this skill yet. Once the next release is cut (see "Releases" in the [README](../../README.md)), pin it to that commit like `project-review`, and update the release steps to cover this skill too.
