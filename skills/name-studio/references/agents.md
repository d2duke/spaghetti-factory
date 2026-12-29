# Using subagents, and working without them

## Why separation matters

Research on idea generation with language models finds two things working against variety. A model pools everything it knows into one distribution, so separate runs land in the same region where separate people would not. And within one session, early ideas constrain later ones, the same fixation people suffer from. Two fixes help, and they work best together: giving each run the viewpoint of a specific ordinary person, which splits the knowledge up; and making the run think before it lists, which loosens fixation.

So the value of subagents in naming is not labour. It is isolation: each one sees a single territory, speaks as a different person, and cannot be pulled toward what the others wrote.

## The crew

| Role | How many | Sees | Returns |
|---|---|---|---|
| Territory generator | one per territory | core brief + one territory + a persona | word bank, 60+ names, five favourites |
| Contrarian | one | core brief, told to break its tone | 40+ names from outside the brief |
| Sound-first coiner | one | the sound profile and a few roots | 60+ coined names |
| Cold reader | one or two | bare names + a one-line category, nothing else | first impressions per name |
| Devil's advocate | one | brief + finalists + the competitor name map | the strongest case against each |

Launch all generators in the same turn so none can see another's output. Run the cold reader and devil's advocate later, at Step 6.

Fan out when the job is flagship-sized or the user asks for agents. For smaller jobs the solo method below is enough. If only one subagent is affordable, spend it on the cold read: it is the one test a single context cannot do honestly.

## Generator brief

```
You are helping name a [what it is] for [who].
The one idea the name should carry: [one idea].
Tone: [dial positions in words]. Sound: [sound profile].

Your territory, and only yours: [one-line premise].
Work as [persona: a specific ordinary person from this world, e.g.
"a retired merchant sailor who does the crossword", "a stand-up comic
who used to be a nurse", "a radio engineer who restores old sets"].

1. First, think on paper: a short paragraph on what this territory
   offers and where its surprising corners are.
2. Build a word bank of 50+ items from this world: tools, verbs,
   roles, places, calls, idioms, sounds. Search for a real glossary
   if you can.
3. Write 60+ names from the word bank. Mix forms: real words, two-word
   phrases, idioms whole and clipped, roles, verbs, blends, a few
   coinages. No more than a third in any one form.
4. Mark your five favourites with one clause each on why.

Do not explain the other names. Do not check domains or trademarks.
Do not use: [off-limits list] or these worn patterns: suffixes like
-ify, -ly, -io, -ora; prefixes like Nex-, Omni-, Opti-, Zen-;
CamelCase mashups of category words; "AI", "Labs", "Hub".
Write the names people would never expect from this category.
```

Pick personas that belong to the territory's world, and make them ordinary and specific. "A world-class branding expert" produces the average; "a school caretaker who keeps bees" does not.

## Contrarian brief

Same core brief, then: "The team expects names that are [tone]. Ignore that. Write 40 names that take the opposite tone and would still be right for this business. Then 10 that would make the founder nervous and the customer curious." Winners sometimes come from outside the brief, and this is the cheap way to look there.

## Sound-first coiner brief

```
Coin names for a [what it is]. Meaning comes second; sound comes first.
Sound profile: [e.g. quick, bright, friendly].
Useful roots and fragments: [8-12 morphemes or sounds from the brief].
Rules: two or three syllables, pronounceable on sight by an English
speaker, spelled the way it sounds, no -ify/-ly/-io/-ora endings,
no doubled or swapped letters for effect.
Write 60+. Group them by the feel of their sound. Mark ten that you
could say across a noisy room and have understood.
```

## Cold reader brief

Give this agent nothing but the names and the category. It must not see the brief, the territories or any rationale.

```
Here are some possible names for [one-line category, e.g. "a small
online tool"]. For each name, answer briefly:
1. What do you guess it does?
2. Three words for how it feels.
3. Imagine you heard it said once on a podcast. Type it the way
   you would search for it.
4. Anything awkward, rude, confusing or already-famous about it?
Then, without looking back at the list: which three do you remember?
```

Compare the answers with what was intended. A name whose guessed feel matches the brief's tone is working. A name that needs its story explained before anyone likes it is not.

## Devil's advocate brief

"For each finalist, make the strongest honest case that it is the wrong choice: what it will be confused with, where it will be misheard or misspelled, which competitor name it resembles, what it rules out in three years, what a sceptical customer will think. Then rank the finalists by how well they survive your own attack."

## Solo fallback

Without subagents, imitate the isolation:

- Work one territory at a time and finish it before starting the next.
- Begin each from its word bank, not from the previous list. Do not scroll back.
- Write the "think on paper" paragraph every time; it is the step that loosens fixation.
- Change voice deliberately: state the persona for the territory and write as that person.
- After the last territory, run the contrarian pass and the sound-first pass as their own territories.
- For the cold read, be strict: judge each name with only the one-line category in mind, and tell the user this was simulated. Suggest three real people.
