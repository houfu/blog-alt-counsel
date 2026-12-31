# Discussion: database-beat-the-agent

## 2026-12-24: folder created, first draft written

- Houfu asked to start a draft on the standing idea, picked on 21 December as a LinkedIn field note. Written as a blog post because he attached this repository for it. He can switch it back to LinkedIn.
- He has not approved this pitch yet. pitch.md was written alongside the draft so the two can be read together.
- Voice reference: `2026-scorecard` and `techlawfest-2026` (plain register, quiet close).
- No audit or reviewer round has been run. They should wait until he has edited the draft and settled the pitch.

### Where the claims in his voice come from

| Line in the draft | Source |
|---|---|
| June result, ten points, 2,200 tasks, closed set of documents | June post |
| "This may support my work with zeeker" | His own note when he saved the link |
| Marshall: October, same model, borrowed statutes and Hansard | LinkedIn, 4 October; `2026-scorecard` |
| "Where the content was thin, so was Marshall" | His SMU lightning talk, December |
| LawNet pilot API; no access to the content API | `2026-scorecard` |
| The eval not yet written | `2026-scorecard` (November); assumed still true |
| SOLID paired with Marshall and Zeeker at a workshop | LinkedIn, 9 December |
| Zeeker is free, five minutes to connect | `ect-no-lawyers-zeeker` (May) |

### Suggested by Claude, not his stated view: confirm or cut

- "I don't think June was wrong": the argument that Harvey's benchmark fixes the reading, so only the harness could move.
- Zeeker looks more like the court decisions server than like OpenCaseLaw.
- "This study is a decent template for one."
- The three questions under "Ask what it reads".
- The closing line.

### [HOUFU] prompts left in the draft

1. His reaction on reading the study. Looked in: his saved note, LinkedIn posts, earlier posts.
2. A real case of Marshall coming up short for want of a source. Looked in: LinkedIn posts, `2026-scorecard`, his SMU talk.

### User decisions

- 2026-12-24: keep the section "The bookcase gets a point back" ("Keep it"). Suggested by Claude, accepted by Houfu; its prompt is removed from the draft.

### Next session starts here

- Houfu wants to draft this post in a code session in this repository. Work on branch `claude/project-thread-kbii29`; the draft is not on `main`.
- Start with the two [HOUFU] prompts: ask him, don't fill them in. Then the suggested lines listed above.
- The pitch is not approved yet. Settle it before the audit round and the reviewers.
- `npm install` is needed before the linter runs.

### Before publishing

- Fill or cut the two prompts. Re-check the study and the Zeeker count.
- Decide on a members-only break, a feature image and the title.

## 2026-12-24 (second session): his reaction, and a gap in the argument

Work moved to branch `claude/gallant-franklin-yobycv`. The draft text has not been changed.

### Houfu's words (use these; do not smooth)

- On why the study supports his work: "web access has shown to make huge improvements in agent's work. This is in that Swiss Study and then in SGLawVerify (check the actual name of the IMDA study)". The name is **SG-LegalClarify**.
- "The interesting question is whether it makes sense to connect to a true legal database. These cases don't really show that."
- On LawNet: "I actually think this provides a stronger case for LawNet to open itself to agents (I can see that they have a limited trial?) but it's a bit ridiculous because they are nowhere near that and not certainly for your agents"

### Correction to carry into the draft

- The Swiss study did not test web access. It tested legal databases against nothing. SG-LegalClarify tested web search against nothing. Neither tests a legal database against the web, so his question stands. No independent Westlaw or Lexis comparison was found (see research.md).

### Open, for Houfu

- Whether his question becomes the turn of the post. That amends the pitch, which is still not approved.
- The LawNet section: from "gets a point back" to the case for opening to agents.
- The Marshall example, and the confirm-or-cut list above.
- Accuracy fixes found: Zeeker's judgment text is searchable but not distributed; "Zeeker is free" was "free for now" in May.

## 2026-12-24 (second session, continued): pitch amended and draft rewritten

- Houfu: "i think it'd be helpful for readers to know how to instruct their agents to search the web. the lq-plugin-oss regulary skill has a good example of how to balance searching the wide web with authority and precedence".
- **Why the first pitch was wrong:** untested diagnosis. It took "database against nothing" as proof that a database is the lever, without asking what the study left out. Asking "compared with what?" at pitch time would have caught it.
- Rewritten around his question. New: the evidence gap, the regulatory skill, a copyable prompt, LawNet as the case for opening to agents.
- Cut: "I don't think June was wrong", Marshall (he had no example to hand), the paired-servers result, the three questions, the list of Singapore pieces.

