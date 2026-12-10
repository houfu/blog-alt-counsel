# Discussion: year-in-review-2026 (personal year-end reflection)

## 2026-12-10 — Session 1: survey, then structure

**User's ask (verbatim):** "It's time to work on my year end post. Spend some time looking through our post. If you have Google drive, you can also see some of the talks and work I have done abiut legal ai and stuff. Let's them decide on how we can organise it. I'll also share some of my own perspectives."

**Privacy rule (user decision):** "focus on things which involve me alone personally." Notes and the post keep to Houfu's own work; other people, organisers and organisations stay unnamed unless he names them.

### Lineage — what this post is (and isn't)
- The 2026 predictions scorecard published 2026-11-25 (`2026-scorecard/`). Its pitch put "the personal reflection on the year" and "2027 predictions or plans" out of scope as separate posts. This post is the personal reflection.
- Open: does 2027 fold in here or stay separate?
- Precedent: `my-voice-worked` (Feb) was written "100% by hand" because "My blog (coding) agent seem to do poorly at personal posts". Open: how Houfu wants to split the writing.

### Blog survey (2026)
- About 29 posts Dec 2025 – Nov 2026.
- Cadence: Jan 3 · Feb 4 · Mar 4 · Apr 2(+1) · May 3 · Jun 4 · Jul 2 · Aug 3(+1) · Sep 1 · **Oct 0** · Nov 1. In `legal-oss-maintainer`, the maintainer hour "comes out of my own projects, and out of this blog".
- Threads: Cowork and the Word problem; agents and benchmarks; open source and the maintainer role; Zeeker and open legal data; Singapore policy; the lawyer-builder identity.

### His talks this year (venues kept generic)
- **Jan:** a panel on AI incident response — the speaking debut written up in `my-voice-worked`.
- **Jun / Jul:** two talks to a builders' cohort (finding ideas; writing PRDs).
- **Jul:** a closing session at a compliance conference — "Someone always decides"; "You're not using the tool. You're ratifying it." Own retro: "minimal notes and no memorisation… works".
- **Aug:** a panel — "I did not merely miss the prediction; I missed in the opposite direction."
- **Dec:** a five-minute lightning talk, "Vibes Are the Benchmark (For Now)" — tested his own drafting skill; it "lifted no model".
- Arc: risk (Jan) → hidden costs of success (Jul) → builder craft → the wrong-way prediction (Aug) → evidence over vibes (Dec).

### Repo facts for the "writing machine" angle (verified 2026-12-10)
- 193 commits in this repo in 2026; 132 carry a Claude co-author trailer (~68%).
- `docs/Houfu_Voice_Guide.md` was rewritten in Aug 2026 from "six months of Houfu's own edits": thirteen rules mined from his hand edits.
- Reviewer personas keep memory files of his "settled disagreements" (`docs/personas/memory/`, 337 lines).
- The session-wrap hook reads each session transcript to record his decisions.

### Lessons carried from year-in-review-2025
- Verify every number before locking the pitch (that pitch said 444 articles; the real figure was 27).
- Validate tags early; backlinks are a required step.

## 2026-12-10 — Houfu's structure (first pass)
- **Three events:** (1) becoming a public speaker; (2) open source contributions; (3) not yet decided.
- **Ending: reflections.** His favourite slide this year: working with and evaluating AI so much, he realised he was not working with AI; AI was watching him. "Not in a corporeal sense, but the access of data and openly sharing of opinions turn AIs powerful processing powers on me. Personality wise I might be fine with it but I don't know about others."
- Proposed third angle (Claude): the writing machine behind this blog, which had to study him in order to write like him. Awaiting Houfu.
- Slide: Houfu says it's in the SCCE talk. Neither the deck text nor the speaker notes contain "AI was watching me". Nearest: "The always-on machine doesn't only whisper at your colleagues. It whispers at you."; "I use it more than anyone else" / "The chatbot pulls from my own content"; the eyes closed/eyes open section. Asked Houfu to write the line in his own words.
- Houfu floated: "Perhaps I should train my own small llm to write like me." Reality check: about 50,000 words of 2026 published prose; the hand-edit corpus (`docs/voice-edit-corpus-2026-08.md`) is about 1,000 words. His Dec talk found a small model got worse with extra instructions (45→29). Suggested placement: a 2027 appointment in the close, not a fourth event. Tension to raise: `my-voice-worked` ended "As long as you use your real voice."
- Houfu: "It's a thought." He asked for a background assessment (useful for posts and video narration). Report in `research-voice-model.md` (local, uncommitted). Bottom line, all thresholds estimates: an editor model that cuts like him needs ~100–300 edit pairs (git holds ~138 clean pairs, maybe 100–250 usable); a writer model needs ~40k–100k words (he has ~60k published, but mostly Claude-drafted and Houfu-cut; purely hand-written is likely <5k). Spoken register needs talk transcripts. Voice cloning: seconds zero-shot, 5–30+ min to fine-tune. Cost ~US$5–15 on a rented GPU, or free on his Mac. Best first step: build the eval, not the model. Possible post beat (his call): a model trained on "my" posts would partly learn Claude's voice.
- Caveat: external sources seen as search excerpts only; verify DITTO and the other studies before quoting any of them.

## 2026-12-10 — Final part: integration (Houfu)
- User (verbatim): "I think the final part of my reflection should be about integration. This was probably the first full year where my day job and night job collided. It would be great if I would muse about what this means for the future"
- Evidence of the collision already public in his own posts: business users run his legal agent in their own Copilot (scorecard); colleagues prefer Cowork, so "I can't just walk away" (cowork-rugpull); the compliance chatbot he built and uses "more than anyone else" (SCCE talk); usage logged at work at ~50% (scorecard); the maintainer hour "comes out of my own projects, and out of this blog"; the cert and "I code. I law. Nobody said I had to pick."
- His own SCCE line that fits: "A chatbot you maintain is a system that follows you into your weekends."
- Proposed (Claude): "AI was watching me" becomes the hinge inside the integration reflection. Once the jobs merge, the work data and the openly shared opinions sit in the same place. Awaiting Houfu.
- Open: how much of the day job can be named publicly — default to what's already published.

## 2026-12-10 — "Am I far ahead of my peers?" (Houfu's question)
- User decision: commit authorised ("I think you can commit and go deeper into this").
- Question (verbatim): "is my personal experience unique among lawyers in Singapore and others? Can I say I am far ahead of my peers?"
- Research in `research-peers.md` (search excerpts only; open each URL before quoting). Verdict: ahead of the median Singapore lawyer on depth (92% of new lawyers use AI; his ~50% of tasks is a different, self-logged measure). The combination is rare (in-house + builds for his employer + OSS maintainer + public writer). Typical, not ahead, among lawyer-builders. Behind resourced firms on scale. "Far ahead of my peers" and "first lawyer in SG with the CCA" are not defensible. "Ahead of the curve, in the front pack" is.
- Before quoting: side-by-side check of his submission vs MinLaw para 20(a); "147 legal quants" unverified (directory page said 112 in May 2026).
- Privacy fix: the research agent consulted LegalQuants' private community chat. Member quotes, dates and partner-seat details were removed before commit; the file only notes that private discussion was consulted, not quoted.
- Claude's steer: the more interesting thread for "integration" may be circumstance (in-house latitude to build for his own users), not ability.
