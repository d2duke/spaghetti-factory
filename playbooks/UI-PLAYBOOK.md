# UI playbook

> **Draft · 28 December 2026.** Use before drawing, coding or reviewing a screen. Start with one real task. The output is a short identity brief, one working screen through its difficult states, and a review with evidence. [Research](ui/RESEARCH.md) · [One-page guide](ui/UI-QUICK-GUIDE.pdf) · [Optional skill](../skills/ui-design/)

Use a reviewed snapshot. Record its revision. Local instructions, scope and approvals take precedence. Work with synthetic examples. Keep product names, screenshots, data and critiques in the project. This guide grants no access or permission to publish.

**Fast path for a small change.** Reuse the approved brief and existing components. Name the task and changed state, apply the affected checks and retest the surrounding flow. A label fix does not need a new identity. For a new screen, follow all five steps. A scoped check can report its result without grading the entire screen. For a review, reconstruct the intended brief from evidence and label unknowns.

**How to read the rules.** The web requirements in step 4 come from WCAG 2.2. Other checks are proposed team defaults. **Taste** marks decisions to offer the owner. Reuse settled answers. If taste is open, show the tradeoff in context, choose a reversible starting point and label it provisional. Respect any existing approval gate.

## 1. Set the identity before choosing components

1. Find the approved name, voice, brand assets, design tokens, best adjacent screen and platform conventions. Record what must stay. In a host product, inherit its navigation, controls and interaction model. Check font and asset rights.
2. Write the user’s next decision in their language. Supply one realistic object, its units, one unusually long value, one missing value and the consequence of an error. Write the heading, primary action and recovery copy now.
3. **Taste.** Which two qualities should this convey? What should it never feel like? Which reference should guide the composition, and which specific feature should we avoid? Translate each adjective into a visible decision. “Precise” might mean aligned figures, explicit units and literal verbs.
4. If direction is unsettled, compare two small compositions with identical content. Vary what leads, such as a result versus a demonstration. **Taste.** Which better expresses the product? Should its signature be visible throughout, confined to entry points, or absent in the workspace? Choose the one that preserves the task. A distinctive type rhythm or way to show data is enough. **Taste.** Should the voice be literal or playful, and where should it turn plain? Keep consequences and recovery explicit.
5. Render one populated example plus one failure at wide and narrow widths before repeating the pattern. Hide the logo. Can a reviewer name the task, identify the next move and explain why the visual treatment belongs here? If replacing the nouns could turn it into any dashboard, improve the content or structure first.

Copy this brief into working context. Keep it short enough to reuse.

```text
User and moment / decision / cost of a wrong action
Existing rules and assets / reference to borrow from / pattern to avoid
Promise in one line / primary verb + object / recovery message
Populated example / long value / unknown value / exceptional state
Two traits → visible choices / signature → where it stops
Focal point → evidence → next action / what moves on narrow screens
Token changes / motion purpose / reduced alternative
Settled choices / provisional choices / specific owner question
```

**Example.** A dispatcher needs to rescue three late parcels before pickup. “3 shipments need a new pickup” leads to the cutoff, then **Rebook 3**. “Precise” aligns times with their time zone. “Calm” reserves emphasis for exceptions. A cutoff tick on the schedule reappears beside late rows with a text label. If tracking fails, say “Last update unavailable. Retry lookup.” Missing data never becomes “On time.”

## 2. Build the hierarchy

| Look for | Change the screen | Prove it |
| --- | --- | --- |
| Competing titles, totals or buttons | Put the decision first in reading order. Give one action visual priority per decision. An inspection view can lead with the object alone. | At thumbnail size, point to the subject, evidence and next action in order. Check the keyboard order too. |
| A box around every fact | Align to shared edges. Put labels closer to their values than to the next group. Reserve containers for sets that move or act together. | Remove the borders. Can you still pair each label with its value? |
| Headings, labels and data look interchangeable | Assign type by job. Wrap names, align comparable numbers, keep units attached. Use weight or spacing before adding another size. | Try a doubled label, a negative value and the largest expected number. Recheck after font fallback. |
| Every accent means something different | Name colors by role. Separate action, selection, status and focus. Pair color with a word, shape or icon. | In grayscale, distinguish selected, failed, focused and unavailable items, including combinations. |
| Motion that delays work | Animate a cause and its result, such as a row moving after a sort. Allow interruption. Replace travel with an immediate state change under reduced motion. | Reverse the action mid-transition. The final order, focus and announcement must agree. |

