# Research: database-beat-the-agent

## Main source

Joel Niklaus and Jonas Hertner, "The legal database matters more than the agent harness", Hugging Face Community Blog, published 16 December 2026. https://huggingface.co/blog/joelniklaus/lexam-hard-agents

Read in full on the live page, appendices included, on 24 December 2026. An older stored copy (17 December) has a differently worded conclusion, so the post may still be edited: re-check before publishing.

| Claim in the draft | In the study | Where |
|---|---|---|
| 518 questions, one open model, five harnesses | LEXam-hard, Qwen3.8-27B, mini-swe-agent, OpenCode, Hermes Agent, DeerFlow, Mike | Setup |
| Nothing to read: 24.8 to 27.5; model alone 25.1 | Mike 24.8, DeerFlow 26.1, OpenCode 26.7, mini-swe-agent 27.0, Hermes 27.5; direct call 25.1 | App. D |
| Court decisions only: 29.8 to 39.5 | entscheidsuche: Mike 29.8, DeerFlow 31.6, mini-swe-agent 34.7, Hermes 36.6, OpenCode 39.5 | App. D |
| OpenCaseLaw: 39.5 to 48.4 | Mike 39.5, mini-swe-agent 43.8, DeerFlow 44.9, Hermes 48.0, OpenCode 48.4 | App. D |
| 19 times the tokens, within three points | 23,000 to 435,000 tokens; scores spanned 2.8 points | Main results |
| Gains of 14.7 to 21.8 | Mike 14.7, OpenCode 21.8 | Main results |
| Gaps of 9.7 and 9.0 | OpenCode over Mike: 9.7 with entscheidsuche, 9.0 with OpenCaseLaw | Main results |
| Statutes about 80%, decisions 51% to 59% | 82% and 79%; 59% and 51% (OpenCode, mini-swe-agent) | App. E |
| Pair of servers: 26.7 to 44.9, against 48.4 | OpenCode, entscheidsuche + Fedlex | App. E |
| 3 to 25 times the tokens, benefit not separable | Stated as a limitation | App. A |
| Hertner develops and runs OpenCaseLaw; judge not checked against humans; one attempt | Stated as limitations | App. A |
| Mostly Swiss law | 80% of questions | Setup |

### Corrections to the pitch as picked

- The pitch called OpenCaseLaw a "case-law database". It also has federal and cantonal legislation and commentary, and the server with case law only did much worse.
- The 9.7-point gap is on the court decisions server, not on OpenCaseLaw (9.0).
- The pitch said the source is the "cheaper win". The study doesn't show that: token use went up 3 to 25 times. The draft says "easier half" instead.

## Other sources

- IMDA and Scale, SG-LegalClarify: 19 models; average 53.8% of mandatory criteria without web search, 63.0% with. Page read 24 December 2026.
- Zeeker, live on 24 December 2026: 11,110 judgments; Hansard index listed; no legislation among its six databases.

## Legal database against web access (searched 24 December 2026)

**Question (Houfu):** is there an independent study showing that an agent connected to Westlaw or Lexis outperforms web access?

**Answer:** none found. Read through search results only: arxiv.org, huggingface.co, imda.gov.sg and vals.ai are blocked in this session. **Open each primary source before citing it.**

### What the two studies in the draft compare

| Study | Compares | Does not compare |
|---|---|---|
| Swiss (Niklaus and Hertner) | No server, court decisions server, OpenCaseLaw (`configs/study.yaml`, read on GitHub) | No web search condition |
| SG-LegalClarify (IMDA and Scale, arXiv 2611.19643) | Closed-book 53.8%, web search 63.0% (average, mandatory criteria) | No legal database condition. The paper says providers' search tools differed. |

### Closest evidence

| Source | Finding | Independent? | Limit |
|---|---|---|---|
| Vals legal research report, Oct 2025, https://www.vals.ai/industry-reports/vlair-10-14-25 | 200 US questions. Accuracy: ChatGPT with web search 80%, legal tools 79-81%. Authoritativeness: 70% against 76% average | Yes | Alexi, Counsel Stack, Midpage. Market leaders absent. Whole products compared, not databases. |
| "Asking For An Old Friend", ICAIL 2026, https://arxiv.org/abs/2605.23497 | Retrieval from a curated law corpus beat web search; web search favoured recent versions of the law | Yes, academic | German statutes, built to test changes over time. Researchers' own corpus. Figures vary by task: check the tables. |
| OpenAI, Astra for Law, Sept 2026, https://openai.com/index/astra-for-law/ | Own legal index 54.0%, web search only 38.7%, 200 private Vals questions | No, vendor | US only. The product is also tuned for law, so not only the index differs. No Westlaw or Lexis content reported. |
| LaborBench, 2026, https://arxiv.org/abs/2603.03300 | Westlaw AI 58%, Lexis+ AI 64%, basic retrieval 70%, authors' tool 83% (first three from secondary summaries) | Partly: authors' own tool | Statutory surveys. No web search arm found. |
| CaseFacts, ACL 2026, https://arxiv.org/abs/2601.17230 | GPT-4o with web search did worse than without | Yes, academic | Checking claims against US Supreme Court cases |
| Stanford, 2024, https://arxiv.org/abs/2405.20362 | Hallucinations: Lexis+ AI about 17%, Westlaw about 33%, GPT-4 about 43% | Yes | GPT-4 had no web search. Old products. |

