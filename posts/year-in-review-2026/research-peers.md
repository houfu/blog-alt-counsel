# Research: Is Houfu's 2026 unusual? Is he "far ahead of his peers"?

**Date:** 2026-12-10
**Question (Houfu):** "Is my personal experience unique among lawyers in Singapore and others? Can I say I am far ahead of my peers?"
**Method:** Reused the stats in `techlawfest-2026/research.md`, `2026-scorecard/research.md`, `2026-predictions/research*.md`, `legal-oss-contribution/research.md` and `claude-architect-cert/research.md`. Re-checked the key figures by web search, and consulted LegalQuants community discussions for context only (private; not quoted, nobody identified).
**⚠️ Verification status:** Page fetches were blocked in this session (thomsonreuters.com, theindependent.sg and mlaw.gov.sg all failed to resolve). **Every external figure below comes from search-result excerpts, not the source page.** Open each URL before you quote it. Houfu's own numbers are his own claims, taken from his posts.

## 1. Bottom line

1. **He is clearly ahead of the median Singapore lawyer on depth.** Using AI is now normal (92% of new lawyers, 94% in APAC). Logging about 50% of tasks as substantive AI work, and building tools his business users run, is not normal.
2. **What is rare is the combination**: in-house counsel, plus a builder for his employer, plus an open-source maintainer, plus a regular public writer, all in Singapore. No single part of it is unique.
3. **Among his real peer group (lawyer-builders such as LegalQuants members) he is typical, not far ahead.** Others there passed the same exam first or hold the higher tier, report heavier AI use, or have bigger open-source footprints.
4. **He is behind** well-funded institutions on scale (Harvey at three big Singapore firms, AGC's and Allen & Gledhill's in-house builds) and behind full-time legal engineers on depth.
5. **Honest answer:** "far ahead of my peers" holds only if "peers" means Singapore in-house counsel generally. Even then it can't be measured, so it is better said as "ahead of the curve, in the front pack". "First lawyer in Singapore with the CCA" can't be verified.

## 2. Scorecard

| Dimension | His number (own claim) | Best benchmark (source) | Verdict | Confidence |
|---|---|---|---|---|
| Personal AI use | ~50% of tasks with substantive AI work since May (Jan prediction: <20%) | 21% of US lawyers use GenAI about daily or more (Bloomberg Law, Oct 2025); ~60–62% save 6–20% of their time per week (Wolters Kluwer FRL 2026, 810 lawyers); 75% of AI-using lawyers save only 1–5 hrs/wk (Filevine); SG usage intensity about half the US (e-Conomy SEA 2026) | **Ahead** of the profession. **Typical** among power users | Medium on direction. Low on size (different metrics, self-logged) |
| Adoption (baseline) | Uses AI daily | 92% of newly admitted SG lawyers use AI (CJ Menon, Mass Call, 20 Apr 2026); 94% of APAC legal professionals (LexisNexis APAC 2026); 47% of corporate legal departments say their teams use GenAI (TR, 2026) | **Typical.** Using AI is no longer a differentiator | High |
| Building for employer | Business users run his legal agent in their own Copilot; he built a compliance chatbot; colleagues prefer Cowork | 64% of in-house litigation teams use "customised" GenAI (Norton Rose Fulbright, Jan 2026), but customised ≠ self-built; no external example found of business users running a legal agent themselves (scorecard research, Nov 2026; re-searched today, still none) | **Ahead** of typical in-house. **Behind** resourced teams | Medium. Uniqueness is unproven, not proven |
| Building in the open | Zeeker (3 DBs), Marshall, LQ.AI maintainer (~1 hr/day) | Of 101 visible LegalQuants members, 1 runs a repo meeting a "used, multi-contributor, released" bar, and it is his `redlines` (repo audit, May 2026). The most active legal-OSS veterans have far more commits (e.g. 1,229 commits by one lawyer on docassemble-AssemblyLine) | **Ahead in Singapore. Not ahead globally** | Medium (self-run audit) |
| Credential | CCA – Foundations, Jul 2026; "maybe first lawyer in SG" | Exam gated to Claude Partner Network orgs; partners target thousands of holders (e.g. EPAM >10,000); other members of his lawyer-builder community also passed it in mid-2026, some at the higher tier (private community discussion, not quoted) | **Rare among lawyers. Typical among lawyer-builders.** "First in SG": **can't tell** | Low (no public registry) |
| Public voice | ~29 posts, ~5 talks, consultation text reportedly adopted as MinLaw Guide para 20(a) | No benchmark found for lawyer blogging or speaking frequency. The guide (6 Mar 2026) does not credit respondents; para 20(a) wording not checked (fetch blocked) | **Can't tell.** The para 20(a) point is strong if a side-by-side comparison bears it out | Low |
| Integration (day job + night job) | First full year of collision | LegalQuants' stated norm: "build nights and weekends because you can't help yourself" | **Typical within LQ**, uncommon outside it | Low |

## 3. Notes by dimension

