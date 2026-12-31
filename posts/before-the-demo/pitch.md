---
word_budget: 1600
budget_tolerance: 10
primary_audience: sarah
thesis_keywords: [demo, tests, leave]
protected_lines: []
voice: {lane: guide, moves: [framework-presentation, return-to-solo-counsel]}
interrogation:
  diagnosis: "Holds, with a limit. The 11% comes from a survey where 77% of respondents were at companies above US$1bn revenue, so it shows large teams skip this too. It says nothing direct about small ones."
  differentiation: "Every vendor has a buying checklist. This one puts three published Singapore and vendor lists side by side, shows what each leaves out, and ends on tests the reader writes."
  framing_risk: "LexisNexis: say the piece is sponsored and that the advice is good. Meenan: disclose the employer, as Meenan does. CCS: its principles are for developers and deployers; do not present them as a buyer's checklist."
  subject: "Unchanged from the calendar pitch: what a small team writes down before a demo."
must_link:
  - 2026-predictions-full-time
  - minlaw-ai-guide-draft-to-final
  - my-agent-did-the-legal-work-the-benchmark-gave-it-zero
mode: guide
origin: planned
tags: [AI, LegalTech, Singapore]
target_date: ~
---

# Pitch: before-the-demo

**Status: PROPOSED by Claude, 31 December 2026. Not yet approved by Houfu.**

## Original framing (verbatim, never edited)

> Work with me on a blog post from a pick in my second brain: "Before the demo: what a small legal team writes down first" (pitch-2026-12-21-2, a guide; content calendar row Rec0D11BWFR0B).
>
> The pitch, as it stands in my content calendar:
>
> Hook: The best checklist I'd read for buying legal AI was in a vendor's sponsored post. Singapore's competition regulator now has a list too, and it isn't selling anything.
>
> Angle: A how-to for the one-person or three-person team told to "bring in AI" with a deadline and no defined problem.
> - Four steps from the sponsored piece: one or two measurable problems, a baseline, the outcome you want, pass/fail constraints. Its numbers: 11% of teams ran a rigorous evaluation first; at least half of GenAI projects abandoned after proof of concept.
> - One check before that, from Elly Meenan (who works for a legal AI company): "Could we achieve the same outcome with something we already own?"
> - A second list from the CCS's eight non-binding AI principles, turned into demo questions: lock-in, openness about capabilities and limits, testing for drift. This rests on Rajah & Tann's summary, so the CCS report itself needs reading first.
> - A lock-in test from Ryan McDonough: can a colleague explain a completed matter "using only what we could take out of the platform"?
> - What neither list gives: a handful of tests from your own matters, run on every tool. Helen Fan: "A public benchmark tells you how a model did on someone else's tasks."
>
> Builds on: my point that cheap, predictable models make your own evals worth writing.
>
> Sources:
> - Artificial Lawyer, "Buying Legal AI Starts Before the Demo" (sponsored, LexisNexis)
> - Rajah & Tann, "AI Risks Under the Competition Lens"
> - Legal Engineering 101, "4 Predictions I May Regret"
> - Ryan McDonough, "The Decade Nobody Can Predict"
> - Helen Fan, "My 2026 in Legal AI and What I'm Betting On for 2027"

**Title:** Before the Demo: What a Small Legal Team Writes Down First
**Thesis:** You have to commit to a tool to find out whether it works, so a small team should write down how it would leave, and what would make it leave, before the first demo.
**Spine:** Write down the problem, the test and the way out before anyone shows you a demo.
**Emotional core (user's words):** [HOUFU: the moment behind this. See discussion.md, open question 1]

## Pitch

You've been told to bring in AI, there's a deadline, and nobody has said what for. The best checklist I'd read for this was in a vendor's sponsored post: name one or two problems, record a baseline, pick the outcome, set pass/fail constraints. It's good advice, and it never mentions leaving. Singapore's competition regulator does. Its job is to keep markets open, so its new AI principles, written for the businesses that build and deploy AI, say customers shouldn't be locked in. Turned around, they give a buyer three questions: how do I leave, what can't it do, and who checks that it still works next year? MinLaw's ten vendor questions cover security and support, but not those. The hard part is that leaving and committing pull against each other. A workflow needs time and money before it proves anything, and you may still have to give that investment up. So write down what would make you stop while you have nothing to defend. Then add a handful of tests from your own work, and run them on every tool. By the end, a team of one has a page to fill in before the first call.

## Beats

- **Situation (200w):** told to bring in AI; the sponsored checklist; what the reader will have by the end.
- **Four things to write down (260w):** the LexisNexis list, sized for a team of one, after asking whether something already owned would do (Meenan, and the CCS finding on office suites).
- **What to ask (260w):** why a competition regulator cares; three questions turned round from CCS; MinLaw's ten in a line.
- **Committing and leaving (400w):** the tension, through Mollick's wait calculation (if Houfu confirms it); McDonough's exit test and the assumptions that would end it; stop conditions. Houfu's own experience goes here if he clears it.
- **Your own tests (330w):** why, how many, what is safe to use, how to score. Run them again at renewal.
- **The page, and a check to run (150w):** the one-page template; close.

## Out of scope

- Naming or ranking tools.
- Algorithmic collusion, dark patterns, and the rest of the CCS study.
- Running a full pilot, scoring rubrics, contract terms.
- A tutorial on building an eval harness.
