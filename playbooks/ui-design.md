# UI Design Playbook

> **Status: draft, not yet proven.** Built from one research run (December 2026, two rounds, self-checked) and a read of two of the owner's projects: a paid web tool and a 3D design tool with a chat workflow. Nothing here has been tried on a new build yet, so it lives here rather than in [`BEST-PRACTICES.md`](../BEST-PRACTICES.md). Sources, evidence tags and gaps are in [`research/ui-design-2026-12.md`](research/ui-design-2026-12.md). A second research run is planned before any of this becomes a skill.
>
> Lines marked **Owner's call** are taste, not evidence. They are the places to put your own touch.

Load this before designing or restyling any screen. It is written for an AI agent and a human owner to read together.

## The one idea

An agent given no design direction produces the average of everything it has seen: a safe font, a safe palette, even spacing, cards everywhere. Hygiene rules don't fix that. **A decided identity does.** So identity comes first, as a short written brief and a set of tokens, and every screen is built from them.

Check from real work: the 3D tool already had colour variables, focus rings and labelled controls, and still looked rough. The web tool looked finished only after it got a named concept, one typeface, a palette with jobs, and a few hard rules. Same agent, same care. The difference was the brief.

## The workflow

```
1 Brief  →  2 Tokens  →  3 Grayscale layout  →  4 Apply identity  →  5 States  →  6 Review
(owner approves)                (hierarchy only)                        (all of them)   (separate reviewer)
```

### 1. Write the brief before any screen (owner approves)

One page, in the project as `DESIGN.md`. An agent must not start UI work without it.

- **Who uses this, doing what, on which device.** One sentence each.
- **Personality in three words**, and three words it is not.
- **One concept.** A single visual idea the product owns (a shape, a motif, a metaphor) that can show up in the logo, the status marks and the empty states.
- **Palette with jobs.** Background, surface, text, muted text, line, one brand colour, one action colour, and at most one or two signal colours. Say what each is *for* and what it must never be used for.
- **One typeface** (two at most), self-hosted, with the weights you will use.
- **Three to five hard rules.** Things like "square corners", "few boxes", "red means one thing only".
- **Two or three reference products** and what to take from each.

**Owner's call:** personality, concept, palette and typeface. Ask for two or three options to react to rather than one.

### 2. Turn the brief into tokens

Tokens are named values. Nothing in a screen uses a raw number or hex code.

- **Colour:** role names (`--text`, `--surface`, `--action`), not paint names. Define light and dark together.
- **Spacing and sizing:** one scale, for example 4, 8, 12, 16, 24, 32, 48, 64. No value off the scale, and no two neighbours so close you can't tell them apart (about 25% apart or more).
- **Type:** five or six sizes, each clearly bigger than the last, with set line heights. Two or three weights.
- **Shape and depth:** one corner radius family, one border colour, at most two shadow levels.
- **Motion:** two durations and one easing curve.

Keep `DESIGN.md` in the Google Labs layout (overview, colours, typography, layout, elevation, shapes, motion, voice, components, do's and don'ts) so other tools can read it. The format is still alpha; treat it as a convenient shape, not a standard.

### 3. Lay out in grayscale first

Build the screen with no brand colour. If it doesn't read in grey, colour won't save it.

- Start from the feature the person came for, not from a navigation shell.
- One primary action per screen. Everything else is visibly secondary.
- Make hierarchy with size, weight and contrast, in that order. De-emphasise the rest instead of shouting the main thing.
- Group with space before borders. More space between groups than inside them.
- Follow the conventions people already know for navigation, forms and tables. Spend novelty on the identity, never on how a control works.

### 4. Apply the identity

- Brand colour on a few things that matter. Most of the surface stays neutral.
- Status is carried by **shape or text first, colour second**, so it survives colour blindness, dark mode and print.
- Don't accept the first font or colour the agent offers. Its defaults are everyone's defaults. If the result could be any product, go back to the brief.
- One planned moment of motion (for example the first load) beats many small ones.

