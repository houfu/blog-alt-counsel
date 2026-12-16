# Discussion: year-in-review-2026 (personal year-end reflection)

## 2026-12-10 — Session 1: survey, then structure

**User's ask (verbatim):** "It's time to work on my year end post. Spend some time looking through our post. If you have Google drive, you can also see some of the talks and work I have done abiut legal ai and stuff. Let's them decide on how we can organise it. I'll also share some of my own perspectives."

**Privacy rule (user decision):** "focus on things which involve me alone personally." Other people, organisers and organisations stay unnamed unless he names them.

### Lineage
- The 2026 predictions scorecard (published 2026-11-25) put "the personal reflection on the year" and 2027 plans out of scope as separate posts. This post is the reflection. Open: 2027 in or out.
- Precedent: `my-voice-worked` (Feb) was written "100% by hand" because the agent "do[es] poorly at personal posts". Open: how Houfu wants to split the writing.

### What the year looked like
- About 29 posts. Cadence: 3–4 a month until July; Sep 1 · **Oct 0** · Nov 1.
- Talks: Jan panel (the speaking debut in `my-voice-worked`) · Jun/Jul two builders'-cohort talks · Jul a compliance-conference closing session · Aug a panel · Dec a five-minute lightning talk, "Vibes Are the Benchmark (For Now)".
- Lesson carried from year-in-review-2025: verify every number before the pitch locks.

## 2026-12-10 — Houfu's structure (decisions)
1. **Becoming a public speaker.**
2. **Open source contributions.**
3. **Sustainability / infrastructure** (decided). User: "the reason why I could write one every week for several month was AI assisted but once more activities came out it faltered, especially in the last few months. Infrastructure has to be worked on. This includes not only the writing machine but also my second brain."
   - The writing machine: this repo (skills, hooks, voice guide rebuilt in Aug from his hand edits, reviewer memory). 132 of 193 commits in 2026 carry a Claude co-author line.
   - The second brain: `houfu/second-brain`, started around 22–23 Nov, with a daily intake and a dashboard (his points, the sources bearing on them, points in tension). The pitch skill already reads its notes first.
4. **Final reflection: integration.** User: "This was probably the first full year where my day job and night job collided. It would be great if I would muse about what this means for the future."
   - "AI was watching me" (his favourite SCCE slide idea, his words): "the access of data and openly sharing of opinions turn AIs powerful processing powers on me. Personality wise I might be fine with it but I don't know about others." Not found verbatim in the deck or notes; Houfu to write it in his own words. Proposed as the hinge of the integration section.
   - Default: name only day-job details already public in his posts.

## Reference material (for Houfu; not post content)
- `research-voice-model.md`: his question about training a small LLM to write like him. Houfu: "It's a thought."
- `research-peers.md`: his question "can I say I am far ahead of my peers?" Short answer: avoid "far ahead"; the combination is rare, not the parts.
- User: "the research is for my reference. Don't over index it."

## 2026-12-10 — The conclusion (Houfu)
- User (verbatim): "There's a conclusion. Which is I don't really know what the future will be like for me personally"
- The same uncertainty is already on the record: Jan (`legal-ai-autonomy`) "the constant worry that my current job will be gone tomorrow"; Jul (`claude-architect-cert`) the job rejection, "Would it change soon? I hope so." Open for Houfu: is December's "I don't know" the same worry, or a different kind?
- Implication proposed: an ending of "I don't know" argues for keeping 2027 plans in their own post.

## 2026-12-10 — PITCH v1 drafted
- User decisions: keep 2027 separate. On the ending (verbatim): "im sorry to say it feels the same. there are big changes everywhere, but when i look i don;t see it happening" — December's uncertainty is the same as January's. The close states it once, plainly, with no plans.
- Pitch v1 in `pitch.md` (188 words). Working title "The Year My Day Job and Night Job Collided" (not settled). Budget 1,800. Wei Lin primary, Sarah secondary (the last five pitches: wei-lin ×3, sarah, marcus).
- Verified: cadence from frontmatter (Jan–Aug 2–3 a month in the repo, plus two Ghost-only posts; Sep 1, Oct 0, Nov 1); "close to a post a week" is Houfu's lived framing and roughly holds for the first half. Commit share 132/193.
- Diagnosis test: the drop lines up with talks, maintaining and the day job, not a broken writing machine, so the second brain is framed as a bet, not a fix.
- Second brain checked (Step 1.8): its index covers Singapore legal topics; no note on this subject.
- Open, marked [HOUFU] in the beats: the opening moment; how speaking feels now; did LQ.AI get company; the "AI was watching me" line in his words.

