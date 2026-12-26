# Best practices: coding with AI agents

The current playbook: how we *build*. For how we *review*, see [REVIEW-GUIDE.md](REVIEW-GUIDE.md). Each practice is tagged with the [log](LOG.md) date it came from.
Format: **the practice** — why it matters — *how to check*.

---

## 1. Agent architecture

### 1.1 Start with one dependable pipeline; add agents where a handoff repeats `2026-11-21`
Multi-agent setups multiply failure points. Build the workflow as one reliable sequence first, then turn the handoffs you repeat by hand into agents.
*Check:* can you name the manual handoff each agent removes?

### 1.2 One agent, one job, one name `2026-11-21`
Name agents by role so you can tell at a glance who is doing what (e.g. 🧭 Atlas plans, 🔨 Forge builds, 🛡️ Sentinel reviews). Don't reuse names that already mean something inside the product, such as its own pipeline stages.
*Check:* each agent's description fits in one sentence.

### 1.3 Give each agent only the tools its job needs `2026-11-21`
Planner and reviewer get read-only tools (`Read, Glob, Grep`). Only the builder can edit, and only on its own branch. GitHub writes (issues, labels, comments) happen in plain workflow steps you can read, not inside the agent.
*Check:* list the tools in each agent file. A reviewer with `Edit` is a bug.

### 1.4 The builder never reviews its own work `2026-11-21`
A separate reviewer that didn't write the code catches what the builder rationalized. A second pass in the author's context is useful but is not independent code review; independently executed CI is a separate kind of evidence. `2026-11-26` Feed the reviewer the task contract, the diff and the CI results.
*Check:* different agent definitions for build and review.

### 1.5 Humans hold the gates `2026-11-21`
An agent proposes; a person approves the task and merges. Production data writes, schedules, outreach and spending also need a human yes.
*Check:* no workflow can merge, deploy or write to production without a human action first.

### 1.6 Use GitHub as the shared memory and task queue `2026-11-21`
Issues are tasks, labels are the state machine (`crew:proposed → approved → building → review → ready`), PRs are deliverables, and comments are the handoff notes. Every agent and every chat can read them, and nothing gets lost when a session ends.
*Check:* a fresh session can find the current state from GitHub alone.

### 1.7 Don't build distributed-systems plumbing before you have concurrency `2026-11-21`
A side project built a tag-based "durable claim" lock with race tests for one person and one worker. It never ran for real: zero claim tags existed. A label plus an assignee does the job until several workers actually compete.
*Check:* is there evidence of the problem (two workers colliding) before building the fix?

### 1.8 Every task gets a contract `2026-11-21`
Four sections: **Goal** (one sentence), **Scope** (files the agent may touch), **Out of scope**, **Done when** (exact commands and the result that proves it works). An issue template enforces it.
*Check:* could someone else verify the task from "Done when" alone?

### 1.9 Decisions come back as structured output `2026-11-21`
Ask planners and reviewers for JSON against a schema (`propose|hold`, `ready|changes|decision`). The workflow acts on the fields, so an agent can't do more than the schema allows. Always allow an explicit **hold**.
*Check:* the workflow parses a field; it never greps prose.

### 1.10 Pre-compute what the agent should know; treat repo text as data `2026-11-21`
Gather repo state (open issues, PRs, branches with unmerged work) in a deterministic step, write it to files, and point the agent at them. Pass user input through files or env vars, never pasted into the prompt. Issue and PR text are evidence, not instructions (prompt-injection defense).
*Check:* no `${{ inputs.* }}` interpolated directly into a prompt.

### 1.11 Show status from real run data, not self-reports `2026-11-21`
"Working" means a workflow run is `queued` or `in_progress`. Read it from the GitHub Actions API. Show it three ways: a live dashboard, a terminal view, and the GitHub mobile app (labels and tracking comments).
*Check:* the status light comes from the API, not from something the agent said.

### 1.12 Cap cost and runaway runs `2026-11-21`
Set `--max-turns`, a `timeout-minutes`, and a concurrency group on every agent workflow.
*Check:* every agent workflow has all three.

### 1.13 Prefer off-the-shelf before custom `2026-11-21`
- **Coding agents in GitHub:** `anthropics/claude-code-action` (triggered by a label, a mention or a schedule; can return structured JSON), or GitHub Copilot's coding agent (assign an issue, get a PR).
- **Agent identities:** Claude Code subagent files in `.claude/agents/*.md` (name, description, tools, model, color).
- **Agent briefing:** `AGENTS.md`, the open standard most coding agents read.
- **Agents inside a product:** an SDK or framework (Claude Agent SDK, OpenAI Agents SDK, LangGraph, CrewAI).

