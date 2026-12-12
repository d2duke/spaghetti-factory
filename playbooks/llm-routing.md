# LLM Routing & Token Budget Playbook

> **Status: draft, not yet proven.** This started as a planning conversation with an AI assistant (December 2026). It has not been tried in real work yet, so it lives here rather than in [`BEST-PRACTICES.md`](../BEST-PRACTICES.md). Once a section holds up in practice, promote it there and log the evidence in [`LOG.md`](../LOG.md).
>
> Model names, prices and plan terms change fast. Re-check them against each vendor's pricing page before relying on a tier.

The idea: send each kind of work to the cheapest model that can do it reliably, and spend flat-rate and prepaid capacity before you pay per token.

## 1. Interactive coding & architecture (flat-rate subscription)
- **Tools:** Claude Code on a Claude Max subscription; Google Antigravity on Google AI Pro.
- **Use for:** multi-file architecture, deep debugging, interactive planning and heavy refactoring, where the subscription's rolling usage windows absorb large contexts cheaply.

## 2. Primary code generation & PR reviews (~$2/M input tier)
- **Models:** Claude Sonnet 5.5 (paid from Max's included API credits) or Gemini 3.1 Pro (paid from Google Cloud credits).
- **Use for:** automated code generation, PR creation and diff verification, where code needs to compile on the first pass.

## 3. Fast sub-agents & repo indexing (~$0.75/M input tier)
- **Models:** Gemini 3.8 Flash or GPT-5.4-mini.
- **Use for:** test runners, codebase search and indexing, and parallel sub-agent execution.

## 4. High-volume background workers (~$0.10–$0.14/M input tier)
- **Models:** Claude Haiku 5.5, GPT-6 Luna or DeepSeek V4-Flash.
- **Use for:** linting, log summarization, issue triage, routing decisions and routine GitHub Actions.

## Cost guardrails
- **Keep scripted work on API credits.** Claude Max and Team plans include monthly Claude API credits. They cover the Claude API, the Agent SDK, and `claude -p` run with an API key from the linked Console organization. They don't cover interactive Claude Code. Give headless scripts their own `ANTHROPIC_API_KEY` so they draw on those credits instead of your interactive quota.
- **Scope the API key to scripts.** If `ANTHROPIC_API_KEY` is set in your normal shell, interactive Claude Code uses it instead of your subscription. Set it only in the script's or CI job's environment.
- **Spend credits before they expire.** Included API credits reset every billing cycle and don't roll over. Point leftover credits at batch audits or test generation near the end of the cycle; the Message Batches API is 50% off.
- **Prompt caching.** Put static system prompts and repo context at the top of the prompt so prefix-cache hits cut input cost sharply.
- **Context cliffs.** Some models charge more beyond a long-context threshold (for example 200k tokens). Keep single prompts under it where you can.

## How to check
- Console → Settings → Billing → Promotional credits shows the remaining API credits and when they expire.
- `/status` in Claude Code shows whether a session is using the subscription or an API key.