### 5. Design every state, not just the full one

For each screen, build and screenshot: **empty, loading, partial, error, success, very long content, very little content**. Rough UIs are usually a good "full" state with the others missing.

- Under about 0.1 s: show the result, no indicator. Up to about 1 s: nothing needed. Longer: show that work is happening. Around 10 s or more: show progress and a way to stop.
- Errors say what happened and what to do next, beside the thing that failed.
- Destructive actions get an undo or a confirmation.
- Empty states say what goes here and give the first action.

### 6. Review with a separate reviewer, from screenshots

The builder doesn't grade its own screen (see practice 1.4). Give a reviewer the brief, the tokens, and screenshots at phone and desktop widths in light and dark. Use the checklist below.

## Non-negotiables (checkable)

| Check | Pass |
| --- | --- |
| Text contrast | 4.5:1 for normal text, 3:1 for large text (18pt, or 14pt bold) |
| Non-text contrast | 3:1 for icons, input borders, focus rings |
| Keyboard | Every control reachable, visible `:focus-visible` ring, nothing sticky covers the focused item |
| Targets | At least 24×24 CSS px (WCAG 2.2 AA). **Owner's call:** aim for 44 px on touch |
| Semantics | Real `<button>`, `<a>`, `<label>`. No clickable `<div>` |
| Motion | Honours `prefers-reduced-motion`. Animate `transform` and `opacity` only |
| Zoom | Never disabled |
| Forms | Correct `type` and `autocomplete`, paste allowed, inline errors, first error focused |
| Numbers | Tabular figures in columns, locale-aware formats |
| Drag or gesture | A click or key alternative exists |
| Tokens | No raw hex or off-scale spacing in screen code |
| Widths | Works at 360 px and at 1440 px, with long and short content |

## By app type

**Marketing or landing page.** This is where distinctiveness pays most. Push the concept, typography and one motion moment hard.

**Working tool (dashboards, lists, settings).** Convention and density win. Quiet surface, strong hierarchy, fast feedback. The identity lives in type, status marks, empty states and copy.

**3D or canvas tool.**
- The viewport is the product. Panels serve it and can collapse.
- People get lost in 3D. Always offer named views, a "fit everything" reset, and a visible orientation aid.
- Selection links both ways: pick in the scene and the list highlights, and the reverse.
- Labels must not overlap each other. Hide, stack or leader-line them.
- Everything the scene shows is also available as text, for keyboard and screen-reader use.

**Chat-driven tool.**
- Don't leave people with a blank prompt. Offer buttons, chips and examples beside the input.
- Show what the assistant changed, in the product's own interface, and make it undoable.
- Keep a clear "draft versus saved" state.

## Stack

Stack doesn't decide quality. The brief and tokens do. That said:

- **New app-style UIs:** React, TypeScript, Vite, Tailwind and shadcn/ui is the stack current AI tools are most reliable in. Its defaults are also the generic look, so replace its theme with your tokens on day one.
- **Static and marketing sites:** plain HTML and CSS with custom properties is enough, and has fewer moving parts.
- **Existing projects that work:** don't rewrite them for this. Add `DESIGN.md` and tokens where they are.

**Owner's call:** whether to standardise. The evidence for the React stack is practitioner judgment, not measurement.

## Known tensions

- **Distinctive versus familiar.** The advice to avoid generic looks comes mostly from landing-page work. Usability research says people expect controls to behave like the ones they know. Resolution used here: be original in identity, conventional in behaviour.
- **Anti-generic prompts make a new generic.** Telling a model to avoid one default tends to produce the next most common one. A specific brief beats a list of things to avoid.
- **Less context can be better.** Long design instructions can degrade results. Keep the brief to a page and load this playbook only for UI work.

## How to check this playbook

- Next UI build: write the brief first, then compare the first-draft screen with a previous project's first draft. Log the result in [`LOG.md`](../LOG.md).
- If a rule here didn't change a screen, cut it.
