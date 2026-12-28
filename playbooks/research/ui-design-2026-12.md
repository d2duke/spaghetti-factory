# Research: what makes AI-built interfaces good (December 2026)

Run with the [`cited-research`](../../skills/cited-research/) skill. Feeds [`../ui-design.md`](../ui-design.md).

**Question.** What context does an AI coding agent need so that the first draft of a user interface comes out polished, and why did a brand identity step fix one project's interface?

**Tags.** `[verified, part read]`: the source was opened through a fetch tool that returns a summary, not the full page. `[claimed]`: seen only in a search preview, or said by an interested party. `[inferred]`: this run's own reasoning.

## Answer

**Medium confidence.** Rough first drafts come mainly from a missing identity and missing scales, not from missing hygiene. A model with no direction samples the most common design choices; a short written brief plus named tokens moves it off them. Usability and accessibility basics are well settled and checkable. Advice on visual craft and on stack choice is practitioner judgment with no measurements behind it, which is why confidence isn't higher.

## Findings

### 1. Why AI interfaces come out generic

- Anthropic attributes it to "distributional convergence": with no direction the model picks the safe, common choices in its training data. `[verified, part read]` [source](https://claude.com/blog/improving-frontend-design-through-skills)
- Its fix is guidance on typography, colour, motion and backgrounds at the "right altitude": not exact hex codes, not vague adjectives. `[verified, part read]` (same source)
- Its own caveats: telling the model to avoid one default can produce the next most common one; prompts should stay short (about 400 tokens) because more context can hurt; the before-and-after examples are illustrative, with no measurements. `[verified, part read]` (same source)
- An independent practitioner review agrees that models still produce weak colour, spacing and hierarchy, and that accessibility is not a default and must be asked for. It gives no figure for the design gap. `[verified, part read]` [source](https://addyosmani.com/blog/how-good-is-ai-at-coding-react-really/)

### 2. Why an identity step works

- Google Labs' open `DESIGN.md` format gives agents a design system as tokens plus prose, and states that tokens are the normative values while prose explains how to apply them. Status: alpha. `[verified, part read]` [source](https://raw.githubusercontent.com/google-labs-code/design.md/main/docs/spec.md)
- Design tokens now have a stable vendor-neutral format (first stable version, October 2025) covering theming and modern colour spaces. `[verified, part read]` [source](https://www.designtokens.org/tr/2025.10/) and [announcement](https://www.w3.org/community/design-tokens/2025/10/28/design-tokens-specification-reaches-first-stable-version/)
- Refactoring UI's tactics (choose a personality, define constrained scales in advance, design the feature before the shell, build hierarchy by de-emphasis, keep neighbouring scale values about 25% apart) match this. `[claimed]`: seen through the publisher's page and third-party notes, not the book itself. [source](https://refactoringui.com/)
- In the two projects read for this run, the one that looked finished had a named concept, one typeface, role-named colours and a few hard rules. The one that looked rough already had colour variables, focus rings and labelled controls, but no concept, no type or spacing scale and a default font. `[inferred]` from reading the code and screenshots.

### 3. What is settled and checkable

- Text contrast 4.5:1, large text 3:1 (18pt, or 14pt bold). `[claimed]` from W3C and WebAIM search previews. [W3C](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), [WebAIM](https://webaim.org/articles/contrast/)
- WCAG 2.2 adds a 24×24 CSS px minimum target at AA, focus-not-obscured, and an alternative to dragging. `[claimed]` from W3C and Deque previews. [W3C](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/)
- Nielsen's ten heuristics (system status, real-world match, undo, consistency, error prevention, recognition over recall, and so on). `[claimed]` from previews of the publisher's page. [source](https://www.nngroup.com/articles/ten-usability-heuristics/)
- Response-time limits of about 0.1 s, 1 s and 10 s, each needing more feedback than the last. `[claimed]` [source](https://www.nngroup.com/videos/3-response-time-limits-interaction-design/). One preview argues these are rules of thumb, not physics. [source](https://feelsfast.vercel.app/concepts/canonical-thresholds)
- Vercel's Web Interface Guidelines give concrete rules for focus, forms, motion, typography details, content edge cases and anti-patterns, and ship as an agent review command. `[verified, part read]` [source](https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/main/command.md). Some rules are specific to React and to Vercel's own house style.

### 4. By app type

- Chat interfaces: controls around the prompt (buttons, chips, menus) help people say what they want. `[claimed]` [source](https://www.nngroup.com/articles/prompt-controls-genai/)
- 3D tools: people new to 3D get lost; an orientation widget with named views and "safe" navigation were studied by Autodesk. `[claimed]`: abstracts only, and the studies were internal. [ViewCube](https://research.autodesk.com/app/uploads/2023/03/viewcube-a-3d-orientation.pdf_recsg8BsEjf1BeIbZ.pdf), [safe navigation](https://research.autodesk.com/app/uploads/2023/03/safe-3d-navigation.pdf_recHpo5niNlpDtQQu.pdf)

### 5. The case against the expected answer

- Convention beats novelty for usability: people expect a product to work like the ones they already use. `[claimed]` [source](https://lawsofux.com/jakobs-law/)
- A 2026 essay argues AI design isn't ugly but fluent: copied signals without the reasoning. That suggests the cure is reasons (a brief), not more styling. `[claimed]` [source](https://uxdesign.cc/ai-design-isnt-ugly-it-s-fluent-and-that-s-the-problem-131b2f4eb78c)

### 6. Stack

- AI tools converge on React, TypeScript, Tailwind and shadcn/ui and are "noticeably shakier" elsewhere. The author gives no cross-stack measurement. Stated downsides: monoculture and slower innovation. `[verified, part read]` [source](https://addyosmani.com/blog/how-good-is-ai-at-coding-react-really/)
- Both projects read for this run are plain TypeScript with hand-written CSS, and one of them looks good. So stack is not the cause of the roughness. `[inferred]`

## Conflicts

- **Distinctive versus familiar.** Anthropic's guidance pushes away from common choices; Jakob's Law pushes toward them. They apply to different layers: the first to look, the second to behaviour. The first is also written about landing pages more than working tools. `[inferred]`
- **How strict are the response-time numbers?** Widely repeated, disputed as exact thresholds. Treated as rough bands.

## Gaps

- No measured evidence that a brief improves AI-built UI. The support is vendor guidance plus two projects.
- Apple, Material and Fluent guidance was not read this run.
- Refactoring UI, the W3C pages, NN/g pages and the Autodesk papers were seen in previews only.
- Fetched pages came back as tool summaries, some from stored copies weeks old.
- Nothing on mobile-native UI, data visualisation, or user testing.
- 3D and chat patterns rest on the thinnest evidence here.

## What would change this answer

A side-by-side build of the same screen with and without a brief that shows no difference, or a measured comparison across stacks.

## Run notes

Full depth (broad topic that will shape several projects). 28 December 2026. 13 searches and 4 page reads, two rounds with a self-critique between them and a stress test against two real projects after. Self-checked; no independent reviewer.
