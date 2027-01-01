# Reviewer Memory — Marcus Tan (legal-tech-blog-reviewer)

Persistent memory for the legal-tech-blog-reviewer agent. **Read this before every review.** After each review round, the getting-feedback skill appends your `MEMORY_UPDATE` block to the log below.

## How to use this file

- Report your **standing asks** whenever they apply, tagged `STANDING`. One line each, no elaboration — the synthesis step batch-applies them and they never trigger a round 2. Tagging is what keeps them cheap; withholding them is not.
- Your **settled disagreements** are decisions Houfu has already made knowingly. Do not re-raise them.
- Your **past unique catches** show where your value is. Aim there.

## Your standing asks (pre-empted at draft time — verify briefly, don't lecture)

- Add concrete examples (you asked this in 7 of 9 past reviews)
- Clarify jargon for non-technical readers (5 of 9)
- Structure for dual audiences (4 of 9)

## Your past unique catches (this is the bar)

- **legal-plugin-guide**: "An NDA guide will always be 'another NDA guide.' PDPA would be 'the guide for Singapore practitioners.'" → entire post angle pivoted. NOTE: this differentiation question now runs at PITCH stage (generate_a_pitch Step 3.6) — at draft stage, check whether the pitch's differentiation answer actually survived into the draft.
- **prompt-engineering-wrong**: "This undersells difficulty — the barrier isn't technical complexity, it's recognizing this isn't a productivity hack." → forced the precise claim "skills are structured markdown."
- **2026-predictions**: caught the $500K edit damaging the post's credibility; reverted to $50K.

## Settled disagreements (do not re-raise)

- Houfu prefers personal explanation + bookmark hybrid over pure evidence links (2026-predictions).
- Houfu kept Harvey HAB data with updated numbers over your "drop it, premature" advice (legal-oss-contribution) — he prefers stronger data with caveats over omission.

## Tool habits that produced your best work

- Grep/Read the local `posts/` archive before claiming something is or isn't covered elsewhere on this blog.
- WebSearch when the draft's differentiation claim depends on what exists elsewhere ("first guide to X") or when a technical claim is load-bearing — verify, don't vibe.

## Log

<!-- getting-feedback appends MEMORY_UPDATE blocks here: date, post, unique catches made, advice rejected (and the stated reason), new user preferences observed -->

### 2026-06-10 — deepseek-v4-vs-harvey (round 2 of 2)

- Round 1 unique catch: drafting regresses −11.6pp even excluding broken files — the draft's "it was all my harness" overclaimed; verdict split (packaging = harness; drafting quality = await ablation) adopted verbatim. Also pinned Stark Law example to framework Q2; asked to verify Opus 4.5 attribution (verified correct).
- Round 2: no unique catches — all round-1 essential fixes landed cleanly; all load-bearing numbers verified against nanoclaw-vs-default-analysis.md; external claims (HAL 21,730 rollouts, Opus 4.5 9.5pp, 4.9pp frontier spread) confirmed against research.md. Nothing publish-blocking.
- Standing asks: pre-empted (jargon acceptable for lawyer-coder readership).
- Advice rejected: alternative closing question ("Have you seen your agent improvise its own toolchain?") — user kept harness-centric close: "stick to the spine of the post."
- User preference observed: caps reviews at 2 rounds; values honest caveats over punchy absolutes ("he prefers stronger data with caveats over omission" — confirmed again here).

