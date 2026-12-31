# Log

Newest first. Each entry: context, what happened, lessons (linked to [BEST-PRACTICES.md](BEST-PRACTICES.md)), evidence.

---

## 2026-12-31: First dive with the research skill; cited-research removed

**Context.** `cited-research` was kept until [research](skills/research/) had a successful real run. The first one was a full-depth dive on a market question: which jobs small businesses in one industry already pay for that one person could do better.

**What happened.**
- It ended **partial**, not complete. A tool limit of 20 web calls came before the skill's 25, and insurance, platform terms and how buyers choose suppliers went uncovered.
- It didn't back the lane an earlier AI chat had favored. Vendors already covered most of that job.
- The owner accepted the report, so `cited-research` is removed here. It remains in git history and in release `v0.4.0`.

**What went wrong.** The run notes first gave the wrong counts of searches and pages opened. They were corrected when the report was saved.

**Lessons.** None promoted. Candidates, to promote if later runs repeat them:
1. Count tool calls from the record at the end, not from memory.
2. When the call limit is below the skill's cap, say at the start which sub-question gets the least coverage.

**Evidence and limits.** One run, checked only by the assistant that wrote it. Pages were read through a summarizing tool, and most prices came from sellers. Patrol hasn't been run. Next: a dive whose check is done in a fresh chat.

---

## 2026-12-31: One research skill with two modes

**Context.** `cited-research` covered one-off questions. A separate standing-loop method, developed and reviewed privately across several AI tools, covered repeating research. The owner wanted one method with names that are easy to remember.

**What changed.** Added [research](skills/research/) with two modes. **Dive** is `cited-research`, revised. **Patrol** loads the owner's approved standing-loop method and lists the steps that must not be skipped; it doesn't copy the method. `cited-research` stays until `research` has a successful real run, then goes.

**What Dive took from the standing loop.** A tool check before starting; naming the decision and what would change it; up to three assumptions to test; a survey before splitting the question; separate checks for "does the source say this" and "what argues against it"; reading enough context to rule out a negation; who, how direct and how current for decision-critical claims; date, population and sample size for key numbers; counting origins rather than links; and a status plus numbered open questions that a patrol can pick up.

**What it left out, on purpose.** Charters, ledgers, standing roles, evidence schemas, sampling rules and scorecards. They cost more than a one-off question is worth.

**Lessons.** None promoted. This is a design change, not evidence.

**Evidence and limits.** Not yet run under this name, and reviewed only by the assistant that wrote it. The search caps and word counts are still starting guesses. The method's own isolation rule means a patrol may be blocked in a chat that can write to the owner's notes. Next: one full dive on a real question, with the check done in a fresh chat. `check-skills.py` passes.

---

## 2026-12-30: New draft skill, github-setup

**Context.** Projects here start light and gain protection only when somebody remembers. A diagnostic for an agent setup was expected to cover branch protection and branch cleanup, but it worked offline and never looked at GitHub.

**What changed.** Added [github-setup](skills/github-setup/): a read-only check of a repository's GitHub settings, workflows and branches, compared with one of three levels (light, protected, guarded), then only the changes the owner approves. It builds on practices 3.1 to 3.7 and adds the settings themselves.

**Checked against.** GitHub's documentation on [rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets), [plans](https://docs.github.com/en/get-started/learning-about-github/githubs-plans), [required checks](https://docs.github.com/en/enterprise-cloud@latest/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks), [secret scanning](https://docs.github.com/en/code-security/reference/secret-security/secret-scanning-scope), [environments](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments) and [secure Actions use](https://docs.github.com/en/actions/reference/security/secure-use); the OpenSSF [settings guide](https://best.openssf.org/SCM-BestPractices/github/) and [Scorecard checks](https://github.com/ossf/scorecard/blob/main/docs/checks.md); and the settings an existing agent-run repository already uses. Pages were read through a summarizing tool, some from copies up to about two months old.