**Personal AI use.** The survey numbers measure adoption ("use at least one tool") or time saved, not the share of tasks. His 50% is a share of tasks, self-logged against his own strict bar. It isn't directly comparable to any survey. The direction is still clear: the profession's *intensity* sits well below his. Bloomberg Law put daily use at about one in five in 2025. Most Wolters Kluwer respondents save at most a fifth of their time. Inside his lawyer-builder community, though, members describe shifts at least as large as his (private community discussion, not quoted). Ahead of the profession, then, but not of his peer group.

**Building for his employer.** This is his most distinctive *pattern*. Vendors' 2026 products send business requests *to* lawyers (Legora Intake, Harvey Intake). In his setup, business users run the agent themselves. Microsoft's scenario library has demo versions of this, which it labels "for demonstration purposes only". Two honest limits. First, the evidence is his account alone; we have no usage numbers. Second, he says he uses the compliance chatbot "more than anyone" and colleagues prefer Cowork, so internal take-up is modest. **Where he is not ahead:** Harvey's Singapore clients include Rajah & Tann, Drew & Napier, WongPartnership and the Judiciary, and it plans 32+ Singapore hires including legal engineers. The Attorney-General said AGC built its own tools instead of buying. Allen & Gledhill built an on-premise in-house tool (A&GEL). They have teams; he works alone. Doing this solo is impressive. The scale is smaller.

**Building in the open.** In Singapore this is the strongest claim. The repo's census of the LegalQuants directory (101 visible members) found exactly one project that clears a used, multi-contributor, released bar, and it is his. Caveats: we ran the audit and set the criteria, it covers only members with findable GitHub handles (41 of 101), and it predates Zeeker's and Marshall's 2026 growth. **Where he is not ahead:** Free Law Project's repos (~125 contributors, 2,786+ merged PRs), the docassemble ecosystem, and veterans with ten times his commit counts. The same research found that the maintainers themselves rarely push to each other's code, and it notes his own outbound contributions were "two years stale" before LQ.AI. Taking on LQ.AI changes that, but it is a 2026 change.

**Credential.** "First lawyer in Singapore" **cannot be verified**. There is no public registry of holders (Credly badges can be private), and no search returned another Singapore lawyer holding it or ruled one out. Three facts cut against putting much weight on it. (a) The exam targets partner-firm engineers, and IT consultancies are certifying staff by the thousands. (b) His own community enrolled members through its partner access. (c) Other members passed around the same time, some at the higher tier. Houfu's post (14 Jul) says he passed "last week", so he was likely not even first within the community. Their jurisdictions are unknown and nobody is identified here. His own July post already hedges ("as far as I can tell"). Keep the hedge, or drop the claim.

**Public voice.** No dataset tells us how many Singapore lawyers blog 29 times a year or give five talks. Nothing here supports a comparative claim. The MinLaw para 20(a) story is the most concrete *influence* evidence he has. It needs a side-by-side check against his submission (mlaw.gov.sg could not be fetched today). The guide followed a public consultation (1–30 Sep 2025) with many respondents and doesn't credit any of them, so say "my wording", not "my idea".

**Integration.** This is a lived experience, not a metric. LegalQuants makes "obsession" and night-and-weekend building a membership value, so the collision is common in his peer group. What is less common is doing it *in-house*, where the employer becomes a user of his tools.

## 4. Defensible ways to say it

Claims he can make, each with a number behind it:

1. **"Nearly every new lawyer in Singapore uses AI (92%). The gap now is depth: I log about half my tasks as AI doing substantive work, while surveys find most lawyers saving a fifth of their time or less."** (Label it as his own log, on a different measure.)
2. **"Of 101 visible members of a lawyers-who-code directory, one maintained a legal open-source project that others use and contribute to. It was mine."** (Cite the method; give the date, May 2026.)
3. **"In 2026 vendors built front doors that send business users to lawyers. My business users run the legal agent themselves. I haven't found anyone else publicly describing that."** (Absence of evidence, stated as such.)
4. **"A paragraph I wrote in a public consultation is in the Ministry's guide almost word for word."** (Only after the side-by-side check.)
5. **"I'm one of a small but growing group of lawyers holding Anthropic's architect certification."** (True, and needs no "first".)

Claims to avoid:

- **"Far ahead of my peers."** Unmeasurable. It is also false against his own peer group, and it invites a "what about…" from people who have done more.
- **"First lawyer in Singapore to hold the CCA."** Unverifiable, and LQ's group enrolment makes it shaky.
- **"Unique"** for any single dimension. The combination is rare; each part has company.
- **Any ranking against named individuals.**
- **Treating "50% of tasks" as comparable to survey "time saved" figures** without the caveat.

## 5. Sources (all accessed 2026-12-10; ⚠️ = search excerpt only, page not fetched)