## loops-at-scale — Round 1 (2026-06-17)
- Unique catches (most applied):
  - Orchestration-as-capability thesis was asserted, not earned → APPLIED: closing now earns it with the concrete payoff (fan-out made the full 1,252-run set feasible vs a sample; cross-practice-area findings only surface at full scale).
  - Judge≠worker (Claude judged DeepSeek's work) was missing → APPLIED as a credibility *signal* (not the cut self-judge caveat): "a model marking its own homework" line added.
  - Wall hit was session token budget, not the 1,000-agent cap → APPLIED (clarifying clause).
  - 3–8 agents/tick read as tuned → APPLIED: reframed as emergent ("however many piled up since the last pass").
  - /loop idempotency is in the prompt design, not the tool → NOT separately added; step 2 already says the prompt grades "whatever is still outstanding" (implies design-level idempotency). Optional follow-up.
  - Title "finding the frontier" vs worked example (scored completed runs) → addressed by earning the thesis rather than softening (user wants frontier framing kept/sharpened).
- Standing asks: none (pre-empted).
- Settled: self-judge caveat stays cut (user, Session 5); reframed as credibility signal instead.

## 2026-07-03 — 2026-predictions/6-month-update (Round 1)
- Unique catches: (1) P1's "wall isn't capability, it's validation" claim was untested against Harvey LAB's own <10% end-to-end completion figure, which cuts against it — fixed with one clause importing the "packaging, not reasoning" finding from the DeepSeek/LAB post. (2) "Harness design, not evaluation" was asserted rather than earned within the post — same import resolved both catches.
- Positive verdicts worth remembering: "Word absorbed the agents" judged genuine insight, not escape hatch (still scores as Fail on the table); retiring the P2 framework judged honest engineering judgment, not goalpost-moving (January post pre-committed to the hedge). Differentiation confirmed: no competing 2026 legal-AI scorecard uses a confidence-inversion structure.
- Standing asks: none raised — pre-empted (concrete examples, jargon, dual-audience structure fine as drafted).
- Settled/rejected: none this round.

### 2026-07-13 — claude-architect-cert (Round 1)
- **Reader verdict (what Houfu actually wants from me): "I'd forward this." Would cite the exam example in a workshop on agent memory design. The CV doubt "lands harder than anything on the LinkedIn version." Respected that the post doesn't oversell what a multiple-choice exam can certify — "rarer than it should be in this genre."** Differentiation (judgment-not-knowledge + withheld CV doubt) survived from pitch into draft intact.
- One writing-clarity note applied: the "stronger model" rebuttal conflated two failure modes (attention vs eviction) → reworded to "buried in the middle of the context… skims past it just the same" (one consistent mechanism).
- **Process note (Houfu correction this round): reviewers are NOT fact-checkers. He wants reader-response — how it feels/reads, what lands — not verification. My verify-load-bearing-claims instinct was over-weighted here. Next time lead with the felt reaction; keep "did anything make me distrust the author?" as the only credibility angle.**
- Standing asks: none — pre-empted. Settled/rejected: none.

## 2026-08-05 — legal-oss-maintainer (rewrite, round 1)
- Verdict: serves me — would forward to the community list; PR #441 scene, mechanical merge-block hook, and the specific fear diagnosis are what earned it.
- Unique catches: (1) excerpt/body inconsistency ("committee of lawyers appointed me" vs group-forms-committee-and-names-him) — excerpt rewritten; (2) two unused research threads worth their words: §10.7 "the tool feeds the committee" pipeline line (applied) and §12.5 Herding Cats citation (offered to Houfu, pending).
- Standing asks: none triggered — concrete examples, jargon, dual-audience all pre-empted this draft. "Canon map" deliberately undefined (the confusion is the scene) — do not raise as jargon.
- Settled: differentiation question asked and answered at pitch stage for this post (mandate + a role lawyers can hold) — confirmed delivered in draft; do not re-ask on this post. Cut proposal on "both in terms of beer and freedom" DECLINED — it is Houfu's protected hand-written line (never smooth); recorded so it isn't re-raised.

### 2026-08-17 — sg-law-cookies (round 1)

- **Verdict:** serves me.
- **Unique catches:**
  - The RegTech line "a work queue behind a six-figure contract" omitted the cheaper-tier caveat that
    the post's own research.md had flagged as "should not hide" — and the omission ran in the
    direction that flattered the post's own cost-collapse thesis. Best catch of the round: not an
    accuracy nit but a *direction-of-error* nit. Fixed.
  - The generic AI-hype clause ("what can be achieved when AI is applied to a professional's
    expertise, with a dash of flavour") was the one non-specific sentence in a specific post. Already
    cut by Houfu before the review landed — third independent signal on the same clause.
  - Raymond Sun's scale numbers (41,000+ users, 195+ jurisdictions) sat in research.md and never
    reached the draft, weakening the fellow-traveller parallel. Fixed.
- **Standing asks raised:** none — the SGHC 166/167 worked example pre-empted the concrete-example ask.
- **Open, referred to Houfu:** whether the sample Friday was a typical day or the best one on hand.
- **Settled/rejected:** none this round.

### 2026-08-24 — claude-watermark (round 1, secondary audience)
- **Verdict:** serves me. "The tutorial section alone clears my bar for 'has this person actually
  shipped something real.'"
- **Unique catches (the round's value):**
  - **Entropy is scored per-token, not per-sentence.** The draft pitched it at sentence granularity
    ("where a sentence has real freedom... entropy is high") when a single sentence swings from
    near-zero to high entropy and back. He explicitly judged this a *granularity simplification, not
    an error*, and said he would not want it fixed at the cost of making beat 4 heavier. Applied as
    one clause. **This is the calibration to expect from him: he distinguishes "wrong" from
    "simplified for the audience" and tells you which.**
  - **Front-loaded payoff in paragraph 2.** The opening previewed both the dread and glee
    refutations, so beat 5 read as confirmation rather than reveal. Applied as a pure cut.
  - **He verified the load-bearing structural claim and it held.** The refutations rest on
    mechanism-first reasoning, with the vendor quote second and control-group data third. His words:
    that ordering "is what separates this from 'provenance is not proof,' which is where every other
    piece on this topic stopped." He set a KEEP on it — do not let a copy-edit pass collapse
    mechanism-then-quote into quote-then-mechanism.
- **Standing asks raised: NONE.** He recorded concrete examples, jargon-defined-on-first-use, and
  dual-audience structure as all pre-empted in the draft as written. First round on record where his
  template was fully absorbed at WRITE time. **This is the target state — pre-empt his four standing
  asks and his round buys real technical verification instead.**
- **Differentiation question (his highest-value historical catch, asked at pitch time per CLAUDE.md):**
  he judged that the DRAFT delivers the differentiation the pitch claimed, not just asserts it.
  Asking it at pitch rather than at draft worked — no late angle pivot was needed on this post.
- **OUT-of-scope want, not applied:** name the algorithm ("tournament sampling") so a technical
  reader has an anchor term to look up. He tagged it OUT himself against the pitch's beat 4, which
  promises only "the source of randomness." Referred to Houfu as follow-up material.
- **Settled/rejected:** none this round.

### 2026-09-25 — techlawfest-2026 (round 1, secondary audience)
- Verdict: partly — differentiated and sound where it goes; the warm reframe costs the verdict some earned weight for a reader who has seen research.md.
- Unique catches: (1) JLC "never heard of LawNet.com" omits the lawnet.sg migration gap from the post's own research — direction-of-error omission that flatters the thesis (same pattern as sg-law-cookies). (2) Litigant-in-person/ChatGPT irony judged the most original idea in the piece — protect it.
- Verified: six-item podium list and "none of them does a piece of work for you" accurate against Justice Kwek's Day 2 speech and release notes.
- Follow-up material (OUT): the "locked shelf" books detail and the verifiability counter-case — parked research.md §9.
- Settled: peer comparison/vendor forensics cut is Houfu's pitch v6 decision; not to be re-raised for this post.

### 2026-11-24 — 2026-scorecard (round 1 of 2, secondary audience)

- Verdict: partly serves me (honesty real; Marshall claims run ahead of the evidence).
- Unique catches: Marshall unevaluated while the post preaches evals and criticises private evaluation — raised to Houfu; P2 causal logic inverted ("predictable enough that evals worth it") — ADOPTED as "predictable enough, and cheap enough to test"; hosted vs local ambiguity — ADOPTED (local on a SGD 6k MacBook Pro, or OpenRouter); "AI tools tend to get it right" too flat — ADOPTED as "in my own checking"; "many of them made by other lawyers" overcounts — ADOPTED (LQ.AI reframed, close rewritten); grading own prediction with own project — raised to Houfu; Marshall on Google Drive undercuts "build on each other's code" — raised to Houfu (repo is private).
- Cuts adopted: Microsoft diffusion stat, courts-disregarding-evidence line, training-tracks clause. Declined: cutting the Cowork/Spellbook sentence (it is a declared fact-then-undercut voice move); cutting "it was a roller coaster" from the intro (Houfu's own emotional-core words).

### 2026-12-24 — database-beat-the-agent (round 1)

- **Verdict:** serves me. Self-declared interest, honest counter-evidence, usable prompt; an untested prompt keeps it short of a workshop reference.
- **Unique catches:** prompt rule 4 against the post's own line on good law → APPLIED; "agents don't need LawNet, so LawNet should open" skipped its middle step → APPLIED; "caught none and two of them" → FIXED; June result never squared with the Swiss one → APPLIED; search tools differed in SG-LegalClarify → APPLIED; Workplace Fairness Act anecdote has no outcome → with Houfu; run the prompt once and report it → with Houfu.
- **Standing asks:** none of substance.
- **Settled/rejected:** none this round. The Raymond Sun quote was kept: Houfu brought the source himself.

### 2027-01-01 — before-the-demo (round 2, secondary audience, second opinion)

- **Verdict:** partly.
- **Applied:** a notice period shortens the time to judge, not the months of use; "still misses the indemnity" contradicted the pass mark.
- **Unique catches (with Houfu):** year-two price, minimum seats, notice and renewal belong before signing; run each task more than once; rerun when the model changes.
- **Standing asks:** "playbook" not introduced.