### Written by Claude in his voice: confirm or cut

- "The web can get an agent to the right answer. Where it seems to fall short is on whether the source is authoritative..."
- Rules 2 (eLitigation) and 4 (courts) of the prompt, which the post calls "my addition".
- The eval comparing three agents, and needing LawNet for the third.
- "The best example I know is the regulatory skill".

### Before publishing

- Open Vals, the German statutes paper, OpenAI's page and SAL's release: their figures come from search results only.
- Test the prompt on at least one agent.
- Does the title still fit? The post now says the database's win over the web is unproven.

## 2026-12-24 (second session, continued): his answers

- **Title:** he asked for a change. Now "Does Your Agent Need a Legal Database?" (Claude's suggestion). Slug and `ref` values changed to match; the folder keeps its name.
- **The skill:** "I have used the skill myself to check the employment law status of the Anti-Discrimination Act in Singapore. It distinguished between sourcing and finding, in that sourcing is reserved only for official materials. this helps me to distinguish between what i have found and yet not necessarily exclude too quickly other materials that are available."
- **Raymond Sun:** "In the datasets space, Raymund Sun found that agents have difficulty looking for law in non traditional countries. so this is important to be greedy yet discerning at the same time. (This might have some bearing on question 3."
- **His view:** "agents can get to the right answer without commercial legal databases. it's important for such databases to prove value by not being just there, which is something i didn;t like lawnet to be about. (to be fair, they did try to up their citatorish functions)"

### How these were handled

- "Anti-Discrimination Act" is written as the Workplace Fairness Act. Assumed: confirm.
- "Raymund" is written as Raymond Sun, of the Global AI Regulation Tracker and LegalQuants. The finding was not located in a public search. One [HOUFU] marker asks for the link. Do not publish the claim without it.
- "Greedy yet discerning" now shapes prompt rules 1 and 6, and the eval marks finding and sourcing separately. The eval wording is Claude's reading of his remark on question 3.
- Added by Claude: "Whether a case is still good law is hard to work out from a web search, and I'd love my agent to have that."

## 2026-12-24 (second session, continued): Raymond Sun's source

- Houfu supplied the LinkedIn post, so the last [HOUFU] marker is closed. Raymond Sun confirmed.
- His point is quoted as experience, not as a finding, because his published results show no regional gap (see research.md). "That matters more for a place like Singapore" was cut: his point is about non-English sources.
- His traps shaped prompt rule 7 and the eval paragraph.
- Still open: the Workplace Fairness Act assumption, what the skill told him about it, the "good law" line, pitch approval.

## 2026-12-24 (second session, continued): pitch approved, review starts

- Houfu: "yes the Workplace Fairness Act, keep the line, pitch approved". The kept line ("Whether a case is still good law...") is now protected in the pitch.
- He did not say what the skill told him about the Act's status, so the draft doesn't either.
- Frontmatter tidied to fit the approved pitch: "neither is wrong" dropped from the voice moves, differentiation and framing risk updated.

## 2026-12-24 (second session, continued): audit round applied

- **Main fix:** "agents can get to the right answer" followed three studies, two of which favour a curated collection over the web. It is now stated as his view, and the post says the question isn't settled.
- **Factual slip fixed:** June was over 2,200 runs, not 2,200 tasks (the June post's own discussion.md records the same correction).
- **Prompt fixed:** rule 2 barred quoting the regulators' guidelines that rule 5 asks about; rule 7 now covers cases. The post says the short version is untested: test it, then remove that sentence.
- Added: Swiss-law and blog-post caveats, "too close to rank them", Raymond Sun's LegalQuants link, Zeeker not commercial and "free for now".
- Cut: the statutes 80% result, repeated statements of the thesis, the Global South clause of Raymond's quote.
- Not applied: CaseFacts (kept in research.md); a separate heading for the eval.

## 2026-12-24 (second session, continued): Marcus, round 1 of 2

- **Verdict:** serves me; he would forward it. What earned it: the declared interest, "I can't say the question is settled", and finding against sourcing.
- **Applied:** see the reviewer's memory file. Zeeker moved next to the prompt.
- **Waiting for Houfu:** run the prompt once on a real question; what the skill sourced and only found on the Workplace Fairness Act; what changed in LawNet's citator.
- **Beyond the pitch:** vendor comparisons of database connectors against web search in finance (edgar.tools, Daloopa); a link to connect Zeeker.

## 2026-12-24 (second session, continued): his run of the skill

- Houfu: "i just ran it today. so you can see what it did. i know that SSO tries to block agents, so that's an interesting finding that might affect how we see things".
- The Act example now reports the real result. New section: "The official source has to let the agent in".
- **Written by Claude, confirm:** "An agent can do without a commercial database only if the official sources let it in", and "just as there is for Statutes Online". This narrows the approved thesis.
- "Tries to keep agents out" rests on his knowledge and the reported 403s, not on the 404 in this run.
- The prompt now tells the agent not to work around a refusal.
- Raymond Sun's quote was cut for length; his post is still linked.

- On "An agent can do without a commercial database only if the official sources let it in", Houfu: "i think that is halfway there. a lot of official sources try to block and some are not even aware or care. i think that will change. (although not necessarily for the better i think)". Used almost verbatim. He hasn't said what "not for the better" would look like: ask, don't fill in.
- Houfu: "more official sites will block agents once they notice them but some will do so because government at some level try to promote open access to information. SSO is a very curious case. yes, they do aggressively block robots, but they have some of the more progressive terms that make it more permissive and more clear about the boundaries of the data (zeeker will soon feature its own statutes database within the next few weeks)".
  - "Some will do so" is read as "some will let agents in": confirm.
  - Statutes Online is now credited for its terms; "just as there is for Statutes Online" was cut from the LawNet section.
  - The post says "soon" for Zeeker's statutes database. **At publishing, check whether it is live**, and whether the interest declared near the top should mention it.
- Houfu confirmed: the MOM reply is dated 2026 (now used in the post); "do so" means let agents in.
- **Publish now**, not after the statutes database: "my blog is not a development news log for zeeker". The "soon" line is cut. Applies to later posts too.
- Backlink added: the November predictions post, beside the eval.

## 2026-12-24 (second session, continued): Sarah, round 2 of 2

- **Verdict:** serves me. Fixes applied are listed in her memory file. Both reviewer rounds are used.
- **For Houfu:** does one page opened for one question count as "automated extraction" under the Statutes Online terms? The post doesn't say.
- **Beyond the pitch:** should a team that already pays for LawNet keep it; how to install the LegalQuants skill.
- **Not possible from this session:** publishing to Ghost (no credentials) and opening the outside sources (blocked).

## 2026-12-24 (third session, local): pitch brought up to the draft; Wei Lin added

- Houfu asked for Wei Lin after Marcus and Sarah had used both reviewer rounds: "Run Wei Lin". Recorded as an override of the reviewer round cap. His standing preference is all three reviewers on every post.
- **Pitch amended to follow the draft, not the other way round.** The thesis now carries "only if the official sources let them in", which is his own narrowing from the second session. The beats gain "The official source has to let the agent in", drop the statutes result the audit cut, and use the draft's headings. The word budget is unchanged.
- **Why the pitch was behind:** not a pitch-time miss. The narrowing came from his run of the skill, which happened after the pitch was approved. The pitch just wasn't updated when the draft took it in.

### Wei Lin, round 3 (by override)

- **Verdict:** partly serves me. She would save the prompt and screenshot rule 6, but "the commentator carries the post and the builder only bookends it".
- **Her one thing:** answer his own note. The post opens on "This may support my work with zeeker" and never says whether it did.
- **Net length:** +131 / -133 words, so her asks fit the budget only if her cuts are taken with them.
- **Nothing applied yet.** Most of her asks need his answers or touch his own words. The full list is in her memory file.
- The workflow gate did not add this round to `.workflow.json`; the override is recorded there, and this entry is the record of the round.

### Sources opened in this session (the second session could not)

- Match the draft: the Swiss study's table and "at least 14.7"; SG-LegalClarify 53.8% and 63.0%; Vals 200 questions and about 80% accuracy; the German statutes abstract; OpenAI 54.0% and 38.7%; Zeeker 11,110 judgments and no legislation.
- Vals authority figures: the page confirms a 6-point gap; 70% and 76% were not seen directly.
- **Still unopened:** the Statutes Online terms (403) and SAL's release (bot check). Open both in a browser before publishing.
- **Not confirmed:** the Ministry of Manpower reply "in November 2026". Zeeker's Hansard index has a sitting on 4 November 2026, but its only reports titled with the Workplace Fairness Act are from 8 September and 7 October.

### Next

- After the review fixes are settled, Houfu wants the draft put through the voice desk.

## 2026-12-24 (third session, continued): first half redrafted around what the studies show

- Houfu, on Wei Lin's reading that the first 500 words felt like a literature note: "this feedback looks dangerous. i havent read your draft myself by the way. is the framing correct? we shouldb't be overly academic but focus on what the studies are showing". Then: "Redraft it".
- **He has not read the draft.** Everything in it that is not quoted in this log as his words is Claude's, and waits for his reading.
- **What changed:** the section "I couldn't find proof that you need Westlaw or Lexis" was a bulleted list of three studies, each with its method and limits. It is now prose that says what they found: on the one independent test the web was as accurate as the legal tools; it trailed on the authority of its sources; the German study found the version problem; OpenAI's own test goes the other way. "I can't say the question is settled" stays.
- **Not taken from Wei Lin:** "answer your own note". Zeeker is the local case, not the subject (pitch), and he has not endorsed the ask.
- Voice reference unchanged: `2026-scorecard` (plain register, quiet close).

### Written by Claude in this redraft: confirm or cut

- Opening claim now ends "and the official sources let them in", to match the amended pitch.
- "Web search helps too."
- "Some caution:" in place of "Some reasons to go slowly", with the limits in one sentence.
- "It trailed them by 6 points on the authority of its sources, where citing a lower court or an amended law costs marks." The 6 points and the marking rule were read on Vals's page. The earlier "70% against 76%" came from search results and was not seen there, so it is out.
- "found a similar gap", and "The researchers' own collection, searched by date, did better."
- "One result goes against the web on the answer itself", and "searches OpenAI's own legal index".
- "But in the two independent studies, the web fell short on the source: whether it is authoritative, and whether it is the right version."

### Cut to stay inside the budget

- "With nothing to read, the choice of harness barely registered" (the table's first row shows it; also Wei Lin's cut). The June line Marcus asked for stays.
- "Westlaw and Lexis weren't in it" from the Vals sentence; "this year" from the German one.
- The draft is 1,423 words against a cap of 1,430. Wei Lin's other cuts are where the room for her additions and his three answers would come from.

### Still open

- His three answers (did the study support Zeeker, if he wants that in; the eval's arms and a date; whether eLitigation lets agents in), Wei Lin's fixes to the later sections, then the voice desk.

## 2026-12-24 (third session, continued): Wei Lin's fixes to Claude-written sentences

- Houfu: "Apply them" (the fixes and cuts to sentences Claude wrote; his own lines are untouched).
- **Applied:**
  - "returned an error" is now "returned a 404, page not found", so it no longer reads as a block next to "It blocks robots aggressively". "quite often" is gone: it rested on one run.
  - Cut: "The site is an unofficial version, for example, and the authoritative text is in the Gazette." It contradicted prompt rule 2, which calls Statutes Online the official source.
  - Raymond Sun's test: the two models' scores and "too close to rank them" are replaced by "found most of the documents"; the traps (2 out of 10) stay.
  - LawNet section: "get close" is now "get to the right answer", the same words as the opening. Added: "The official sources don't always let an agent in, so a database that does has something to sell."
  - Close: "Even the best scores above are far from perfect, so check what it gives you" is replaced by a with-and-without test on a question the reader already knows.
  - "Qwen 3.8 27B (my favourite)": his own phrase from `2026-scorecard`.
- **Written by Claude, confirm or cut:** the LawNet sentence above; the two sentences of the with-and-without test; "(my favourite)".
- **Length:** 1,432 words; lint passes at the edge of the cap (1,430). Nothing is banked for his answers.
- **Not applied, his to decide:** the forecast passage ("I think that will change" to "open access to information"), which Wei Lin would cut or move; "LawNet did try to build up its citator", which she reads as tried and failed; the eval's arms and a date; whether eLitigation lets agents in.

## 2026-12-24 (third session, continued): review closed, draft sent to the voice desk

- **Houfu on the citator line:** "it should be read as they have introduced it. im not saying whether it is a failure or not." Changed "LawNet did try to build up its citator" to "LawNet has introduced a citator". The protected line after it is untouched.
- **Left alone, his decision:** the eval (no Zeeker arm, no date), eLitigation (not answered in the post), the forecast passage ("I think that will change" to "open access to information"). Wei Lin's asks on these are settled as not taken.
- **Review is finished.** Three reviewers have run (Marcus round 1, Sarah round 2, Wei Lin round 3 by override). Length 1,429 words against a cap of 1,430; lint 0 errors, 0 warnings.
- **Voice desk:** the whole body (no frontmatter) went to `rewrite_draft` as a blog piece, as he asked on 24 Dec: "put this draft through the voice desk after we have finished review". No voice pass by Claude first. His finished text comes back through `piece_result` and is used word for word.
- **Still unverified before publishing:** the Statutes Online terms (3am to 7am) and the SAL pilot API release need opening in a browser; the MOM reply "in November 2026" is not confirmed; the short prompt is untested (the post says so).

## 2026-12-25: his finished voice desk text is in the post

- Houfu settled the 21 points on the voice desk page and pressed Finish. `piece_result` returned the text ("Use this text word for word"); it is also saved at `/Users/houfu/Projects/voice-model/data/pieces/1224-135927-does-your-agent-need-a-legal.md`.
- **The post body is now that text, byte for byte** (checked against the saved file). The frontmatter is unchanged. The draft that was sent (1,429 words, with Wei Lin's fixes and the redrafted first half) was never committed, so git does not have it; the text sent to the voice desk is in this session's transcript.
- **Carried through unchanged:** every link, the table, the block quote, the prompt block, and every number (only formatting moved: "2,200" is "2200", "ten" is "10", "five" is "5").
- **Pitch amended to follow his text** (the pitch follows the draft):
  - `protected_lines` now holds his new sentence: "Deciding whether a case is still good law is not straightforward from a search engine, and it'd be nice if my agent could do this."
  - Thesis and Spine track his new opening: the internet holds a lot of legal information; the thorny questions are access and whether agents can make sense of it the way a lawyer would.
  - `word_budget` raised from 1300 to 1500 (cap 1,650). The finished text is 1,569 words; Claude may not cut it. Which check would have caught this: none at pitch time. The voice model's rewrite runs longer than the draft it is given (1,429 in, 1,569 out), so a draft at the cap will come back over it. Next time, send the voice desk a draft with about 10% of room.
- **Points where the meaning moved from the checked draft. His to decide; Claude changed nothing:**
  - "how much more effective the agent can get by looking things up on the internet": the Swiss study gave agents legal databases, not the internet.
  - "It scored 6 points lower on the authority of sources as it was penalised for citing a lower court or amended law": the checked fact was the marking rule (such citations cost marks), not that ChatGPT made them.
  - "5 out of 50 tasks were a trick about things that never happened, and 2 out of 10 were found by them": the 10 (five traps, two models) is no longer explained.
  - "A word of caution. Some caution:" has both openings.
  - The bookmark text "The legal database is more important than the agent harness" is no longer the article's own title ("The legal database matters more than the agent harness").
  - "answered 54.0% of 200 questions": the source says it passed them.
  - "The web agent performed better when using the researchers' collection of laws": the draft said the researchers' own collection did better, not that the web agent used it.
  - "it only contains judgements on selected legal tech platforms": the draft said the pilot API covers judgments and is for selected platforms. This sits on the SAL release, which is still unverified.
  - "In two separate studies, the web missed the point that the source should be reliable and correct": the draft said "two independent studies" (the contrast with OpenAI's own test) and named the two checks, authority and version.
  - "which the authors refer to": the draft said "disclose", which is what the pitch's `framing_risk` asks for.
- **His own lines also came back reworded.** Claude cannot tell whether these were among the 21 points he settled, so they are raised with him, not assumed:
  - The protected line. "I'd love my agent to have that" (LawNet's citator) is now "it'd be nice if my agent could do this" (the agent deciding). The pitch's `protected_lines` was re-pointed to the new sentence; reverse it if he restores the old one.
  - The forecast passage he said to leave alone on 24 December: "I think that will change, although not necessarily for the better" is now "I reckon this will be different, but maybe not for the better".
- **`word_budget` 1300 to 1500 was Claude's call**, not his. He can reverse it by cutting.
- **Still unverified before publishing:** Statutes Online terms (3am to 7am), the SAL pilot API release, the MOM reply date.

## 2026-12-25: preparing the Ghost draft (nothing uploaded yet)

- Houfu: "Prepare to upload the ghost draf based on the current draft. (We may also want to push changes to the PR)". The current draft is his voice desk text, unchanged.
- **Checks passed:** strict lint 0 errors, 0 warnings; converter tests pass; tags AI, LegalTech, Singapore, zeeker are all in the registry; `custom_excerpt` present and under 300 characters; no Ghost post with slug `does-your-agent-need-a-legal-database` exists; the three linked alt-counsel posts are published.
- **Dry run of `scripts/publish-lexical.js` shows three converter problems for this post:**
  - An inline link to a host on the bookmark list (alt-counsel.com, zeeker.sg, sal.org.sg) is turned into a bookmark card and the paragraph is split around it. Three places: "[Zeeker] is free for now", "There is [a pilot API], but", "The writing of [an obvious eval] has not been completed".
  - The block quote from the regulatory skill comes out as a plain paragraph starting with ">". The converter has no quote support.
  - Stand-alone links to hosts not on the list (the Swiss study, the regulatory skill, techieray training lab) stay plain link paragraphs, not bookmark cards.
- The splitting is tested behaviour (`tests/test-lexical.js`, "text before an inline bookmark link survives"), so changing it is a design decision and belongs on a separate branch, per CLAUDE.md.
- **Credentials:** this worktree has no `.env`; the main checkout's `.env` has the three Ghost keys. The upload has to point dotenv at it.
- **PR:** #59 is open on `claude/gallant-franklin-yobycv`, at 657b022, the same commit as this worktree's branch. The five changed files here are uncommitted.

## 2026-12-25: draft uploaded to Ghost

- Houfu: "Upload now. I"ll fix them myself" (the converter's layout problems, in the Ghost editor).
- Uploaded with `scripts/publish-lexical.js`, with dotenv pointed at the main checkout's `.env`. Post id `6b2d4a3ac8b34a0001c54f54`, status draft; the script wrote `post_id` into the frontmatter, so a re-run updates this post and would overwrite his Ghost edits. Do not re-run it; sync back with `npm run sync-ghost does-your-agent-need-a-legal-database` when closing the PR.
- Checked on Ghost: title, slug, four tags, excerpt and body are there. No feature image. Bookmark cards carry captions but no fetched metadata.
- **His to fix in the Ghost editor:** the three paragraphs split around bookmark cards (Zeeker, the pilot API, the eval), the block quote that arrived as a ">" paragraph, and the three plain link lines (Swiss study, regulatory skill, techieray lab) if he wants cards.
- **Not done:** the commit and the push to PR #59 wait for his word. The converter fix is a proposed session, not started.
- Expect the Ghost text to diverge from the repo from here: he said he will fix the flagged lines himself.

## 2026-12-29: synced his Ghost edits back to the repo

- Body copied word for word from the Ghost draft (post id `6b2d4a3ac8b34a0001c54f54`, `updated_at` 2026-12-29T00:00:32.000Z, still a draft, visibility members). Ghost was only read. Frontmatter needed no changes. The text matches Ghost's once formatting is stripped.
- **His wording changes since b7b912e (user decisions, not evaluated here):**
  - Opening: unchanged. A members-only break now follows the heading "Looking things up works".
  - Looking things up works: the score table is replaced by a captioned chart; the Swiss article is an inline link instead of a card; "my favourite" is "one of my favourites"; OpenCaseLaw is introduced as "an open record of Swiss law similar to Zeeker"; the gain is "astronomical to say the least"; the comparison with his June finding is gone. The SG-LegalClarify paragraph is rewritten around its headline finding, with a second captioned chart. The "A word of caution" paragraph (blog post, AI marking, Hertner's interest, his own database) is gone.
  - Westlaw or Lexis: "LawNet" is now "a specialised legal database (like LawNet)", "less known" is "less familiar". The point about sources being reliable and correct moved to open the next section, with "An obvious fix: tell an agent to check it."
  - Tell the agent: "I help maintain LQ.AI" is now "I contributed `$my-lq-moment` to that plugin"; the skill and his Workplace Fairness Act run are linked inline; the techieray training lab link is gone; the note that the compact prompt is untested and that the comments on cases are his is replaced by a pointer to the LQ Plugin. The prompt is unchanged.
  - Official source: "in 2027 things will be different"; adds security and load as reasons for blocking; Zeeker now links to data.zeeker.sg, statutes are "something I am working on", and other Singapore law sites are mentioned.
  - What LawNet has to prove: rewritten. The good-law sentence, the case for opening to agents, the pilot API link and the eval paragraph are gone. The closing paragraph is unchanged.
- **Not representable in markdown:** the two image captions are plain paragraphs under their images; bookmark card metadata and trailing spaces are dropped.
- **Lint: 1 error, 1 warning, left alone.** The pitch's `protected_lines` sentence ("Deciding whether a case is still good law...") is no longer in his text, so the pitch needs amending or he restores the line. Both images have empty alt text, as on Ghost.
- Ghost's copy has no "View on GitHub" footer.

## 2026-12-29: the stakes in the LawNet section

- Claude asked whether LawNet as "the equaliser" for small firms (September post) still matters here. Houfu: "yeah im looking at that from those stakes and it feels that this need is ignored. i noted that in the recent law society elections there was a proposal to form a cabal to negotiate prices with law tech providers". He then supplied Jimmy Yim SC's post as the source.
- Claude advised against "cabal" in print. Nothing has been added to the post: he edits in Ghost.
- **Open:** who is ignoring the need; whether the good-law idea returns or the pitch's protected line is dropped (the PR check fails until then); alt text for two images.

## 2026-12-29: second sync from Ghost

- Body, excerpt and feature image synced word for word from the Ghost draft (`updated_at` 2026-12-29T00:46:50.000Z, still a draft); only the LawNet section and the excerpt changed in wording. Ghost was only read.

## 2026-12-29: pre-flight checks

- The pitch now follows his Ghost text: protected line back to the 24 December wording, word budget 1600, eval beat dropped. Raising the budget was Claude's call; he can reverse it by cutting.
- Alt text is in the repo but **not yet in Ghost**. Claude wrote it from the captions without seeing the charts.
- Checked against the Swiss article: the 14.7 points, the real title ("matters more than"), no web search condition, and Hertner's disclosure in Appendix A.
- **Raised with him, not changed:** "on the internet" in the opening; no mention that Hertner runs OpenCaseLaw; "the same model" for OpenAI; the article's title; the "2 out of 10" sentence; two paragraphs joined at the end; small slips.

## 2026-12-29: final small fixes synced from Ghost

- Synced from the Ghost draft (`updated_at` 2026-12-29T00:52:07.000Z): the bold on "each", the double space, the repeated "for now", and the missing space after "start." are fixed in his text.
- Houfu on the remaining pre-flight points: "ok i think the rest are fine". The Swiss article link text and the opening stay as he wrote them.
- The alt text on the two charts is in the repo only; Ghost still has none on them or on the feature image.

## 2026-12-29: published

- Live, members-only, at https://www.alt-counsel.com/does-your-agent-need-a-legal-database/ (`published_at` 2026-12-29T00:53:57Z). The repo matches Ghost block for block. Logged out, the page loads and nothing after the members-only break shows.
- Alt text is now in Ghost on both charts and the feature image, so the earlier entry saying it isn't is out of date. Feature image: a fisherman casting a net.
- **Published as he wrote it, after the pre-flight list:** the opening's "on the internet", the Swiss article's link text, no mention that Hertner runs OpenCaseLaw, "nobody has tested". Settled: don't raise again on this post.
- **Possible correction:** "the same model using web search alone" in the OpenAI paragraph should be "the general model".
- **Not checked by Claude:** the Statutes Online terms (3am to 7am), and whether the ChatGPT and LinkedIn links open logged out.

### For next time

- What an agent can reach was the finding that changed the post, and it came from his own run of the skill, after the pitch was approved. Ask for a real run before drafting.
- Three sessions worked on this post. The Ghost sync needs the "alt-counsel" cloud environment, which has the credentials: start there.

## 2026-12-31: LinkedIn post

- Posted; final text in `linkedin.md`. Also filed in his second brain at his request.
- **Hooks:** he rejected the note-to-self opening ("I don't like the hook") and chose the agent test: "The best part of its answer was what it said it couldn't confirm."
- **His edits to Claude's draft:** credited IMDA, Scale and opencaselaw.ch, and added "(Sign up is free!)".
- Jimmy Yim SC's proposal was left out; Claude suggested it as a follow-up post.
