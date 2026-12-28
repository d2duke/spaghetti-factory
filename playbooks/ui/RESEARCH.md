# What should an agent know before it draws the first screen?

## Answer

**Medium confidence.** [inferred] Give the agent the user's decision, a real-shaped example, the existing identity, the constraints and the failure path. Compare one populated screen with its narrow and failed versions before scaling it out. Confidence is high for web accessibility requirements, medium for the design patterns and low that any particular aesthetic or numerical score predicts user preference.

## Findings

### 1. What makes a screen easy to read and operate?

[verified, part read] [Nielsen Norman Group](https://www.nngroup.com/articles/principles-visual-design/) (reviewed September 2026) describes relative size, contrast and spacing as ways to guide attention. [Fluent 2](https://fluent2.microsoft.design/layout) explains how proximity can group related information without a divider. [Vercel](https://vercel.com/design/guidelines) recommends interruptible motion, reduced motion, visible focus, feedback during loading and designing for sparse, dense and error states.

[inferred] Start with an ordered question. For a queue, which records require action, by when, and what can I do? Put those fields together. If removing the panel borders breaks grouping, fix spacing. If sorting moves rows, keep focus on the initiating control and expose the new order even with motion disabled.

[claimed] Refactoring UI's tactics point the same way: choose a personality, define short scales in advance with neighbors about a quarter apart, design the feature before the shell and build hierarchy by de-emphasis. Seen through the [publisher's page](https://refactoringui.com/) and third-party notes, not the book. [claimed] Nielsen Norman Group's response-time bands of about 0.1, 1 and 10 seconds each call for more feedback than the last ([video summary](https://www.nngroup.com/videos/3-response-time-limits-interaction-design/)). One source argues they are rules of thumb and not fixed thresholds ([critique](https://feelsfast.vercel.app/concepts/canonical-thresholds)).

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

[verified, part read] [Anthropic, November 2025](https://claude.com/blog/improving-frontend-design-through-skills) calls the cause distributional convergence: with no direction a model picks the safe, common choices in its training data. Its fix is guidance on type, color, motion and backgrounds at a middle level of detail, neither exact hex codes nor vague adjectives. Its own caveats matter. Steering away from one default can land on the next most common one, prompts should stay short because extra context can hurt, and its before-and-after examples carry no measurements. [verified, part read] An independent practitioner review, [Osmani, December 2025](https://addyosmani.com/blog/how-good-is-ai-at-coding-react-really/), agrees that models still produce weak color, spacing and hierarchy and that accessibility must be asked for. It gives no figure for the design gap.

[inferred] In the second run's read of two projects, the screen that looked finished had a named concept, one typeface, role-named colors and a few hard rules. The one that looked rough already had color variables, focus rings and labelled controls, but no concept, no type or spacing scale and a default font. Missing identity explained the roughness better than missing hygiene. Two projects cannot establish cause.

[inferred] A vague “modern dashboard” leaves the model to invent the user, data hierarchy and visual vocabulary. A single generic template for every project can reproduce that problem. A better brief binds a promise to the example result, a repeated cue to an actual data state, and a tone to verbs. Compare two treatments on the same task. For an existing product, matching its conventions may be the strongest identity decision.

### 4. What changes when the work is spatial or conversational?

[verified, part read] [Stripe Apps](https://docs.stripe.com/stripe-apps/design) separates record lists and detail pages. [SketchUp, October 2026](https://help.sketchup.com/en/sketchup/viewing-model) documents orbit, pan, zoom, standard views, previous view and fitting the whole model. [Microsoft HAX](https://www.microsoft.com/en-us/haxtoolkit/ai-guidelines/) includes the moment AI is wrong in its guidance. [Google's AI UX guidance, January 2026](https://web.dev/learn/ai/ux-patterns?hl=en) recommends exposing assumptions, supporting correction, confirming sensitive actions and combining conversation with structured controls.

[claimed] Nielsen Norman Group describes [controls around the prompt](https://www.nngroup.com/articles/prompt-controls-genai/), such as buttons and menus, as a way to help people say what they want. [claimed] Autodesk research on an [orientation widget](https://research.autodesk.com/app/uploads/2023/03/viewcube-a-3d-orientation.pdf_recsg8BsEjf1BeIbZ.pdf) and [safe navigation](https://research.autodesk.com/app/uploads/2023/03/safe-3d-navigation.pdf_recHpo5niNlpDtQQu.pdf) reports that people new to 3D lose the model. Abstracts only, and the studies were internal.

[inferred] Protect query and return position in a record tool. Protect selection, camera, units and version in an editor. Reject stale proposals, let people inspect a change before applying it, and keep exact controls available. A docked assistant earns its space only if the selected object and its controls remain usable.

### 5. What should stop a favorable grade?

[verified, part read] [WCAG 2.2, W3C Recommendation, 12 December 2024](https://www.w3.org/TR/WCAG22/) distinguishes required AA contrast, reflow, visible focus, target size and dragging alternatives from enhanced AAA criteria. It also covers visible labels in accessible names, input errors and programmatically determinable status. The [playbook](../UI-PLAYBOOK.md) lists the applicable criterion numbers, thresholds and important exceptions.

[inferred] Keep failed tasks and accessibility issues outside the visual score. Exercise empty, slow, failed and recovered versions of one task. Inspect what a human actually sees and hears. A passing click test cannot establish that a label is readable.

### 6. Does the stack or the brief format matter?

[verified, part read] [Osmani](https://addyosmani.com/blog/how-good-is-ai-at-coding-react-really/) reports that AI tools converge on React, TypeScript, Tailwind and shadcn/ui and are shakier elsewhere, with no cross-stack measurement, and names monoculture as the cost. [inferred] Both projects read in the second run use plain TypeScript and hand-written CSS, and one looks finished, so stack did not cause the roughness.

[verified, part read] Google Labs' alpha [`DESIGN.md` format](https://raw.githubusercontent.com/google-labs-code/design.md/main/docs/spec.md) describes a design system to agents as tokens plus prose and treats the tokens as the normative values. [inferred] It is a convenient layout for a project brief, not a standard.

## Conflicts

- **Distinctive versus familiar.** Anthropic's guidance pushes away from common choices. [claimed] [Jakob's Law](https://lawsofux.com/jakobs-law/) says people expect a product to work like the ones they know. [inferred] They apply to different layers: originality in identity, convention in behavior. The first is also written mostly about landing pages.

- **Expression versus familiarity.** Material supports customization. Stripe constrains it within its Dashboard. [inferred] The host's contract wins there. On an owned surface, test expression against comprehension.
- **Optimism versus accuracy.** Vercel suggests optimistic updates for likely successes. Google's guidance adds confirmation for sensitive AI actions. [inferred] A reversible preference can update early. A consequential change needs confirmation and a truthful pending state until verified.
- **Comfort versus compliance.** [verified, part read] WCAG 2.5.8 uses 24 × 24 CSS px with exceptions at AA. The 44 × 44 CSS px enhanced criterion is AAA. [inferred] Treat 44 as a touch preference. Never shrink targets simply to keep a toolbar on one line.

## Gaps

No controlled test of these instructions against a plain prompt, independent user preference study, device lab or full assistive-technology audit. The grading threshold is provisional. Two private retrospective checks can expose missed tests, but cannot establish that a different prompt would have prevented defects. No evidence here settles the ideal chat position or visual style. In the second run, Refactoring UI, the Nielsen Norman Group pages, Jakob's Law and the Autodesk papers were seen in search previews only, and fetched pages came back as tool summaries, some from stored copies weeks old. Nothing covers native mobile, data visualization or user testing.

## What would change this answer

A blinded comparison using the same task, content, model and time budget, scored for task completion, recovery, owner preference and rework, could justify changing or dropping the identity step or the grading threshold.

## Run notes

**Full depth · 28 December 2026.** The guidance spans products, so five questions cover visual craft, shared patterns, the countercase, task differences and testability. The external pass used six searches and nineteen page attempts, including retries and failures. Long sources were read selectively. Dates above refer to dated versions or updates. Other living guides were checked on the run date.

1. **Broad sweep.** Searched hierarchy, platform layout and product redesigns. Read the primary guidance above. **Check 1** removed universal style prescriptions and treated vendor descriptions as evidence of practice only.
2. **Targeted sweep.** Searched generated design similarity, 3D navigation and human control of AI. Checked token interchange and competing defaults. Apple’s HTML needed its Markdown counterpart. Two Blender manual attempts and the full text of an additional design benchmark were unavailable and excluded.
3. **Check 2.** Compared earlier and current examples privately using local samples. Added checks for visible versus accessible wording, overlapping controls and handoff state. A final targeted read of SketchUp filled the camera-recovery gap. No private materials are included.
4. **Citation check.** The author rechecked the retrieved passages. A separate AI reviewer checked the 15 cited sources against excerpts, prompting tighter language on focus, reflow and errors. The reviewer did not reproduce the private tests or verify retrieval counts. No performance claims rest on a vendor announcement.

5. **Second run, consolidated the same day.** A separate `cited-research` run by a different assistant used 13 searches and 4 page reads in two rounds, with a self-critique between them and a read of two real projects after. It contributed the convergence evidence and its caveats, the identity-versus-hygiene observation, the stack and brief-format question, the landing-page pattern and the response-time bands. Its claims were self-checked only and are tagged above. Where the two runs overlapped (identity first, states, WCAG thresholds, 3D navigation, assistant previews) they agreed.

For implementation use the [playbook](../UI-PLAYBOOK.md). For a decision to adopt it across products, the optional [audit-me](../../skills/audit-me/) review can challenge the evidence and costs first.
