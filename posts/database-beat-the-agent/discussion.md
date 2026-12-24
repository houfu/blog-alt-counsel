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
