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
mode: guide
origin: planned
tags: [AI, LegalTech, Singapore]
target_date: ~
---

# Pitch: before-the-demo

**Status:** opening and outline approved by Houfu. Amendments are recorded in discussion.md.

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
**Emotional core (user's words):** None. This is an opinion-led guide, argued from his views and published posts.

## Pitch

The best checklist I've read for buying legal AI is in an advertisement. LexisNexis paid for it, and it's good advice: before a demo, write down the problem, your baseline, the outcome you want and what a tool must have. What it doesn't mention is leaving. You can't know whether a tool works for you until you've put time into it, and by then it's harder to walk away. This is my version, for a legal team of one to three: five questions that fit on one page. Do I already own something that could do this? What am I fixing, and how bad is it now? What will I ask every vendor? What will I test it on? How long do I sign for, and what would make me stop? Singapore helps with the third. MinLaw has ten questions on security and support, and the competition regulator's AI principles, turned round for buyers, cover limits, drift and lock-in. Nobody can supply the fourth, because the tests have to come from your own work. For the fifth, I'd sign for one year, renewable, and write down the last day to say no. Readers get a page to copy.

## Beats

- **Opening (130w):** the advertisement, what it misses, five questions.
- **Do I already own it? (190w):** Meenan; the CCS catch on office software.
- **What am I fixing? (230w):** the LexisNexis list for a team of one; the 11% and its limits.
- **What will I ask? (240w):** MinLaw's ten; three from CCS, and why a competition regulator cares.
- **What will I test? (270w):** own tasks; confidentiality; an NDA example.
- **How long, and when do I stop? (380w):** Mollick, one year, notice date, McDonough's exit test.
- **The page (160w):** the template, a check to run, close.

## Out of scope

- Naming or ranking tools.
- Algorithmic collusion, dark patterns, and the rest of the CCS study.
- Running a full pilot, scoring rubrics, contract terms.
- A tutorial on building an eval harness.