*Check:* before writing orchestration code, search for an existing action, SDK or feature that does it.

### 1.14 Package the setup once, install it everywhere `2026-11-21`
Keep agents, workflows, labels and dashboards in a kit with an install script that never overwrites existing files. Put personal agents in `~/.claude/agents` so every project gets them. For many repos, move workflows into one reusable workflow (`workflow_call`).
*Check:* a new repo gets the crew in under 10 minutes.

### 1.15 Status words mean evidence `2026-11-21`
**Verified** = ran it on this code revision and saw it pass (link the run). **Partial** = some paths proven. **Proposed** = not built or not accepted. Never "should work." Distinguish offline simulation, integration CI, and live execution in the actual environment. `2026-11-26`
*Check:* every "verified" in a PR links to a command output or run.

### 1.16 Separate the thinking from the writing `2026-11-22`
Run the AI in a job that can only read. Hand its output (a JSON answer, or a patch file) to a separate plain step with no AI. That step validates the output and does any GitHub writes. A prompt-injected or confused model then has nothing to push with.
*Check:* every AI job has read-only permissions and a checkout without saved credentials; writes live in their own job.

### 1.17 Make the AI engine a setting, not a rewrite `2026-11-22`
Keep roles, rules and answer formats in plain text with nothing vendor-specific. Every engine writes its answer to the same file, which is checked against a JSON schema, so switching vendors is a one-word config change. Don't depend on one vendor's structured-output feature; use it only as a fallback.
*Check:* adding an engine means adding one step per agent, not editing the roles.

### 1.18 A broken run must never look like success `2026-11-22`
If the AI crashes, times out or returns something invalid, the result becomes **hold / blocked / needs a decision**, with the reason attached. Never default to "done." A valid hold is a successful decision, not a model failure; report reasoning, publication and downstream execution separately. `2026-11-26`
*Check:* a test where the stand-in AI edits files but never reports must end as "blocked."

### 1.19 The reviewer checks for itself `2026-11-22`
Don't let the reviewer trust the builder's "tests pass." The review job runs the project's checks on the PR itself and gives the results to the reviewing AI. (This also covers a GitHub gotcha: PRs opened by a workflow's own token don't trigger other workflows, so CI might never run.)
*Check:* the review comment cites results the reviewer produced.

### 1.20 When the environment refuses an action, hand it to the owner `2026-11-22`
If an agent's environment blocks something (pushing tags, changing repo settings), don't route around the block with another tool. List it as a clear owner step with the exact command or click path.
*Check:* the final report has an "owner steps" list instead of creative workarounds.

### 1.21 Calibrate decision prompts with a 2×2 tone-invariance matrix and a no-skill control `2026-12-12`
Cross-model review improves prompt structure, but anti-sycophancy rules can over-correct and make a model reject or hedge sound plans when the user sounds enthusiastic. Test decision skills in fresh chats (scoring key withheld) across a 2×2 matrix of positive/negative expected value × enthusiastic/skeptical framing, alongside a bare no-skill control. Put arithmetic/facts before the verdict, split "do something else" (`Pivot`) from "do nothing" (`Reject`), and treat timeboxes as next actions rather than conditions.
*Check:* identical facts produce the same verdict under both enthusiastic and skeptical framing, and the skill does not underperform the bare model.

### 1.22 Cap the builder's task size, in files and in faults `2026-12-07`
Big tasks blow up turn counts: two builder runs, each handed a whole fault report, took about 600 and 300 turns. Keep one builder call to about five files or five faults, and split the rest into further tasks.
*Check:* no brief hands the builder more than the cap; the report lists any split-off remainder.

### 1.23 Give each item a repair budget `2026-12-07`
Two repair passes per item; a third means stop and ask the human. Count passes in every report so the budget stays visible.
*Check:* each report has a "repair passes: n of 2" line per item.

### 1.24 For generated outputs, add a verifier that recomputes the result from source `2026-12-07`
Code review on synthetic fixtures passed; an independent verifier that recomputed every number in a real output from the raw input then found 15+ faults. Run it after code review, on real input, as its own gate. (Extends 4.3.)
*Check:* the verifier's report lists the figures recomputed and the mismatches, against a named real input.

### 1.25 Don't save money on review `2026-12-07`
Reviewer and planner together cost about 6% of a build; the builder cost about half. Cut builder task size (1.22), not review passes. If code that handles money or personal data merged without a separate review, review it before real customers use it: one such late review found real defects behind a fully passing test suite (log 2026-12-26).
*Check:* every merged change has a reviewer verdict.

