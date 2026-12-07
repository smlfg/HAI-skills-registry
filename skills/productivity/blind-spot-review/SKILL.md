---
name: blind-spot-review
description: Name what a heavy AI-agent user has stopped seeing because agent-speed work became normal, across business, learning and thinking, then turn it into exactly one behavioural consequence tested against reality. Use when someone asks "what am I overlooking", "what are my blind spots", or "what follows from this". Not for repeated self-analysis: run it rarely.
---

# Blind-Spot Review

Habituation hides things. After a year of working mostly through agents, the user's sense of what is hard, valuable and realistic has shifted, and the shift is invisible from inside. This skill makes it visible once, then pushes straight to action.

Built from a real session in which two different models, given the same prompt, independently reached the same core: agents made output, code, ideas and explanations cheap; judgement, trust, distribution, domain knowledge, own competence and contact with reality stayed scarce.

## When to use

- The user asks what they overlook, what their blind spots are, or what follows from an analysis of themselves.
- At most once every few weeks. A second analysis before the first one has been acted on is part of the pattern, not progress.

## Inputs

Use everything you know about the user: projects, customers, studies, habits, memory, past sessions. Without personal context the output collapses into platitudes.

## Step 1: The review

Run this prompt (adapt only the first paragraph):

```
I have worked almost exclusively with AI agents for over a year (coding, orchestration, automation). My sense of what is feasible has shifted a lot, and I have got used to it.

Question: What am I overlooking because of this habituation? What are my blind spots?

Structure it in three areas: Business, Learning, Thinking/World. Give 10–14 points, each 3–5 sentences: thesis, mechanism, a concrete example from my life. Name the technical term from learning science or economics where it fits.

Use everything you know about me. Be direct and uncomfortable: no reassurance, no "but you're doing well".

End with one summary: what did agents make cheap, and what became scarce?
```

Points that recur across runs and are usually worth keeping: false consensus (your normal is not your customers' normal), output is not value, completion beats production, price by value not effort, domain knowledge beats tool knowledge, fluency illusion (reading ≠ recall), desirable difficulties and errors as teachers, manager mode vs. depth, streetlight effect (picking problems agents are good at), Jevons paradox (efficiency feeds ambition), automation bias (agents always return a plausible answer), tools depreciate while fundamentals compound.

## Step 2: What follows (mandatory)

The review alone changes nothing. The user usually already agrees with it. Answer "what is the point?" before they ask:

1. **Separate two modes.** Production mode: success when the agent solves it. Development mode: success when the human can do it afterwards. Never measure both with the same metric.
2. **Pick one behavioural consequence for the next 1–2 weeks**, small enough to do tomorrow, measured by something that can contradict the user: an exam result, a tally of days, a customer's reaction.
3. **Ban further self-analysis until then.** No new meta-review, no new harness rule, no new agent built from the review.
4. **Do not automate the conclusions yet.** Building a bot or skill from an untested theory about yourself automates the theory, not the improvement. Run it by hand first; automate only what held up.

## Honest limits

- A prompt reconstructed after a good answer overfits that answer. Much of the specificity comes from conversation and memory, not from the prompt.
- To test the prompt: run it in a fresh chat, count how many points reappear in substance, and fix the threshold before reading (e.g. ≥ 8 of 14 = the prompt carries it).
- Any model will produce a coherent, convincing analysis. Agreement between models is weak evidence; reality checks are strong evidence.

## Output

Answer in the user's language. Review: three sections, numbered points. Consequence: at most four lines, ending with the next real-world measurement point and its date.