## WRITE v1 — 2026-12-10

- Read the voice guide in full; sampled live voice from my-voice-worked, legal-oss-maintainer, 2026-scorecard.
- Draft `year-in-review-2026.md` created: ~1,280 words against an 1,800 budget, deliberately lean because Houfu expects heavy hand editing (and his edits mostly cut). Lint clean.
- Slug: `day-job-night-job-collided` (working title kept: "The Year My Day Job and Night Job Collided").
- Four `[HOUFU: …]` placeholders left: the opening moment; how speaking feels now; whether LQ.AI got company and the hour a day fell; the "AI was watching me" line in his own words.
- Lint caught a narrated bookmark lead-in before the My Voice Worked card; moved the "longest time writing about public speaking" callback after the card.
- Not quoted: "I can't just walk away" (from the cowork-rugpull pitch, not the published post).
- Pushed to Ghost as a DRAFT: post_id `6b1aa2aa49e3b8000118894b`. **Ghost is now the working copy.** Houfu edits there; final sync once at close (`npm run sync-ghost day-job-night-job-collided`), merging his edits back.
- REVIEW not started: Houfu will say when.

## Houfu's hand edit on Ghost — 2026-12-15

Pulled the Ghost draft (updated 2026-12-15 14:17 UTC) into the local file so it can be linted and reviewed. This is not the final sync. 1,570 words; lint gives 0 errors and 3 warnings (internal links missing ?ref, empty alt text on 2 images, "day job" arriving late).

What his edits show (voice preferences for future drafts):
- **Replaced the October-gap opening** with day-job vignettes: presenting his builds at a global meeting of colleagues, "Like Dr Frankenstein", and legitimacy (2022 document generator paid from a *welfare* budget, now an official legal budget line supported by IT).
- **Kept the speaking/maintainer/infrastructure/collided skeleton and the H2s.** Added mentoring at the LegalQuants AI Residency (4 mentees), the 200-slide SCCE deck, and the GitHub contribution graph showing review work, not only commits.
- **Wrote the sharpest admission himself:** "The more I tuned the workflow, the more I hated how I sounded here." He also added lying awake thinking about computer games he no longer plays.
- **Brought the personal small model into scope.** The pitch had it out of scope; he chose to include it.
- **Dropped the "I don't really know" close.** It now ends on "I'm still excited every day, a bit tired and fearful. Do you feel the same way too?" To be confirmed at the pitch checkpoint.
- Lesson: my scaffolding sentences were mostly cut or orphaned ("That has been good for both, mostly" now has no antecedent). Draft less connective tissue for personal posts.

## Pitch checkpoint and fixes — 2026-12-15

**Pitch amended, confirmed by Houfu.** The opening is now day-job legitimacy, not the October gap. The close is now "excited, tired and fearful", not "I don't know". The personal small model is in scope.
- *Why the pitch was wrong:* the opening was chosen from data (the cadence drop), not from a moment he lived; I left it as a placeholder. The close took his first statement ("I don't really know") as the conclusion, but writing the section produced a sharper one. Pitch-time check that would have caught it: ask for the lived opening moment and the closing feeling *before* locking the beats (voice principle 8: the user leads on vulnerability), rather than leaving [HOUFU] placeholders in the pitch.
- His closing idea, in his words (chat, 2026-12-15): AI "showed me that the limits of my capabilities were in my mind and that I had more to give. It's unclear in my mind whether the environment I'm in is prepared to accept what I am capable of, but I'm ok with that, as long as I know that I have tried my best and any failure is not for want of trying." Added to the close, lightly edited.

