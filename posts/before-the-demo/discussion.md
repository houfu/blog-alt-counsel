# Discussion Notes: before-the-demo

## AUDIT TRAIL: Key Decision Points

- **Opening.** Houfu was concerned about how the post started. The "You've been told to bring in AI" opening came almost directly from the sponsored LexisNexis article. He chose to open on the checklist being an advertisement instead.
- **Structure.** Five questions on one page, with sources supporting the steps instead of having sections of their own.

## SESSIONS

## Session 1: Source check and proposed pitch (2026-12-31)

### Context
Houfu brought a pick from his content calendar and asked to work on it as a guide.

### What Claude did
- Opened the five sources and extracted the relevant parts of the CCS report, which the pitch said needed reading first.
- Added two sources: MinLaw's guide (Annex E) and Axiom's own page for the 11%.
- Proposed an amended pitch. No draft written.

### Changes proposed to the calendar pitch, for Houfu to accept or reject
- Bring in MinLaw's vendor checklist, so the piece has three lists instead of two.
- Say plainly that CCS wrote for developers and deployers, and that the buyer questions are ours.
- Use the CCS finding on office suites to test "something we already own".
- Drop "non-binding" for CCS's own words.
- Soften "what neither list gives": the lists mention testing but cannot supply the tests.

### Houfu's direction
- Agreed to bring out why CCS cares: leaving matters. He added the tension the piece now turns on: proving a workflow takes time and investment, and you must be ready to give that investment up.
- Thesis, spine and beats amended to match. The calendar pitch treated lock-in as one question among several; it is now the centre. Pitch still awaiting approval.

- Mollick's wait calculation is the idea he had in mind for the tension.
- His view on contracts: a one-year renewable term is about right. It leaves time to invest and assess, and keeps a way out.
- The piece is written as opinion, in general terms.

### Draft 1
- Written after he approved the opening and outline. Voice reference: `database-beat-the-agent` (plain first person, links inside the argument).

**Claude's suggestions, not his stated views. Confirm or cut:**
- Keep a tally for two weeks if you have no baseline.
- "A vendor who can readily tell you what their tool does badly is one I'd like to talk to again."
- The NDA example, with an indemnity in the definitions. It is made up.
- "Three months mostly tells you whether people liked the demo", the higher price of a shorter term, and "eight or nine months of real use". The last is an estimate with no source.
- "I haven't built a proper one for my own work yet either": taken from his November post, assumed still true.
- The solo version of McDonough's exit test.
- The final check with finance or the business, and the closing line.

### Voice rewrite
- Houfu ran the draft through his own voice model and settled the result himself. His text replaces the draft word for word. The first draft is commit `58f598c`.

- Houfu approved small fixes where the rewrite had changed a meaning: baseline, tally, test documents, the CCS point on competition, the NDA test, the question 4 "Write down" line, US$, and a stray heading. The excerpt now follows his opening.

### Audit round (substance and tone)
- Verdict: structure holds, voice sounds like Houfu, no drift from the pitch.
- Applied, critical only: the pass mark and confidentiality lines in question 4, three sentences that could be misread, an example of what would make you stop, and a note that some template lines are filled in later. "This year" became "in 2026".
- The stop example is Claude's wording, not Houfu's. He should confirm it.
- Other audit suggestions are held for Houfu, together with Sarah's review.

### Sarah, round 1
- Verdict: serves me. Free, no technical skill needed, and it raises leaving before she has sunk time in.
- Main gap: question 4. No fallback when there is no trial, "pick finished work" sits against "don't upload real documents", and the template has no line for results.
- Cuts she offers: the Axiom paragraph, most of the Mollick run-up, part of the Meenan lead-in.
- Out of scope: what to do with vague vendor answers; using the page to answer a boss with a deadline.
- Her price figures come from search summaries only. Not used.
- Moved the stop example so it follows the tests it refers to.

### Houfu's decisions after round 1
- Took the four additions (no trial, details removed from finished work, results line, early export), the two cuts (Axiom, Mollick) and the grammar fixes.
- He built the legal agent his business users run, and the post now says so.
- Asked for another review as a second opinion. Round 2 goes to Marcus, for a fresh reader.

### Marcus, round 2 (second opinion, final round)
- Verdict: partly serves me. The five questions would survive a real procurement; the contract terms are thinner than the testing advice.
- Fixed, both Claude's errors: a notice period shortens the time to judge a tool, not the months of use; "still misses the indemnity" contradicted the pass mark in question 4.
- Main gap: year-two price, minimum seats, notice and auto-renewal should be asked before signing.
- Also raised: run each task more than once; rerun when the model changes; ask for answers in writing.
- He and Sarah both suggested cutting the Axiom paragraph.

### After round 2
- Houfu took four of Marcus's points: a fourth vendor question on year-two price, seats and notice; answers in writing; run each task more than once; cut the Axiom sentence.
- His own edit in the reading copy: the faster ship may overtake you "later this year", "in this environment".
- Backlinks, three in all: the Excel post (question 1, new), the MinLaw guide post (question 3) and the 2026 predictions post (question 4).
- Tags: AI, LegalTech, Singapore. All in the registry.
- Proofread done.

### Downloadable page
- Houfu asked for the page as something more creative that readers can download. The first version was a fillable PDF styled as a boarding pass.
- **His decision:** "use the altcounsel design. it shouldn't be a form cos im sure no one will use it to fill it up". Form removed.
- Now a one-page A4 cheat sheet in the alt+counsel design system (purple surface, Concourse, keycap): the post's five question headings, with what to write down under each. `before-the-demo-page.pdf` and `.png`. Awaiting his view.
- The HTML source is not in the repo because Concourse is a licensed font.

### Independent audience read (third round, at Houfu's request)
- A fresh reader (in-house lawyer, demo next week) saw only the cheat sheet and the current doc. Verdict: the post served them, and the sheet is worth saving and forwarding.
- Sheet fixes proposed: question 1's second sentence no longer matches the post; add a trial-data warning to question 4; clearer wording where the sheet is read without the post; larger text for phones.
- Post points proposed: a typo and two unclear passages in question 1, and "take a pass at" near the end. The reader would keep the text template for copying.
- Nothing applied yet. Awaiting Houfu's decision.

### Next steps
Houfu is editing further. Then lint, a last check of his edits, and a Ghost draft.
