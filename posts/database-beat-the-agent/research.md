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