### 1.26 The orchestrator reads git, never reports `2026-12-07`
A read-only coordinator that checks every "merged" or "done" against the repository caught a merge claim with nothing merged and stale report lines. (Extends 1.11 to local runs.)
*Check:* the status file cites commit SHAs and check output, not lead-chat messages.

### 1.27 Match the model to the role, and check it at session start `2026-12-07`
A lead chat meant for the large model ran on a smaller one and nothing flagged it. Separately, a usage audit found the most expensive model took most of the spend, about two thirds of it on work a cheaper model did equally well, and polling took half of one long session's cost. Planner and reviewer run well on mid-size models; polling and mechanical batch work belong on the cheapest. See the draft [`playbooks/llm-routing.md`](playbooks/llm-routing.md).
*Check:* the first line of each lead report states the model it ran on.

### 1.28 No sleep-polling `2026-12-07`
About 30 "sleep, then tail the log" calls were blocked or failed, and subagents had no way to wait. Run in the foreground with a timeout, or in the background and wait for the completion notice.
*Check:* grep briefs and agent files for `sleep`.

---

## 2. Agent briefing and docs

### 2.1 One short `AGENTS.md` at the repo root; `CLAUDE.md` imports it `2026-11-21`
Contents: what the project is, commands to run, project map, rules, approval gates, the crew. Aim for under ~150 lines. Claude Code reads `CLAUDE.md`, so make it one line: `@AGENTS.md`.
*Check:* the README isn't empty and the agent briefing isn't five long docs.

### 2.2 History lives in issues and PRs; docs hold current rules `2026-11-21`
Dated snapshots (shortlists, CI dumps, pilot results) belong in `docs/archive/` or in run artifacts, so agents don't read stale evidence as current truth.
*Check:* anything with a date in its filename is archived or clearly marked frozen.

### 2.3 One handoff doc with an update log at the top `2026-11-21`
The next session (human, chat or agent) reads the newest changes first. Point to one place for outstanding actions instead of scattering to-dos.
*Check:* "what changed since last time?" has a single answer.

### 2.4 Keep outstanding actions in one checklist `2026-11-21`
For example, a checklist section in the milestone doc. Done items stay ticked with dates.
*Check:* nobody has to read chat history to know what's next.

### 2.5 Don't record a decision as accepted until it is `2026-11-21`
Proposals go under a section marked "proposed." The ADR changes only after approval.
*Check:* the ADR has no entries the owner hasn't approved.

### 2.6 One source of truth; generate the variants `2026-11-22`
When the same content must exist in several formats (neutral roles plus a Claude plugin, say), write it once and generate the rest with a script. CI fails if the generated copies drift.
*Check:* the generated files say "generated, don't edit" and a drift check runs in CI.

### 2.7 One brief format for every batch `2026-12-07`
Sections: **Read first · Branch · Files you own · Files you must not touch · Items · Rules · Never · Done when · Report**. "Files you own" and "must not touch" are what made parallel chats safe. Extends the task contract (1.8).
*Check:* two briefs running at once have no file in common under "Files you own".

### 2.8 Every verdict and report goes to a fixed-name file `2026-12-07`
A reviewer's nit list that lived only in a transcript was lost; one milestone wrote no report at all. Persist each review verdict and each lead report to a known path before the chat ends.
*Check:* for every merged batch, a report file and a review file exist.

### 2.9 Write the environment into `AGENTS.md` once `2026-12-07`
About 80 tool errors came from five causes: the wrong interpreter, git root vs. parent folder, inline-script quoting, check commands not on the permission allowlist, and polling. A one-time "doctor" step records the interpreter path, the git root, "write scripts to files, don't inline them", and a starter allowlist for the project's own check commands.
*Check:* `AGENTS.md` has an Environment section, and a fresh chat runs the check suite with no permission prompts.

---

## 3. Git and GitHub hygiene

### 3.1 Turn on "Automatically delete head branches" `2026-11-21`
Merged branches disappear on their own. It only affects future merges, so clean up old ones once by hand.

### 3.2 Classify branches before deleting `2026-11-21`
| Branch state | Test | Action |
| --- | --- | --- |
| Merged leftover | `ahead = 0` vs `main` | Delete |
| Superseded | Ahead, but every changed file already matches `main` (`git cherry`, file compare) | Delete |
| Unique work | Content not in `main` | Move it into `main` with a PR, then delete, or keep on purpose |
| Open PR | Has an open PR | Keep; auto-delete handles it on merge |

