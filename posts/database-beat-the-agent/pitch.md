---
word_budget: 1600          # was 1300, then 1500; raised 29 Dec 2026 to track his Ghost text (1,723 words). Claude may not cut his prose.
budget_tolerance: 10
primary_audience: marcus
secondary_audience: [sarah]
thesis_keywords: [web, database, LawNet]
# 29 Dec 2026: back to the 24 Dec wording, which he pasted into Ghost. The voice desk version ("Deciding whether a case is still good law is not straightforward...") is gone from his text.
protected_lines: ["Whether a case is still good law is hard to work out from a web search, and I'd love my agent to have that."]
voice: {lane: learning-in-public, moves: [specific-lived-numbers, return-to-solo-counsel]}
interrogation:
  diagnosis: "The first pitch read the Swiss study as proof that connecting a legal database is the lever. Houfu tested that: it compares databases with nothing, and SG-LegalClarify compares web search with nothing. Neither shows a legal database beats the web."
  differentiation: "He runs a legal database, yet argues agents can do without a commercial one. Readers get a distinction from his own use (finding against sourcing) and a prompt for Singapore law."
  framing_risk: "LawNet: give credit. Hertner's interest: state it as disclosed, and declare his own."
  subject: "What an agent gets to read. Zeeker is the local case, not the subject."
must_link:
  - my-agent-did-the-legal-work-the-benchmark-gave-it-zero
  - the-bigger-bookcase
mode: field-note
origin: planned
tags: [AI, LegalTech, Singapore, zeeker]
target_date: ~
---

# Pitch: database-beat-the-agent

## Original framing (verbatim, never edited)

> we probably should also attach the blog alt counsel repo cos i want to start a draft on the standing idea

The standing idea is the pitch he picked on 21 December 2026, "The database beat the agent". Its hook: "I've spent a lot of this year arguing about harnesses. A Swiss study says the bigger lever was what the agent gets to read."

**Title:** Does Your Agent Need a Legal Database? (Houfu asked for a change on 24 December; this wording is Claude's)
**Thesis:** Letting an agent look things up clearly helps. The internet holds a lot of legal information and agents can get a lot of answers there, which challenges the premise that you have to use a commercial legal database like LawNet. The thorny questions are whether agents are allowed to access the information and whether they can make sense of it the way a lawyer would. Such a database has to prove its value by more than being there. (Amended 25 December 2026 to track his finished voice desk text; it was "Agents can get to the right answer without a commercial legal database if they are greedy in finding and strict in sourcing, and only if the official sources let them in.")
**Spine:** "This presents an interesting challenge to the premise that you have to use a legal commercial database like LawNet and not the Internet." (His wording from the voice desk text, 25 December 2026; it replaces "The interesting question is whether it makes sense to connect an agent to a true legal database when it can already search the web.")
**Emotional core (user's words):** "The interesting question is whether it makes sense to connect to a true legal database. These cases don't really show that."

## Pitch

A Swiss study gave agents legal databases and their scores jumped. A Singapore benchmark gave models web search and theirs rose too. I run a legal database, so I wanted this to support my work. But neither study asks the interesting question: is a true legal database better than the web? I looked for independent evidence on Westlaw or Lexis and found none. What exists suggests the web falls short on authority and version rather than on accuracy. Those can be put into instructions. LegalQuants' regulatory skill shows how: search widely to find the law, but rely only on the official publisher. Readers get a short prompt for Singapore law. So a commercial database has to prove its value by more than being there, which makes a stronger case for LawNet to open to agents.

## Beats

- **Opening (170w):** June, the study, his note, his question.
- **Looking things up works (240w):** Swiss table, SG-LegalClarify, conflicts of interest.
- **I couldn't find proof that you need Westlaw or Lexis (210w):** the gap, three closest studies.
- **Tell the agent what the web is for (380w):** the skill's rule, his run on the Workplace Fairness Act, Raymond Sun's test, the prompt.
- **The official source has to let the agent in:** the Statutes Online error in his run, its terms, his view on official sites and agents, what Zeeker covers. Added 24 December after his run of the skill; it takes its words from the beats around it, inside the same budget.
- **What LawNet has to prove (400w):** the citator and good law, the pilot API, small firms and the equaliser, soft close. (29 December 2026: he cut the eval.)

## Out of scope

- Ranking the harnesses, or the June argument at length.
- Marshall, and pairing two servers.
- Any Zeeker roadmap.
- How the skill's scripts work.