**Where it departs from that advice, on purpose.** OpenSSF asks for one or two approving reviewers and up-to-date branches. For one person working with agents, a required approval can't be met, and the up-to-date rule reruns every open pull request after each merge. The skill uses 0 approvals plus required checks, and saves the rest for a second person.

**Lessons.** None promoted. Candidates, to promote if later runs repeat them:
1. When agents act as the owner's account, an admin bypass on a ruleset is a bypass for the agents too.
2. A cloud session may not be allowed to read some settings. Report those as not visible, not as off.
3. If another repository runs code from this one's default branch, a merge here is a deployment.

**Evidence and limits.** One read-only run on a private project. A separate reviewer tested the guarded branch delete on a scratch repository and found eight faults, now fixed, such as reading every 404 as "off". The steps that change settings or delete branches are untested. `check-skills.py` passes.

---

## 2026-12-28: New draft skill, name-studio

**Context.** An assistant-run naming process kept returning weak names: two-word mashups and obscure references. It checked domain availability on every idea before judging any of them, so availability was choosing the names.

**What changed.** Added [name-studio](skills/name-studio/): a naming skill that writes a brief first, explores separate creative territories, generates several hundred candidates, chooses on merit, stress-tests, and only then screens collisions, trademarks and domains. It is the first skill here with a `references/` folder, and rule 2 in [skills/README.md](skills/README.md) now allows one. The method draws on published naming-agency practice and on research into why language-model ideas converge; the sources are listed in the skill's `references/sources.md`.

**Lessons.** None promoted. Candidates from the first run, to promote only if later runs repeat them:
1. Filter on merit before availability. A check that runs first selects for whatever nobody else wanted.
2. Record what killed each past favourite. When a constraint changes, the favourite may be alive again.
3. Run slow checks (web searches) after cheap ones, and label anything dropped from memory rather than from a search.
4. Hand over the next step unasked. The first question after choosing was how to use and clear the choice.

**Evidence and limits.** One real run on 2026-12-28, by one assistant in one context: 10 territories, 623 raw names, 40 kept on merit, 9 checked for collisions, 7 left standing; the owner sent two to clearance. The run departed from the skill in four ways (no subagents, word banks from memory, collision checks on 9 of 40, a simulated cold read) and the skill was revised afterwards, so the revised steps are untested. No comparison against a bare prompt. No trademark screen ran, and the skill does not clear names. `check-skills.py` passes.

---

## 2026-12-28: One UI playbook from two drafts

**Context.** Two assistants each drafted UI guidance on the same day. The owner wanted one playbook and one skill.

**What changed.** The merged [UI playbook](playbooks/UI-PLAYBOOK.md) stays the base, because it had the stricter WCAG checks, the state tests and the grading rubric. The second draft added the reason generated screens converge, the concept, palette-job, typeface and hard-rule parts of the brief, gray-before-color layout, a landing-page pattern, prompt controls, response-time bands and a stack note. Its findings are folded into the [research report](playbooks/ui/RESEARCH.md) with their weaker evidence tags. The skill is renamed from `ui-design` to [`ui-playbook`](skills/ui-playbook/). The second draft's separate files were never merged.

**Lessons.** None promoted. Two independent runs agreeing is not a test on a real build.

**Evidence and limits.** The token starter's role pairs were recomputed and meet the stated contrast thresholds in both themes. `check-skills.py` passes. The one-page guide is unchanged and still matches the five steps. The second run's sources were self-checked only.

---

## 2026-12-28: Draft UI playbook and ui-design skill

**Context.** A first screen needs a clear task and product identity. A successful click test can still miss a covered label.

**What changed.** Added the [UI playbook](playbooks/UI-PLAYBOOK.md), [sourced findings](playbooks/ui/RESEARCH.md), [one-page guide](playbooks/ui/UI-QUICK-GUIDE.pdf) and [ui-design](skills/ui-playbook/) instructions. The skill reads the playbook from the same reviewed snapshot. The portable version carries the procedure until a release can be pinned.

