---
name: "project-review"
description: "Use when asked to review or check a code project, repo, branch, pull request, or AI agent setup; loads the owner's spaghetti-factory REVIEW-GUIDE.md at a pinned release first and reports in its format."
---

# Project review

Before looking at the project, load the review guide and follow it.

## 1. Load the guide (always first)
Read the pinned release, not `main` and not from memory. A pinned commit can't change under you, so the same review reads the same guide.

**Pinned release:** `v0.3.0` = commit `4ee6f41c53eb444795b706f3f1fe92a696809346`

- With the GitHub CLI: `gh api "repos/d2duke/spaghetti-factory/contents/REVIEW-GUIDE.md?ref=4ee6f41c53eb444795b706f3f1fe92a696809346" -H "Accept: application/vnd.github.raw"`
- Otherwise, fetch: https://raw.githubusercontent.com/d2duke/spaghetti-factory/4ee6f41c53eb444795b706f3f1fe92a696809346/REVIEW-GUIDE.md

Read `main` instead only when the owner asks for the latest guide. Either way, name the release or commit you used in the report.

Also skim the top entry of `LOG.md` at the same commit for anything recent.

## 2. Run the review
- Follow the guide's ground rules and its 7-step procedure in order.
- Use the catalog (A to F) as the checklist, and cite findings by ID (e.g. B1, D3).
- Read-only unless the owner asks for changes. List every destructive action and get a yes first.
- Use full git history, not a shallow clone, before comparing branches.
- Try to disprove each finding before reporting it. Report only correctness, security, data-loss and missed-requirement gaps.

## 3. Report
Use the guide's report format: guide version used, verdict, checks run, findings table (ID, severity, where, finding, evidence, fix), what's working, what wasn't checked, and one suggested next step. Visuals help: add a simple diagram when structure or flow matters.

## 4. Feed the notebook
If the review found a pitfall the catalog doesn't cover, offer to add it to spaghetti-factory: a new [ours] item in REVIEW-GUIDE.md plus a dated LOG.md entry. spaghetti-factory is a PUBLIC repo. Strip private project names, private repo links, personal context and secret names before pushing.