*Check:* record each deleted branch's last commit SHA so it can be restored.

### 3.3 Don't trust a shallow clone for history math `2026-11-21`
A `--depth 1` clone reported branches 100+ commits ahead; the real number was 0–5. Fetch enough history before comparing.
*Check:* `git rev-parse --is-shallow-repository` prints `false`, or the depth covers the branches.

### 3.4 Check the real state after any destructive command `2026-11-21`
A script printed "deleted" while every push actually failed (a pipeline hid the exit code). Re-list from the source of truth afterwards.
*Check:* list the branches (or files, or records) again; don't read the script's echo.

### 3.5 Workflows don't commit to `main` `2026-11-21`
Bot commits after every merge made every branch "behind" instantly and cluttered history (25 of 131 commits). Publish generated reports to the run summary and artifacts instead. If a run needs the previous run's data, download the last successful run's artifact, with a committed baseline as fallback.
*Check:* `git log main --author=github-actions` stays empty going forward.

### 3.6 Least-privilege workflow permissions `2026-11-21`
Use explicit job-level least privilege. Grant `contents: read` where needed for repository checkout or access to private actions; grant `write` only to the job that needs it, and say why in a comment. A missing read scope can block a job before its first step; compare actual runner permissions with a successful job and verify the diagnosis live. `2026-11-26`
*Check:* grep workflows for `write` and justify each one.

### 3.7 Know what your plan can't enforce `2026-11-21`
Check the hosting plan and effective rules before relying on a configured security control. A private repository's ruleset can appear active yet be unenforced because of plan restrictions. Confirm actual enforcement, required checks and bypass actors before enabling privileged automation. If protection cannot be enforced, document the gap and hold activation where it is a requirement. `2026-11-26`

### 3.8 One coherent change per PR, with a standard body `2026-11-21`
Sections: **What changed** · **Evidence** (commands and results) · **Not verified** · **After merge** (the checks to do once it lands).
*Check:* a reviewer can tell what is proven and what isn't without asking.

### 3.9 Share private automation as composite actions, versioned by a moving major tag `2026-11-22`
A private shared repo can serve actions to your other private repos once you set Settings → Actions → General → Access → "Accessible from repositories owned by user." Prefer **composite actions** over reusable workflows when the action needs the shared repo's files (prompts, scripts), because a composite action's whole repo is available at `github.action_path`. Projects call `@v0`. Cut `v1` only after a real end-to-end run works.
*Check:* projects pin to a major tag; the shared repo's CI runs before each tag move.

### 3.10 Anchor `.gitignore` folder rules to the repo root `2026-12-01`
An unanchored rule like `cache/` (meant for a root scratch directory) also ignores `src/cache/`, leaving source files untracked on the author's machine while breaking fresh clones and CI. Anchor root-only ignore rules with a leading slash (`/cache/`, `/data/`, `/output/`).
*Check:* run a clean compile/test from a fresh clone or `git status --ignored` to verify no `src/` directories are ignored.

### 3.11 Local, no-remote mode needs its own merge rule `2026-12-07`
Roles written for GitHub assume issues and PRs; locally, "PR" means a branch, and every brief had to redefine it. "Never merge" was broken repeatedly on a human's in-chat say-so. Pick one: keep "never merge", or record a procedure: an explicit authorization line from the human, `--no-ff`, checks re-run on main, the merge SHA written into the report.
*Check:* every merge commit on main has a matching authorization and check result in a report file.

### 3.12 Parallel chats: verify the precondition, isolate writers, keep testers read-only `2026-12-07`
One chat started before its prerequisite reached main; a test chat edited the text it was grading, so the score didn't belong to one fixed version. Each chat checks that its precondition commit is on main and refuses if not; each writing chat gets its own worktree; test chats never write.
*Check:* each brief names its precondition SHA; `git worktree list` shows one worktree per writing chat.

---

## 4. Coding practices

### 4.1 Separate pure logic from input/output `2026-11-21`
Example: `buildPicture()` turns raw API data into agent states and is shared by the dashboard and the terminal view. Pure functions are easy to test and reuse.

### 4.2 Guard script entry points `2026-11-21`
Argument checks and side effects run only when the file is executed directly, not when it's imported. A test caught a module exiting on import.
*Check:* importing the module in a test has no side effects.

### 4.3 Test with real data, not only fixtures `2026-11-21`
The dashboard was exercised in a headless browser with live GitHub API responses routed in. That's how the page-overflow bug was found and fixed. Check both phone (390px) and desktop widths.