### Token starter

**Taste.** Which type family, density, contrast mood, corner shape, palette, icon style and amount of motion suit this audience? Which themes are actually supported? These are replaceable examples. Inherit project roles first. The numbers below use web units for sizing. Map to native scalable units on other platforms.

| Semantic role | Light | Dark |
| --- | --- | --- |
| `background` / `surface` | #F5F7FA / #FFFFFF | #111827 / #1F2937 |
| `text` / `secondaryText` | #172033 / #475569 | #F8FAFC / #CBD5E1 |
| `action` / `onAction` | #1645AD / #FFFFFF | #A5C5FF / #111827 |
| `actionHover` / `actionPressed` | #103887 / #102D68 | #C2D8FF / #8EB5FF |
| `selected` / `onSelected` | #DCEAFF / #142E61 | #253E64 / #F8FAFC |
| `boundary` / `focus` | #64748B / #6631BE | #94A3B8 / #FACC15 |
| `error` / `success` | #A21C25 / #11623D | #FFA5A5 / #83EAB5 |

```json
{
  "spacePx": { "tight": 4, "related": 8, "control": 12, "gutter": 16, "group": 24, "section": 40 },
  "typeRem": { "label": [0.875, 1.4, 600], "body": [1, 1.5, 400], "title": [1.5, 1.2, 700] },
  "radiusPx": { "control": 6, "panel": 12 },
  "motionMs": { "feedback": 120, "panel": 180, "reduced": 0 },
  "focusPx": { "width": 2, "offset": 2 }
}
```

Read type tuples as size in rem, unitless line height and weight. Map value → purpose → component, for example `#1645AD → action → primaryButton.fill`. Use `onAction` across its hover and pressed fills. Use an action-colored outline plus text or a check for selection. Separate the focus ring from a filled button with a surface-colored gap. On variable imagery give controls an opaque backing. Recheck actual adjacent pixels in every theme. Check the role pairs again after replacing the palette. This starter is plain JSON plus a role table. Use [DTCG interchange](ui/RESEARCH.md) only when tools need it.

## 3. Choose the task pattern

### Web application

- **First visit.** Show the outcome, one representative example and the next step. Put limits or consequences next to the action. **Taste.** Should a sample or a direct start lead when both are safe? Test with first-time users.
- **Repeated work.** Open on the queue or last useful view. Align comparison fields in rows. Keep filters, sort and result count together. Detail → Back restores query, scroll and focus. Preserve only safe, shareable state in a URL.
- **Narrow.** Keep identifier, decision field and action together. Move secondary fields to details without losing them. Confine necessary two-axis scrolling to the comparison region. Keep row identity visible.

### 3D workspace with an assistant

- Make the scene the focal point. Keep the active tool, selection, units and save state visible. Synchronize selectable object list ↔ scene ↔ inspector with one object ID. A named list item must reveal the same values and operations as a pointer pick.
- Distinguish camera movement from editing. Provide labeled views, **Fit all**, **Frame selection**, previous view and numeric input. Separate undoing edits from restoring a view. Offer buttons for drag-only operations. Keep model dimensions independent of pixel density.
- **Taste.** Dock chat beside the inspector, swap the two, or use a drawer? Compare how much of the selected object remains visible. When controls collide, move secondary tools into a sheet. Restore selection, camera, draft and focus on close. Test short landscape with all hints showing and the keyboard open.
- **Conversation.** Keep exact values editable in controls. Show target, version, units and assumptions. The request “Raise this by 10” needs a target and unit. Show a reversible preview such as “Platform B · height 40 → 50 mm.” Give **Apply** and **Discard**. If the target or version changes, invalidate the preview. Ask before sensitive actions. Support stop, correction, retry without duplicate effects and undo where possible.
- **Separate chat.** Preserve a handoff containing the target, version, units and proposed change. Show what is still local. Verify the returned version before marking it saved. Never infer approval from assistant text. If rendering fails, retain the list and properties and provide a recovery path.