**Evidence and limits.** Two retrospective checks with local samples informed the tests. A separate rehearsal with fictional kiosk notes caught a hidden label and premature success and withheld an unsupported score. The draft has no controlled evidence of better first attempts. For future runs, log the generic task, what the checklist caught or missed, rework and the eventual outcome. Keep private screens and project details out of this log.

---

## 2026-12-26: Release v0.4.0

**Context.** Reviews read a pinned release, so the lessons merged since `v0.3.0` weren't reaching them.

**What happened.** `v0.4.0` is the merge of the first learning harvest, `b01cc5f`. Both `project-review` files and `audit-me/PORTABLE.md` now pin it. The `audit-me` rules are unchanged since `v0.3.0`.

**Lessons.** None. A merged lesson changes nothing until it's released and the installed skill is updated.

**Evidence and limits.** `check-skills.py` passes, and no old pin is left in `skills/`.

---

## 2026-12-26: A late review of money-handling code (first learning harvest)

**Context.** A small paid web app was built quickly by agents. Its tests passed, but most of its recent changes had no recorded separate review. Before the first customer, a separate read-only review went through the code that handles payments and customer data.

**What happened.**
- The test suite was fully green (about 250 tests). The review still found real defects, each reproduced with stand-ins for the outside services. Three are now fixed and merged:
  - a refund that arrived before its purchase was dropped, so the purchase later counted as paid;
  - a success response holding only errors was read as an empty last page, so a job could finish with records missing;
  - two open tabs could each start a checkout that could be paid.
- Each fix came with tests that failed on the old code.
- The guide already had the ideas behind the second and third (`E2`, `E3`), but its checks didn't name those cases. Nothing in it covered the first.

**Lessons.** New: 4.16 and review guide E7. Sharper: 1.25, E2, E3. The main one: a test for each step doesn't test the sequence.

**Evidence and limits.** Generalized from private PRs and CI runs. One project and one review, all tested with stand-ins, never against the live services. The new checks haven't yet been used to find a problem in a second project.

---

## 2026-12-22: New draft skill, cited-research

**Context.** The library could audit a plan and review a build, but had nothing for finding out what's true first. A public deep-research agent template covered the basics: decompose, search, read, synthesize, check citations.

**What happened.**
- `cited-research` keeps the template's five steps and drops its vendor-specific model and tool settings (1.17).
- Borrowed from `audit-me` and `project-review`: depth by stakes, evidence tags, ignoring how the request is framed, treating sources as data, and saying what would change the answer.
- Applied from the playbook: caps on searches (1.12), one pass before parallel agents (1.1), failures reported as failures (1.18), and a separate check against the sources (1.4, 1.24).
- Borrowed from Anthropic's [write-up of its research system](https://www.anthropic.com/engineering/multi-agent-research-system): start broad then narrow, scale effort to the question, and give each parallel agent clear boundaries.
- After one test run, added a **[verified, part read]** tag.
- Changed from the template: "read every source in full" became "open what key claims rest on, and say if you read only part", which is a rule a run can actually meet.

**Lessons.** An evidence tag has to show how much of a source was read. In the test run, "verified" hid that one key study was only partly read; the run notes were the only place that said so.

**Evidence and limits.** One full-depth run on a broad market question, in the same chat that wrote the skill, so it's a weak test. It surfaced a source conflict and marked vendor claims as claims. It was self-checked, with no bare-prompt control. The search caps and word counts are starting guesses. Next: run a few real questions with the skill and with a bare "research this" prompt in separate fresh chats, then compare citation errors, missed counter-evidence and cost (1.21).

---

## 2026-12-12: project-review borrows verdict and evidence rules from audit-me

**Context.** `project-review` had a strong checklist but a free-form verdict and one depth for everything. `audit-me` had already worked through both problems for plans.

