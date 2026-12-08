# Assignment 3 — A project I'm proud of

**Link:** https://github.com/GiriCHOWDARI/ai-failure-triage-agent

It's an LLM orchestration system for triaging CI failures automatically — classifies the failure, suggests a likely root cause, and if it's not confident, sends it to a human instead of guessing. Semantic caching got it to around a 60% cache-hit rate, and it's scoring F1 above 0.82 against a labeled set of real past failures.

## Why it was hard

- Getting the cache's similarity threshold right took actual trial and error — set it too loose and it matches a failure to the wrong cached verdict, too strict and the cache barely does anything. There wasn't a formula for this, just repeated testing against labeled examples.
- Running multiple LLM agents together (classify, suggest root cause, decide whether to escalate) without them stepping on each other's work meant being deliberate about what state each one owns — just chaining prompts one after another didn't hold up.
- There's no existing benchmark for "is this triage verdict actually correct," so before I could even tell if a change helped or hurt, I had to build my own labeled set from real historical failures.