- ⚠️ CJ Menon, Mass Call 2026 speech — https://www.judiciary.gov.sg/news-and-resources/news/news-details/chief-justice-sundaresh-menon--speech-at-mass-call-ceremony-2026 ; The Independent SG (92%) — https://theindependent.sg/92-of-new-singapore-lawyers-are-already-using-al-in-their-work-chief-justice-menon/
- ⚠️ LexisNexis 2026 APAC AI Sentiment Survey (94%; 58% policy) — https://www.lexisnexis.com/community/au-resources/b/whitepapers/posts/2026-apac-ai-sentiment-survey-report-adoption-is-near-universal-governance-is-not
- ⚠️ Thomson Reuters, 2026 AI in Professional Services Report (47% corporate legal) — https://www.thomsonreuters.com/en-us/posts/legal/ai-in-professional-services-report-2026/
- ⚠️ ACC/Everlaw GenAI report, Oct 2025 (52% in-house) — https://www.acc.com/about/newsroom/news/acc-genai-report-corporate-law-departments-ai-use-everlaw
- ⚠️ Bloomberg Law, 2025 State of Practice (21% daily); 2026 (83% use) — https://news.bgov.com/litigation/analysis-83-of-lawyers-use-ai-but-efficiency-gains-lag
- ⚠️ Wolters Kluwer Future Ready Lawyer 2026 (810 lawyers; time savings) — https://www.wolterskluwer.com/en/news/wolters-kluwer-releases-2026-future-ready-lawyer-survey-report ; https://www.wolterskluwer.com/en-us/expert-insights/legal-ai-adoption-time-savings-revenue-growth
- ⚠️ Clio 2026 Legal Trends (85% adoption) — https://www.clio.com/about/press/2026-legal-trends-report/
- ⚠️ Norton Rose Fulbright litigation survey via Bloomberg Law (64% customised GenAI) — https://news.bloomberglaw.com/esg/most-in-house-litigation-teams-using-advanced-ai-despite-risks
- ⚠️ ALITA / Legal Innovation Asia 2026 (~90% use; roundtables, not a survey) — https://technode.global/prnasia/legal-innovation-asia-2026-report-reveals-genai-transforming-legal-work-but-human-expertise-remains-central/
- ⚠️ SCCA GenAI training series, ~200 in-house counsel (SLW, 29 Jun 2026) — https://www.singaporelawwatch.sg/Headlines/In-house-counsel-may-hand-routine-paperwork-to-AI-but-reading-between-the-lines-still-has-to-be-done-by-humans
- ⚠️ Harvey Singapore office and clients — https://www.singaporelawwatch.sg/Headlines/Legal-AI-start-up-Harvey-opens-Singapore-office
- ⚠️ IMDA blog, Allen & Gledhill in-house GenAI — https://www.imda.gov.sg/resources/blog/blog-articles/2025/08/allen-gledhill-genai-breakthrough-in-legal-workflows ; AGC own tools (via GovInsider) — https://govinsider.asia/intl-en/article/singapore-trials-agentic-ai-for-corporate-compliance-launches-genai-search-engine-for-lawyers
- ⚠️ MinLaw Guide launch (6 Mar 2026) — https://www.mlaw.gov.sg/launch-of-guide-for-using-generative-artificial-intelligence-in-the-legal-sector/ ; PDF — https://www.mlaw.gov.sg/files/Final_Ver__Guide_for_using_Generative_AI_in_the_Legal_Sector.pdf
- ⚠️ Claude certifications (role-based) — https://www.claude.com/blog/four-role-based-claude-certifications ; partner FAQ — https://anthropic-partners.skilljar.com/page/faq-certifications ; holder targets (partner announcements, via search) — see AIM: https://analyticsindiamag.com/ai-news/anthropic-launches-claude-architect-certification-for-99-per-attempt
- ⚠️ Microsoft scenario library (demo legal agents) — https://adoption.microsoft.com/en-us/scenario-library/legal/quicker-contract-review-copilot-studio/
- LegalQuants private community discussions (consulted for context only; not quoted, nobody identified).
- In-repo: `legal-oss-contribution/research.md` (LQ directory census, May 2026); `2026-scorecard/research.md`; `2026-predictions/6-month-update-research-report.md` (Bloomberg/Filevine/Axiom; e-Conomy SEA); `claude-architect-cert/research.md`.

## 6. Uncertainty

- **No external figure was fetched today.** Treat every number as a search-excerpt claim until opened.
- **No dataset measures "lawyers who code" or "lawyers who build"** in Singapore or globally. The LegalQuants directory is the best proxy. Its size is uncertain: 112 per the page header in May 2026. The "147 listed legal quants" figure from a talk could not be verified (not found in search or the LQ corpus). Either way, the population is in the low hundreds worldwide (estimate).
- **Singapore denominators conflict:** in-house counsel are given as ~4,800 or "over 7,000" depending on the source. Practising lawyers: 6,512 (2023, Wikipedia). No 2026 figure.
- **His metrics are self-reported** and mostly have no external equivalent (task share, internal usage, talk counts).
- **Survivorship:** quiet in-house builders don't publish. Absence of public examples (business-user agents, other CCA lawyers) is weak evidence that none exist.