**What happened.**
- `project-review` now picks a short or full review by what's at stake, tags evidence as verified, claimed or inferred, ignores how the request is framed, treats project text as data, and says that finding nothing is a valid result.
- It commits to one verdict (Ready, Ready after fixes, Not ready, Can't tell yet) and names what would change it. A blocker must be verified and say what goes wrong.
- Left out on purpose: comparison tables, kill criteria and pre-mortems. They help decide whether to build something, not whether it was built well.
- The new rules live in the skill, not in `REVIEW-GUIDE.md`, so the pinned guide is unchanged.

**Lessons.** None yet. This is a design change, not evidence.

**Evidence and limits.** Untested on a real project. Next: review one project with the skill and with a bare "review this repo" prompt in separate fresh chats, then compare real problems found and false alarms (1.21).

---

## 2026-12-12: No personal names in public skills; the skills check runs on every PR

**Context.** The status audit found the owner's first name in two public skill descriptions (`project-review`, `learning-harvest`), and `main` had no branch protection.

**What happened.**
- Both descriptions now say "the owner" instead of a first name. Skills are installed in the owner's account, so the name added nothing a model needed.
- The `check-skills` workflow now runs on every pull request, not only ones that touch skill files, so it can be a required check on `main` without blocking unrelated PRs forever.
- `check-skills` no longer asks for a `PORTABLE.md` change when only a `SKILL.md`'s frontmatter changed: the description is Claude-only metadata and each `PORTABLE.md` has its own trigger wording.

**Lessons.** A required status check that's filtered by path never reports on PRs outside that path, and those PRs wait on it indefinitely; drop the filter or skip inside the job. A drift check that's stricter than the rule it enforces pushes people to make filler edits; scope it to what actually has to stay in step (2.6).

**Evidence and limits.** `check-skills.py` passes on the frontmatter-only change and still fails when a `SKILL.md` body changes without its copied `PORTABLE.md`.

---

## 2026-12-12: Release v0.3.0 pins every skill

**Context.** The status audit found `audit-me`'s `PORTABLE.md` loading its rules from `main`, because `v0.2.0` only had the skill under its old name, and the release steps only re-pinned `project-review`.

**What happened.**
- Release `v0.3.0` is tagged at `4ee6f41` (the merge of the skills-library README and the `check-skills` check), the first release with `audit-me` under its current name.
- `audit-me/PORTABLE.md` and both `project-review` files now pin that commit. The guide and best practices are unchanged since `v0.2.0`, so reviews read the same guide.
- The README release steps now say to re-pin every skill that reads this repo by link, with a `grep` to find them.
- `check-skills` now fails a `PORTABLE.md` that loads its own `SKILL.md` from `main`, and leaves that self-link out of the "same pin in both files" comparison, since a skill can't name the commit it was released in.

**Lessons.** A pin needs a release that contains the thing pinned, so a rename restarts the clock. A release step that names one file goes stale as soon as a second file needs the same step; name the rule and give the search that finds every case (2.6).

**Evidence and limits.** `check-skills.py` passes on this change and fails on `audit-me` reading `main` and on a stale pin left in one file. Consumers who copied the old `audit-me` box keep reading `main` until they paste the new one.

---

## 2026-12-12: The repo becomes a skills library too

**Context.** A status audit of this repo against its founding README (a two-file notebook of AI-coding lessons) found the core rules intact, but the repo had grown into a library of skills used across personal projects, including a general-purpose one (`audit-me`) outside the original scope.

**What happened.**
- The README now states both purposes: the learning notebook and the skills library.
- `skills/README.md` gained rules for adding or changing a skill: public-safe and general, one folder with `SKILL.md` and `PORTABLE.md`, both changed together, listed, marked draft until proven, logged, installed in Claude, pinned once released.
- The repo hand-synced each skill's two files while teaching practice 2.6 (generate variants, check drift in CI). A small CI check (`scripts/check-skills.py`) now enforces the structural rules and fails a PR that changes a `SKILL.md` without its copied `PORTABLE.md`.
- The audit also found missing log entries for the harvest flow, the `audit-me` move and rename, and the `v0.2.0` release. Recorded here rather than back-dated: those changes are described in PRs #5 to #8.

**Lessons.** Run the guide on the library itself (4.9): it caught the repo not following its own 2.6 and 4.8. Purpose statements drift as quietly as code; re-read the README when a new kind of content arrives.

**Evidence and limits.** The check was tested by breaking a skill on purpose (wrong name, missing file, mismatched pin, one-sided edit); each failure was reported. It checks structure and pairing, not whether a hand-written `PORTABLE.md` says the same thing as `SKILL.md`; that still needs a reader.

---

## 2026-12-12: Draft LLM routing playbook

**Context.** A planning conversation with an AI assistant produced a four-tier routing plan (subscription, mid, fast, background) plus cost guardrails for spending flat-rate and included API capacity before paying per token.

**What happened.** Saved it as [`playbooks/llm-routing.md`](playbooks/llm-routing.md), marked as a draft. The claim that Max plans include monthly API credits for `claude -p` and the Agent SDK was checked against Anthropic's docs and holds. Model names and per-token prices were not verified.

**Lessons.** None yet. This is a plan, not evidence. Log what happens when it's tried, then promote what works to `BEST-PRACTICES.md`.

---

## 2026-12-12: Cross-model skill calibration and tone-invariance testing

**Context.** Built and iterated a reusable peer-review skill for project plans across four different AI models (v1 through v6), aiming to neutralize both LLM sycophancy and performative cynicism.

**What happened.**
- Four-model adversarial review converged on core structure (stakes-based tracks, evidence tagging, blind-vs-seen modes, and banned composite totals).
- A 2×2 calibration suite (positive vs. negative net hours × enthusiastic vs. skeptical sponsor tone, run in isolated fresh chats with the scoring key withheld) exposed a subtle failure in v5: every error was in the anti-plan direction (one model rejected a winning plan when the sponsor sounded enthusiastic while approving the identical math under skeptical framing; another conditioned winning plans).
- A bare no-skill control passed the simple two-way-door cases, showing that v5's anti-sycophancy framing degraded baseline accuracy until v6 added explicit tone-invariance ground rules, required math before the verdict, split `Pivot` from `Reject`, and treated timeboxes as next actions rather than conditions.
- Duplicate skill copies (repo root vs. workspace `.agents/skills/` copy) also highlighted the need for a single source of truth or sync check (→ `2.6`).

**Lessons.** Test decision skills empirically with a 2×2 tone-invariance matrix and a bare no-skill control, not just peer review. Put math before the verdict and separate `Pivot` from `Reject`. See practices 1.21 and 2.6.

**Evidence and limits.** Generalized from private skill-calibration runs across four models (16 test issues, single run per cell on two-way-door cases). The full one-way-door workflow and automatic trigger precision remain untested in live calibration runs. The skill itself (v6) now lives in [`skills/audit-me/`](skills/audit-me/); real-use feedback is logged with the **Audit run feedback** issue template (see [`skills/README.md`](skills/README.md#logging-a-real-audit-run)).

---

## 2026-12-07: First local, no-remote run of the agent crew

**Context.** The planner / builder / reviewer crew was run entirely locally (no GitHub issues or PRs) to build a release of a data-to-presentation analytics plugin. A read-only orchestrator chat sequenced the work; parallel lead chats ran batches from written briefs. 22 lead chats and about 180 subagent runs over four days.

**What happened.**
- 146 commits; the check suite grew from 137 to 194 checks and passed at every merge to main; the release was packaged.
- Cost split (estimated from transcript tokens at list prices): builder about 49%, lead chats about a third, reviewer about 4%, planner about 2%. Two builder runs, each handed a whole verifier fault report, took about 600 and 300 turns.
- The reviewer said "ready" on synthetic fixtures; an independent verifier that recomputed every figure in a real output then found 15+ faults. Code review cannot catch that class of fault.
- A read-only orchestrator that checked git, not reports, caught a "merged" claim with nothing merged, stale report lines, and a lead chat running on a smaller model than intended.
- Repair budgets (two passes per item, stop on a third) held for 6 of 8 items in an overnight run.
- About 80 avoidable tool errors: the wrong Python interpreter (missing packages), git root vs. parent folder confusion, shell quoting of inline scripts, permission refusals for the project's own check commands, and blocked sleep-polling.
- Parallel-chat slips: a chat started before its prerequisite batch reached main; a test chat edited the text it was grading mid-test; an instruction was pasted into the wrong chat. A reviewer's nit list existed only in a transcript.
- "Never merge" was broken several times on a human's in-chat say-so, because local mode had no defined merge procedure.
- Release-time security review caught a pickle-based cache (unsafe deserialization) and a leftover demo slide inside a shipped binary template. A de-identification pass found names left in speaker notes, a source filename and dated knowledge files.
- One output was proven clean, then shared-library fixes landed and it was never rebuilt or re-verified on the new main.
- An input-flexibility audit found the analysis silently dropped any time window outside its hardcoded defaults.
- A separate usage audit of earlier sessions found the most expensive model took most of the spend, about two thirds of it on work a cheaper model handled equally well, and polling took half of one long session's cost.

**Lessons.** 1.22–1.28, 2.7–2.9, 3.11–3.12, 4.14–4.15; review guide B11, B12, E6, F5. The biggest:
1. **Recompute the output, not just review the code.** (1.24)
2. **Review is cheap; small builder tasks are what save money.** (1.22, 1.25)
3. **Local mode needs its own rules:** worktrees, preconditions, a merge procedure, state in files. (2.8, 3.11, 3.12)
4. **Write the environment down once;** most tool errors were the same five mistakes. (2.9)

The usage audit is first real evidence for the draft [`playbooks/llm-routing.md`](playbooks/llm-routing.md) (→ 1.27).

**Evidence and limits.** Generalized from private work: commit log, check outputs, batch reports, verifier reports and session transcripts were inspected. Cost figures are estimates from token counts and should be read as proportions, not as a bill. Private details remain in the originating project.

---

## 2026-12-01: De-risking paid API features and catching unanchored `.gitignore` rules

**Context.** Built a $0-API web foundation for a social-graph audit tool in three bounded crew slices (`Atlas → Forge → Sentinel`) before adding multi-user OAuth and paid billing, and resolved a fresh-clone build failure.

**What happened.**
- An unanchored `cache/` rule in `.gitignore` (intended for a root data folder) also matched `src/cache/`, leaving two source files untracked on the owner's machine so a fresh clone failed to compile. Anchoring `/cache/`, `/data/`, and `/output/` to the repo root fixed it without exposing private data.
- Early pricing math assumed discounted owner-only API rates ("Owned Reads") that do not apply when third-party clients run audits; switching the public pricing model to Standard client rates and building the $0-API local-archive tier first (66/66 offline tests, `$0` API spend) validated the foundation before committing to paid OAuth/Stripe integration.

**Lessons.** Anchor root-only `.gitignore` directory rules with a leading `/` and verify builds on a fresh clone. Verify end-user vs. owner-only API rate tiers before pricing paid features, and build the $0-API path first in bounded slices. See practices 3.10 and 4.13.

**Evidence and limits.** Generalized from private project decision logs, `.gitignore` diffs, and offline test runs. Private repo names, links, and raw cost figures remain in the originating project.

---

## 2026-11-26: From simulated checks to live agent execution

**Context.** A reusable AI engineering crew was exercised in consumer projects and then installed to work on its own repository. The aim was to prove real agent handoffs without weakening independent verification or human approvals.

**What happened.**
- A bounded repair exercise demonstrated a reviewer requesting a correction, a builder repairing the same PR, and a second reviewer run inspecting the repaired revision. The test PR was not merged.
- Offline tests and integration CI passed, but the first self-hosted planner workflow failed in a separate publication job. The planning job had run successfully and correctly returned a structured hold after detecting overlapping work. The publisher failed while fetching a private action archive. The successful job had repository contents read access; the failing job did not. A minimal read-only correction passed offline CI; live recovery was not yet established at the time of this observation.
- Security review exposed gaps in trusting a builder-reported starting revision and in binding verification and handoffs to the intended commit. Corrections and negative-path tests were prepared before installation. A documentation-only pilot restricts the actual changed paths and preserves trusted verification policy; offline validation is not a live security proof.
- Repository protection could be configured but was initially unenforced because of account-plan limits. The owner resolved the entitlement issue and checked the actual protection state.
- An installation helper assumed a JSON command-line utility was installed. Its absence stopped setup; direct CLI commands recovered the missing labels, and the resulting label list verified the outcome.

**Lessons.** Verify the live environment and each job's required access, not just syntax or simulated logic. Separate a valid agent hold from a failed publication. Bind checks and verdicts to an independently authorized commit. Protect self-hosted verification infrastructure. Check setup dependencies and actual enforcement of account-level rules. Use a fresh reviewer, not a second pass by the author, for independent code review. See practices 1.4, 1.15, 1.18, 3.6, 3.7, 4.10–4.12 and review checks A7, C14, D10–D11.

**Evidence and limits.** These are generalized observations from private engineering work: actual workflow job conclusions, archive-download failure, successful planning output, test results, repository protection state and CLI output were inspected. Private source links and logs remain in the originating project, not in this public notebook. The archive permission diagnosis remains a hypothesis until a live retry succeeds. No claim of a completed self-hosted loop is made.

**Decision.** Adopt this repository as a shared learning library across projects; apply its guidance through reviewed versions and never publish private project evidence automatically.

---

## 2026-11-22: A reusable, engine-neutral agent crew

**Context.** Yesterday's prototype kit worked only with one AI vendor and was copied into each project. The goal: one private shared repo that every project calls, where any agent can run on Claude, Codex or Gemini, plus a Claude-specific version.

**What we built.**
- A shared repo holding three plain-text roles (planner, builder, reviewer), a run contract and JSON answer schemas.
- Composite GitHub Actions: AI runs in read-only jobs; separate steps with no AI do every GitHub write.
- Per-project engine choice in one config file.
- A Claude Code plugin generated from the same roles.
- A dashboard showing which engine runs each agent.
- 18 unit tests and 7 end-to-end simulations with stand-in AIs and a fake GitHub CLI. CI adds actionlint and shellcheck.
- **Not yet run live with a real AI.**

**What happened along the way.**
- The project's earlier cleanup PR merged, and the follow-up check passed: the data job reused the previous run's snapshot and no bot commit followed.
- Reading the three vendor actions at their pinned versions changed the design (→ 4.5).
- Mutation testing exposed a test that passed for the wrong reason (→ 4.7, `B10`).
- Running the review guide on the new tooling found two trust-boundary issues, documented before release (→ 4.9).
- The agent's environment refused tag pushes and repo-settings changes, so they became owner steps (→ 1.20).

**Lessons.** 1.16–1.20, 2.6, 3.9, 4.5–4.9; review guide `B10`, `C12`, `C13`, `D8`, `D9`. The biggest:
1. **Separate thinking from writing.** The AI only reads; a plain step writes. (1.16)
2. **Make the engine a setting.** One neutral contract, thin vendor adapters. (1.17)
3. **Failure must never look like success.** (1.18)
4. **Read the source, rehearse locally, then break it on purpose.** (4.5–4.7)

**Open threads.**
- Owner steps: allow cross-repo access to the shared repo's actions, and push the `v0.1.0` and `v0` tags.
- First live loop with a real AI, then log what breaks and cut `v1`.
- Rewrite the project's install handoff to use the shared repo instead of the zip kit.

---

## 2026-11-21 (evening) — Portable review skill

Saved the `project-review` skill to [`skills/project-review/`](skills/project-review/) in two forms: `SKILL.md` (the Claude version, copied from the saved skill) and `PORTABLE.md` (a paste-ready block for other AI tools, with raw links to the latest guide). **Lesson:** keep tool-specific wrappers thin and point them at one shared source (`REVIEW-GUIDE.md`), so switching AI tools never forks the knowledge.

---

## 2026-11-21 (evening) — A review guide for future reviews

**Context.** The playbook says how to build. Reviews need something different: a list of the pitfalls AI-written code and agent setups commonly hit, each with a concrete check, that a reviewing agent reads *before* looking at a project.

**What we did.** Added [`REVIEW-GUIDE.md`](REVIEW-GUIDE.md): ground rules, a 7-step procedure, a 42-item catalog in six areas (verifying state, AI-written code smells, agent architecture, GitHub Actions security, data and integrations, docs and status) and a report format. Items are tagged **[field]** when they're widely documented elsewhere (reward-hacked tests, slopsquatting, the lethal trifecta, Actions script injection and unpinned actions, bloated instruction files) and **[ours]** when they come from this log.

**Lessons.**
1. A good review guide is a checklist of *checks*, not advice. Every item names a command or something specific to look at.
2. Reviewers over-report when asked for gaps. The guide limits findings to correctness, security, data loss and missed requirements.
3. Check a repo's visibility before publishing to it. This repo is public, so the first log entry was rewritten without private project details. → `E5`

---

## 2026-11-21 — Reviewing a side project's build workflow; designing an agent crew; repo cleanup

**Context.** A private side project (a TypeScript data pipeline run with GitHub Actions) had grown an "architect" planner (an LLM call in GitHub Actions that writes a worker brief) and a "durable claim" system (immutable Git tags as task locks). The goal was a full-circle, automated loop with a coding agent. I wanted named agents, a way to *see* them work, and something reusable across projects instead of rebuilding each time.

**What we found.**
- Strong foundations: human approval gates, evidence-based status words, issues as handoffs, a planner that can say "hold."
- The loop wasn't closed. The brief → claim → coding handoff was still manual.
- The claim system (~110 lines plus race tests) had never been used: zero claim tags existed. → 1.7
- No `AGENTS.md`/`CLAUDE.md`, an empty README, and 25 docs. Three long docs were pasted into every planner prompt. → 2.1, 2.2
- 13 branches: 7 merged leftovers, 3 superseded (their content had already reached `main` through a later PR), 1 holding unique notes, and 2 with open PRs. Stale branches made the planner see false overlaps. → 3.2
- Two workflows committed reports to `main` after every merge (25 of 131 commits), so every branch fell behind immediately. → 3.5

**What we built.**
- **Agent Crew Kit** (reusable): three named agents (🧭 Atlas plans, 🔨 Forge builds, 🛡️ Sentinel reviews) as Claude Code subagent files, label-driven GitHub workflows on `anthropics/claude-code-action`, an `AGENTS.md` template, an issue template, a label setup script, an installer (`./install.sh <repo>` or `--global`), a Mission Control dashboard (live or demo) and a terminal status view. Tested: dashboard in demo and live modes with real repo data at phone and desktop widths, unit tests for the status logic, the installer on a scratch copy, the planner's snapshot step against the real repo. **Not yet run live in GitHub Actions.**
- **Project cleanup PR:** workflows publish to run summaries and artifacts instead of committing, the data-collection job carries its snapshot between runs as an artifact (with a committed baseline as fallback), parked notes from a leftover branch moved into `main`, a stale doc link was fixed, and the handoff doc gained an update log plus an outstanding-actions checklist.
- Ten stale branches deleted, with their last SHAs recorded in the cleanup PR. Auto-delete of head branches turned on.

**Lessons.** 1.1–1.15, 2.1–2.5, 3.1–3.8, 4.1–4.4. The biggest ones:
1. Before building orchestration, look for the off-the-shelf version. The missing "dispatch a coding agent" step already exists as a GitHub Action. (1.13)
2. Build for the concurrency you have, not the concurrency you imagine. (1.7)
3. Verify state after every destructive command. A shallow clone gave wrong counts, and a delete script reported success while every push failed. (3.3, 3.4)
4. Generated reports belong in Actions artifacts, not in commits to `main`. (3.5)

**Open threads.**
- Merge the cleanup PR, delete the last leftover branch, and close out the two open PRs (tracked in that project's milestone checklist).
- Then install the agent crew: retire the custom planner and claim workflows, remove the planner's now-unused API key secret, and close the planner's tracking issue.
- Watch the first live crew runs and log what breaks.