### Design states before the happy path is copied

| Trigger | Visible response and recovery | Test |
| --- | --- | --- |
| First use / empty | Explain what belongs here. Offer one valid first action or example. | Start with a new account. No fabricated activity. |
| Filter finds nothing | Keep the query. Say what matched and offer **Clear filters**. | Clear and recover the previous set. |
| Loading / refreshing | Reserve final space, label the operation, prevent duplicate submits. Keep prior data visibly stale if safe. | Throttle, double-activate, cancel and return responses out of order. The latest intent wins. |
| Partial / unknown / offline | Identify unavailable items and last reliable update. Distinguish local work from synced work. | Drop one response. Unknown never means zero or success. |
| Invalid / failure / denied | Describe the problem near its cause. Associate the error, preserve safe input, suggest correction or retry. Explain permission limits. | Submit bad data, lose connection and retry. Check focus and duplicate effects. |
| Success / destructive change | Show the resulting object and persistence state. Offer undo if truthful. Preview irreversible consequences before committing. | Reload, verify the authoritative result and exercise recovery. |

For each control, inspect rest, hover where available, keyboard focus, pressed, selected, busy, disabled and invalid as applicable. Never make hover the only way to discover an action. Explain consequential disabled states outside the disabled control.

## 4. Run the non-negotiable checks