### 4.4 Validate what you can; name what you couldn't `2026-11-21`
Parse every YAML file, syntax-check every shell step (`bash -n`), and run the logic locally. Then list what is still unverified (e.g. "needs one live run in GitHub Actions").

### 4.5 Read the dependency's source at the version you pin `2026-11-22`
Docs leave gaps; source doesn't. Reading three AI GitHub actions at their pinned versions showed:
- passing a token skips the vendor's app sign-in entirely;
- runs started by a bot are silently refused unless bots are explicitly allowed;
- one action auto-approves every tool and drops its own files into the workspace;
- a "strict" JSON-schema mode may reject keywords like `maxLength`.

*Check:* for each new third-party action, note its inputs, outputs and any permission or actor checks.

### 4.6 Rehearse automation locally with stand-ins `2026-11-22`
Run the real workflow shell logic with a stand-in AI and a fake `gh` that serves canned responses and records every call. That makes "did it label the issue, push the branch, dispatch the reviewer?" testable in seconds, with no API costs.
*Check:* a simulator scenario exists for each happy path and each failure path.

### 4.7 Break the code on purpose to test the tests `2026-11-22`
After tests pass, introduce the bug each test claims to catch. One test here kept passing because a second safety net hid the broken one, so the scenario was rewritten.
*Check:* each important test has been seen failing at least once.

### 4.8 Turn review rules into CI tests `2026-11-22`
Rules that matter become tests, so they can't be forgotten: "every third-party action pinned to a SHA," "AI jobs never get write permissions," "generated files in sync."
*Check:* each guide item marked as a must-hold rule has a test.

### 4.9 Run your own review guide on your own work before shipping `2026-11-22`
The guide found two real trust-boundary issues in freshly built tooling (`C2`, `D2` in REVIEW-GUIDE.md). Both were documented before release.
*Check:* the PR or release notes list which guide items were checked.

### 4.10 Bind verification and handoffs to authorized commit identity `2026-11-26`
Derive the intended revision from trusted workflow inputs, not the builder's report. Verify checkout identity before tests, pass the actual published SHA to the reviewer, and stamp the verdict with that SHA. A label is not proof that the current head was reviewed.
*Check:* negative-path tests reject mismatched starting commits, failed checkouts and stale review targets; compare the final verdict SHA with the current PR head.

### 4.11 Protect the verifier from self-modification `2026-11-26`
When agents develop their own tooling, keep execution policy, verification scripts and privileged publishing logic outside the automated pilot's scope. Use an independently trusted base and enforce allowed paths on actual Git changes, not an agent-generated manifest. Start with a bounded low-risk task.
*Check:* verify and publication gates reject out-of-scope edits, policy changes, renames and file-mode or symlink changes.

### 4.12 Preflight installation dependencies and real environment `2026-11-26`
Validate required commands, authentication, configuration, labels, credentials (presence only), plan entitlements and workflow permissions before activation. Provide an actionable error for missing dependencies; validate the resulting state after setup. Offline CI is necessary but does not replace a bounded live test.
*Check:* run the installer in a clean supported environment and inspect every job's actual result during a controlled pilot.

### 4.13 Verify client-facing API pricing tiers and build the $0-API path first `2026-12-01`
When an app's unit economics depend on metered third-party APIs, check whether discounted or owner-scoped rate tiers apply to end-user requests before pricing or building paid checkout. Ship the $0-API / local-data foundation in bounded offline-tested slices first, then layer paid API and billing flows once unit economics and refund terms are settled.
*Check:* pricing formulas cite the end-user rate tier (not owner-only rates), and the free/offline path compiles and passes tests with `$0` API spend.

### 4.14 Log every change to a frozen baseline before rebuilding `2026-12-07`
Golden-output tests are only useful if baseline changes are deliberate. Write down why each baseline changed, in a dated log, before regenerating it.
*Check:* each baseline diff in git has a matching log entry.

### 4.15 A shared-library fix invalidates every output built before it `2026-12-07`
An output proven clean was built before later fixes to shared code and never rebuilt on the new main. Proof belongs to one revision (`A4`); after a shared change, rebuild and re-verify, or mark the old output superseded.
*Check:* each delivered output names the commit it was built from, and that commit is current main.

### 4.16 Test the order, the repeat and the overlap, not just each step `2026-12-26`
Tests that send each event once, in the expected order, can all pass while the sequence is broken. For anything driven by webhooks, retries or several open tabs, test three more cases: events in reverse order, the same event twice, and two requests at once. (Extends `B8`.)
*Check:* each state-changing outside event has a reversed, a replayed and an overlapping test, and each fix's test failed on the old code (4.7).