### LawNet partner API

- Announced September 2026 as a pilot. "Selected" legal technology platforms can bring in LawNet **judgment** content, for users with active LawNet subscriptions. https://sal.org.sg/articles/singapore-academy-of-law-announces-legalweek-asia-partnership-with-law-com-to-build-asias-flagship-legaltech-conference-unveils-ai-powered-lawnet-upgrades-at-techlaw-fest-2026/
- No published selection criteria, general release date, MCP server or route for a subscriber's own agent found.
- The LegalOn partnership is separate: clause bank, precedents and guides, not judgments.

## LegalQuants regulatory skill

Read in full on GitHub, 24 December 2026: `skills/core/regulatory` in LegalQuants/lq-plugin-oss, commit `fa5a668` (16 September 2026), Apache-2.0.

| Prompt rule in the draft | Source |
|---|---|
| 1, 2: search to find, official publisher to quote | `SKILL.md`, "The one rule" (quoted in the post) |
| 3: version and commencement | `references/version-check.md`, `jurisdictions/sg.md` |
| 5: guidelines are not law | `jurisdictions/sg.md` |
| 6: no fallback to a law firm copy | `SKILL.md` step 3; `jurisdictions/sg.md` ("of which there are many and all of which look fine") |
| 7: say where you looked | `references/discovery.md`, "Four kinds of nothing" |
| 8: answer first, links at the end | `SKILL.md`, "What this produces" and step 7 |
| 2 (eLitigation), 4 (courts) | **Not in the skill.** Added by Claude; it excludes case law |

The short prompt has not been tested on any agent.

## Raymond Sun, techieray training lab

- Post: https://lnkd.in/p/gJFUrBZx (LinkedIn, about November 2026; read from Houfu's screenshot). The Global South line is what he has "learnt from experience", not a test result.
- Repository read on GitHub, commit `d20a803` (23 November 2026): 50 tasks, 29 jurisdictions, 5 traps. Agents had web tools only.
- Run on 22 November 2026: Fable 5.2 in Claude Code 40 of 50, 0 of 5 traps; GPT 6.2 Astra in Codex 37 of 50, 2 of 5 traps. One run each at default effort. The README says the difference is not significant (p = 0.51), so don't rank the two.
- **The results do not show a regional gap.** Counted from his `scored.jsonl`, leaving out the traps: Africa 7/7 and 6/7, Europe 7/7 and 5/7, North America 7/7 and 7/7, Asia-Pacific 5/7 and 6/7. The samples are tiny.

## Houfu's run of the regulatory skill, 24 December 2026 (his screenshot)

- Asked: "I am curious when does the Employment law rule for anti discrimination in Singapore takes effect". Took 1m 24s.
- Answer: Workplace Fairness Act 2025, expected at the end of 2027; exact commencement date not verified; section 1 leaves it to a Gazette notification; Tripartite Guidelines apply meanwhile.
- Difficulties it reported: the standard Statutes Online address returned **HTTP 404**; the gazetted Act came from another official address; its version check didn't recognise the Acts Supplement page, so it stopped before checking quotes. A 404 isn't proof of blocking: the skill has no route for Acts not yet in force.
- **Not verified:** it cites a MOM parliamentary reply of 4 November **2026**. Searches found the Dispute Resolution Bill passed on 4 November **2025**, and a MOM reply of 7 October 2026 giving end-2027. The date is left out of the post.

## Singapore Statutes Online and agents

From search extracts and a third-party review; the site is blocked in this session. **Open the terms before publishing.**

- Terms of Use: automated extraction only from 3am to 7am Singapore time, without disruption or getting around security. https://sso.agc.gov.sg/Terms-of-Use
- FAQ: the site is an unofficial version; the authoritative text is in the Government Gazette. https://sso.agc.gov.sg/Help/FAQ
- Whether an agent opening one page for a question is "extraction" is unclear. kevanwee/sg-legalresearch-skill (reviewed 20 October 2026) reads the terms as having no exemption for agents, but allows it as the maintainer's own policy.
- The same review and LegalQuants' `sg.md` report 403 errors.
- eLitigation: that review says its terms give no permission for automated access.

## Group buying of legal AI tools for small firms

- **Jimmy Yim SC, LinkedIn, December 2026** (screenshot from Houfu, 29 December 2026): submitted two papers to the Law Society Council on 7 and 9 December 2026. One objective: "Collective bargaining with reputable AI providers to secure reduced costs for legal AI tools for members, particularly smaller firms and sole practitioners." He says the proposals may or may not be accepted. https://www.linkedin.com/feed/update/urn:li:activity:7540615227789389824/
- Background, search extracts only: Mohamed Ibrahim Mohamed Yakub, on the same slate, campaigned on group access to technology tools (https://lawsoccouncil2027.com/meet-the-slate). Yim was elected in October 2026; Ibrahim is not on the Law Gazette's list of new members.
- **Unconfirmed:** a 2025 Law Society survey (55 respondents) where 80% were reportedly interested in negotiating bulk discounts together.