Target [WCAG 2.2 AA](https://www.w3.org/TR/WCAG22/) on the web, including applicable A criteria. This is a high-impact subset. A passing checklist cannot establish conformance. Use platform equivalents for native products.

- **Meaning and operation.** Expose meaningful relationships programmatically or in text. Provide equivalent text alternatives where required. Expose control names, roles, states, values and changes to assistive technology. Include visible label text in accessible names. Supply labels or instructions for input. Check keyboard completion, focus order and escape from traps. Show a visible keyboard focus indicator. Author content must not entirely hide the focused component. Our stricter defaults are explicit labels, full label and ring visibility, and focus return on dialog close. (1.1.1, 1.3.1, 2.1.1–2, 2.4.3, 2.4.7, 2.4.11, 2.5.3, 3.3.2, 4.1.2)
- **Errors and status.** Identify automatically detected errors in text and suggest known corrections unless that would compromise security or purpose. Expose status messages to assistive technology without requiring focus. Verify announcements with a screen reader. (3.3.1, 3.3.3, 4.1.3)
- **Contrast.** Text and images of text ≥4.5:1, or ≥3:1 for large text (≥18 pt or ≥14 pt bold, or CJK equivalent). Required control boundaries, state indicators and meaningful graphics ≥3:1 against adjacent colors. Avoid color-only meaning. Check exceptions in the standard, including inactive controls and logo text. (1.4.1, 1.4.3, 1.4.11)
- **Input.** Aim for 44 × 44 CSS px for frequent touch controls. The AA minimum is 24 × 24 CSS px, with spacing, equivalent, inline, user-agent and essential exceptions. For spacing, a 24 CSS px diameter circle centered on each undersized target’s bounding box must miss other targets and other undersized targets’ circles. Provide a single-pointer, non-drag path except for essential dragging or unmodified user-agent functionality. Keyboard support is a separate test. (2.5.7–8)
- **Resize and reflow.** Resize text up to 200% without assistive technology or loss of content or function (captions and images of text excepted). Test vertically scrolling content at 320 CSS px wide, also 1280 at 400% zoom. Test horizontally scrolling content at 256 CSS px high. Preserve information and function without two-axis scrolling except where a two-dimensional layout is necessary. Verify no loss with text-spacing overrides applied together where supported (line height 1.5, paragraph gap 2em, letter spacing .12em, word spacing .16em). Keep zoom enabled as a team rule. (1.4.4, 1.4.10–12)
- **Motion.** Provide pause, stop or hide for nonessential parallel motion that starts automatically and lasts over five seconds. Also control parallel automatic updates regardless of duration. Avoid flashes above three per second or verify the standard’s thresholds. (2.2.2, 2.3.1) Honor reduced motion as a team baseline. The option to disable nonessential interaction-triggered motion animation is AAA (2.3.3).

## 5. Grade the rendered screen

Record the build, task, fixtures, tested sizes, theme, input and evidence. Include wide, narrow, short landscape, either side of layout changes and a failure in the middle of the task. Inspect clipped text, occluded labels and focus in screenshots. A click can succeed through an overlapping hint. Check names, keyboard and announcements in the running interface too.

| Gate | Pass evidence |
| --- | --- |
| A · Operable | Finish using keyboard and pointer independently. Verify names, focus, alternatives and status with assistive technology. |
| B · Legible | Measure actual contrast. Check color independence, motion preferences and required motion controls. |
| C · Fits | Resize, zoom, expand content and open panels. Critical controls stay readable and usable. |
| D · Recovers | Exercise applicable state rows, including failed retry and eventual success. No lost input or false success. |
| E · Trustworthy | Verify target, consequences, version, permissions and persisted result where applicable. |

For each gate use **pass**, **fail**, **untested**, or **N/A with reason**. Any applicable accessibility failure or broken critical task blocks readiness. Mark **revise** for any failure. If no failure but a required observation is missing, mark **unverified**. Never turn a code read or automated scan into a manual pass.

| Quality | 0 · broken | 1 · usable with friction | 2 · clear |
| --- | --- | --- | --- |
| Hierarchy | Next move unclear | Equal competing actions | Subject, evidence and next move in order |
| Grouping and type | Relations ambiguous | Extra scanning or wrapping | Aligned groups survive long values |
| Identity | Conflicts with brief | Only logo or accent fits | Copy and structure express the brief, including host conventions |
| Feedback | Change invisible | Result shown away from cause | Result, status and recovery stay connected |
| Task fit | Required context lost | Repeated navigation | Work and context survive interruptions |

Score observed dimensions only. **Draft team threshold** for a complete review is 8/10 with no zero and all applicable gates passed. Below that, revise. If a rating is unknown, withhold the total. A known failure still takes precedence. **Ready for review** authorizes no release or merge.

**Taste.** After the gates pass, which tradeoff should change before the next screen? Show the same content in two options. Keep the visual preference separate from measured failures. Log repeat misses against the rubric and recalibrate the threshold with real outcomes.

```text
Task + revision / evidence by size, state and input
Gates A–E + proof or reason / ratings in table order + proof
Verdict / highest-impact defect → change → exact retest
Owner taste question + two options + tradeoff / remaining untested work
```

For example, a sticky hint covers the action label in landscape. Gate C fails even if automation clicks it and the ratings sum to 9. Move the hint into contextual help. Repeat selection with touch and keyboard at the failing height, then retest after rotating.

### Implementation notes · optional

- **HTML/CSS or TypeScript.** Bind roles to custom properties. Prefer native inputs and buttons. Link errors with `aria-describedby`, set `aria-invalid` when invalid and reserve a status region for asynchronous results. Check `:focus-visible`, forced colors and `prefers-reduced-motion`.
- **Component kits.** Map semantic pairs to theme slots. Preserve primitive keyboard handlers, names and focus return when applying styles. Retest the composition after overrides.
- **WebGL / Three.js.** Size the renderer to the remaining viewport and update projection after dock changes. Keep a semantic object list outside the canvas. Simulate context loss and restore from model state.