**Fixes applied (Houfu agreed: tread carefully about other people and what his employer might read):**
- Boss line depersonalised ("It was treated as a perk, a harmless side project").
- New-job line removed ("that job doesn't seem to exist here").
- "Not many others like me" / "very unique skill" changed to an invitation ("needs a partner, talk to me").
- Unsupported "90% commits" claim replaced with his own before/after.
- Dangling "both" fixed. The slide quote now appears once (caption shortened, alt text added). The duplicate "wild year" removed.
- SCCE spelled out; the mentoring line clarified ("four this year, each spending a month building a project", to be checked by Houfu). Typos fixed; ?ref added; alt text added.
- Emma Robinson LinkedIn card kept: his own public post; flagged once.

## Review round 1 synthesis — 2026-12-15

All three reviewers: **partly serves me**. Consensus: "collided" is told, not shown; the "whispers at you" slide is orphaned from "limits in my mind"; the cadence numbers are missing; there seem to be two second brains; cut the Legora line. KEEP lines: welfare budget → budget line, Frankenstein, "hated how I sounded", the games line, the close. The full findings are in the reviewer memory files.

**Applied (Houfu: "apply the ones which are straightforward"):** cut the Legora/AI-glasses sentence; "would talk" → "talked"; moved the scorecard card into the collision section after "legitimacy and traction at work" (it had read as "the rest of the year"); replaced the "intriguing" opener with "I'm still surprised I kept this blog going at that pace for so long."; added the cadence ("From January to August, I published two or three posts every month. In September I published once. In October, not at all." Verified from repo frontmatter); "in my experience" on the frontier-model claim; "Blogs may not be as popular"; dropped "the foregoing" and "beyond my expectations". 1,564 words, lint clean. Pushed to the Ghost draft.

**Left for Houfu to write on Ghost:** one lived collision moment; whether the work and blog second brains are the same thing; the answer to August's "Ask me in December" (the hour a day, and company); the talk count; what "fearful" is about and whether "I had more to give" is the whisper winning; whether to keep the "environment… prepared to accept" line knowingly. Optional (Wei Lin): the January Jamie Tso GitHub bookend, "I wrote this one by hand", the irony of building more infrastructure, and the stage as the place he admitted being wrong.

## Scheduled and final sync — 2026-12-16

Houfu scheduled the post for **2026-12-17 01:18 UTC (09:18 SGT)**, slug `day-job-night-job-collided`. He chose excerpt option 2 ("In 2026 I spoke on stage…"), not the specifics-first option I recommended. Ghost content and metadata are synced back to the repo once (status: scheduled). This is the single final sync.

**His final Ghost edits (voice preferences for future posts):**
- Answered the "two second brains" question in four words: "my second brain *at work*".
- Gave the talk count as "no less than 3 times… in a public space" (lower than my six; he counts only public stages).
- Answered the LQ.AI question with a failure, not a number: he couldn't use LQ.AI at work because it "wasn't ready to endure day to day work", and he "felt quite despondent", but "still had fun". He did not answer August's hour-a-day question directly.
- Wrote the collision himself: night-job skills let him "whip out something during the day"; open-source management made project management at work easier. "That's a shade of the new lawyer, I believe."
- Replaced the "environment… prepared to accept" line (the employer risk) with a comparison to other jurisdictions: "or I am just in a place where these things are less important." Same feeling, less pointed at his employer.
- Cut my leftover "Bringing the two together has been good for both" scaffolding entirely.
- Declined to set up "fearful", and left the whisper/"more to give" tension unaddressed: his call, no more finessing.
- Turned "co-existing" from italic to bold.

**Process failure (mine):** my publish-lexical push on 2026-12-15 silently DROPPED the Emma Robinson LinkedIn bookmark line (its title contains "|", likely swallowed as a table row); the converter's dry-run output has no trace of it. My push also converted his inline link to the open-source post into a mid-sentence bookmark card, which left a stray "." (he fixed it by hand). Lesson: diff the Ghost content after every push, and fix the converter on a separate infra branch. The internal link he restored lost its `?ref=` (lint warning, harmless).
