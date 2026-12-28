# What should an agent know before it draws the first screen?

## Answer

**Medium confidence.** [inferred] Give the agent the user's decision, a real-shaped example, the existing identity, the constraints and the failure path. Compare one populated screen with its narrow and failed versions before scaling it out. Confidence is high for web accessibility requirements, medium for the design patterns and low that any particular aesthetic or numerical score predicts user preference.

## Findings

### 1. What makes a screen easy to read and operate?

[verified, part read] [Nielsen Norman Group](https://www.nngroup.com/articles/principles-visual-design/) (reviewed September 2026) describes relative size, contrast and spacing as ways to guide attention. [Fluent 2](https://fluent2.microsoft.design/layout) explains how proximity can group related information without a divider. [Vercel](https://vercel.com/design/guidelines) recommends interruptible motion, reduced motion, visible focus, feedback during loading and designing for sparse, dense and error states.

[inferred] Start with an ordered question. For a queue, which records require action, by when, and what can I do? Put those fields together. If removing the panel borders breaks grouping, fix spacing. If sorting moves rows, keep focus on the initiating control and expose the new order even with motion disabled.

### 2. What do the systems actually share?

[verified, part read] Each row describes published guidance or a documented design change. These sources have different scopes. The last column is an application [inferred].

| Source | What the source covers | Decision for a first draft |
| --- | --- | --- |
| [Apple HIG · Layout](https://developer.apple.com/design/human-interface-guidelines/layout.md) | Reading order, alignment and adaptability | Preserve priority as panes rearrange. |
| [Material 3 · Compose](https://developer.android.com/develop/ui/compose/designsystems/material3) | Color roles, type, shape and expressive theming | Give actions and supporting controls different emphasis. |
| [Fluent 2 · Layout](https://fluent2.microsoft.design/layout) | Proximity and a flexible four-unit spacing scale | Use a smaller gap inside each group. |
| [shadcn/ui](https://ui.shadcn.com/docs/theming) and [Radix](https://www.radix-ui.com/primitives/docs/overview/accessibility) | Semantic foreground pairs and primitive behavior. Authors supply context and labels. | Test both the theme pair and the accessible name after composition. |
| [Linear · March 2026 refresh](https://linear.app/changelog/2026-03-12-ui-refresh) | Consistent headers and view controls, quieter sidebars | Keep navigation stable and subordinate to the work. |
| [Stripe Apps](https://docs.stripe.com/stripe-apps/design) | Contextual drawer, focused task and full-page views, limited styling | Match the surface to the task and host. |
| [Vercel · Web Interface Guidelines](https://vercel.com/design/guidelines) | Interaction, forms, animation and content checks | Verify transitions and recovery in the browser. |

[inferred] The overlap is predictable roles and priority. There is no common prescription for a typeface, density, radius, accent or animation duration. [verified, part read] The [Design Tokens Community Group format 2025.10](https://www.designtokens.org/tr/2025.10/format/) defines interchange and aliases. It is a community specification outside the W3C standards track. [inferred] A small project can begin with named roles and introduce interchange when a second tool needs them.

### 3. Why do generated drafts converge, and could identity work make this worse?

[verified, part read] [Shin and colleagues, March 2026 preprint](https://arxiv.org/html/2603.13036v1) combine a literature review and tool walkthroughs with a risk analysis. They describe broad prompts and early acceptance of plausible defaults as risks and propose clarification and comparison. The paper does not establish an effect size for a brand brief.

[inferred] A vague “modern dashboard” leaves the model to invent the user, data hierarchy and visual vocabulary. A single generic template for every project can reproduce that problem. A better brief binds a promise to the example result, a repeated cue to an actual data state, and a tone to verbs. Compare two treatments on the same task. For an existing product, matching its conventions may be the strongest identity decision.

### 4. What changes when the work is spatial or conversational?

[verified, part read] [Stripe Apps](https://docs.stripe.com/stripe-apps/design) separates record lists and detail pages. [SketchUp, October 2026](https://help.sketchup.com/en/sketchup/viewing-model) documents orbit, pan, zoom, standard views, previous view and fitting the whole model. [Microsoft HAX](https://www.microsoft.com/en-us/haxtoolkit/ai-guidelines/) includes the moment AI is wrong in its guidance. [Google's AI UX guidance, January 2026](https://web.dev/learn/ai/ux-patterns?hl=en) recommends exposing assumptions, supporting correction, confirming sensitive actions and combining conversation with structured controls.

[inferred] Protect query and return position in a record tool. Protect selection, camera, units and version in an editor. Reject stale proposals, let people inspect a change before applying it, and keep exact controls available. A docked assistant earns its space only if the selected object and its controls remain usable.

### 5. What should stop a favorable grade?

[verified, part read] [WCAG 2.2, W3C Recommendation, 12 December 2024](https://www.w3.org/TR/WCAG22/) distinguishes required AA contrast, reflow, visible focus, target size and dragging alternatives from enhanced AAA criteria. It also covers visible labels in accessible names, input errors and programmatically determinable status. The [playbook](../UI-PLAYBOOK.md) lists the applicable criterion numbers, thresholds and important exceptions.

[inferred] Keep failed tasks and accessibility issues outside the visual score. Exercise empty, slow, failed and recovered versions of one task. Inspect what a human actually sees and hears. A passing click test cannot establish that a label is readable.

## Conflicts

- **Expression versus familiarity.** Material supports customization. Stripe constrains it within its Dashboard. [inferred] The host's contract wins there. On an owned surface, test expression against comprehension.
- **Optimism versus accuracy.** Vercel suggests optimistic updates for likely successes. Google's guidance adds confirmation for sensitive AI actions. [inferred] A reversible preference can update early. A consequential change needs confirmation and a truthful pending state until verified.
- **Comfort versus compliance.** [verified, part read] WCAG 2.5.8 uses 24 × 24 CSS px with exceptions at AA. The 44 × 44 CSS px enhanced criterion is AAA. [inferred] Treat 44 as a touch preference. Never shrink targets simply to keep a toolbar on one line.

## Gaps

No controlled test of these instructions against a plain prompt, independent user preference study, device lab or full assistive-technology audit. The grading threshold is provisional. Two private retrospective checks can expose missed tests, but cannot establish that a different prompt would have prevented defects. No evidence here settles the ideal chat position or visual style.

## What would change this answer

A blinded comparison using the same task, content, model and time budget, scored for task completion, recovery, owner preference and rework, could justify changing or dropping the identity step or the grading threshold.

## Run notes

**Full depth · 28 December 2026.** The guidance spans products, so five questions cover visual craft, shared patterns, the countercase, task differences and testability. The external pass used six searches and nineteen page attempts, including retries and failures. Long sources were read selectively. Dates above refer to dated versions or updates. Other living guides were checked on the run date.

1. **Broad sweep.** Searched hierarchy, platform layout and product redesigns. Read the primary guidance above. **Check 1** removed universal style prescriptions and treated vendor descriptions as evidence of practice only.
2. **Targeted sweep.** Searched generated design similarity, 3D navigation and human control of AI. Checked token interchange and competing defaults. Apple’s HTML needed its Markdown counterpart. Two Blender manual attempts and the full text of an additional design benchmark were unavailable and excluded.
3. **Check 2.** Compared earlier and current examples privately using local samples. Added checks for visible versus accessible wording, overlapping controls and handoff state. A final targeted read of SketchUp filled the camera-recovery gap. No private materials are included.
4. **Citation check.** The author rechecked the retrieved passages. A separate AI reviewer checked the 15 cited sources against excerpts, prompting tighter language on focus, reflow and errors. The reviewer did not reproduce the private tests or verify retrieval counts. No performance claims rest on a vendor announcement.

For implementation use the [playbook](../UI-PLAYBOOK.md). For a decision to adopt it across products, the optional [audit-me](../../skills/audit-me/) review can challenge the evidence and costs first.
