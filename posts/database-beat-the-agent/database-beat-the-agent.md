---
title: 'Does Your Agent Need a Legal Database?'
slug: does-your-agent-need-a-legal-database
tags:
  - AI
  - LegalTech
  - Singapore
  - zeeker
status: draft
featured: false
github_folder: database-beat-the-agent
custom_excerpt: >-
  Agents do better at legal questions when they can look things up. I went
  looking for proof that they need a commercial legal database to do it, and
  couldn't find any.
---

I've spent a lot of this year arguing about harnesses, the programs around a model that run the loop and call the tools. In June I put a legal benchmark through two of them with the same model, over 2,200 runs in all, and my own stack finished ten points behind the default one.

[My Agent Did the Legal Work. The Benchmark Gave It Zero.](https://www.alt-counsel.com/my-agent-did-the-legal-work-the-benchmark-gave-it-zero/?ref=does-your-agent-need-a-legal-database)

This month a Swiss study pointed me at something else: what the agent gets to read. I saved the link with a one-line note: "This may support my work with zeeker", my collection of Singapore legal data.

It does show how much an agent gains from looking things up. But the interesting question is whether it makes sense to connect an agent to a commercial legal database like LawNet when it can already search the web. I think agents can get to the right answer without one, if you tell them how to treat what they find.

## Looking things up works

Joel Niklaus and Jonas Hertner put one open model, Qwen 3.8 27B, into five harnesses and gave them 518 hard law exam questions. These are the lowest and highest average scores among the five, out of 100:

| What the agent could read | Lowest | Highest |
|---|---|---|
| Nothing | 24.8 | 27.5 |
| A database of court decisions | 29.8 | 39.5 |
| OpenCaseLaw: decisions, statutes and commentary | 39.5 | 48.4 |

[The legal database matters more than the agent harness](https://huggingface.co/blog/joelniklaus/lexam-hard-agents)

With nothing to read, the choice of harness barely registered. With OpenCaseLaw, every harness gained at least 14.7 points, and the choice of harness started to matter too. That fits what I saw in June, when both of mine had documents to read.

For Singapore, there is [SG-LegalClarify](https://www.imda.gov.sg/resources/blog/blog-articles/imda-and-scale-advance-ai-evaluation-with-new-legal-reasoning-benchmark), the benchmark from IMDA and Scale. With web search, 19 models went from meeting 53.8% of the mandatory marking criteria to 63.0% on average, though the search tools differed between providers.

Some reasons to go slowly. The Swiss study is a blog post, most of its questions are on Swiss law, and an AI did the marking. Hertner develops and runs OpenCaseLaw, which the authors disclose. I run a legal database too, though not a commercial one.

## I couldn't find proof that you need Westlaw or Lexis

One study compares legal databases with nothing. The other compares web search with nothing. I went looking for an independent study showing that an agent connected to Westlaw or Lexis does better than one with web access, and couldn't find one. These came closest:

- **[Vals AI's legal research report](https://www.vals.ai/industry-reports/vlair-10-14-25) (2025):** on 200 US questions, ChatGPT with web search matched three legal research tools on accuracy, at about 80%. It scored 70% on the authority of its sources, against their average of 76%. Westlaw and Lexis weren't in it.
- **[A study of German statutes](https://arxiv.org/abs/2605.23497) (2026):** searching the researchers' own collection of the law beat searching the web, on questions built to test changes in the law. The web agent leaned towards newer versions, even when the question turned on an older one.
- **[OpenAI's Astra for Law](https://openai.com/index/astra-for-law/) (2026):** it passed 54.0% of 200 US questions, against 38.7% for the general model with web search only. That's OpenAI testing its own product, which is also tuned for law.

Two of these favour a curated collection over the web, so I can't say the question is settled. But neither tested Westlaw, Lexis or anything like LawNet. And two of the gaps, authority and version, are things you can at least tell an agent to check.

## Tell the agent what the web is for

The best example I know is the regulatory skill in LegalQuants' open source plugin. (I help maintain LQ.AI, another LegalQuants project.) It lets the agent search widely, but it's strict about what the agent may rely on:

> Secondary sources tell you an instrument exists. Only the official publisher tells you what it says.

[The regulatory skill, LegalQuants](https://github.com/LegalQuants/lq-plugin-oss/tree/main/skills/core/regulatory)

I asked it when Singapore's anti-discrimination law for employment takes effect. In under two minutes, it said the Workplace Fairness Act is expected to take effect at the end of 2027, going by a Ministry of Manpower reply in Parliament in November 2026. It also said it couldn't verify an exact date, because the Act leaves that to a notice in the Gazette. An announced timeline is not a commencement date, and it kept the two apart.

What I like is that it separates finding from sourcing. Sourcing is reserved for official materials. Everything else is still there as something found, so I'm not too quick to exclude it.

Raymond Sun, a fellow LegalQuants member who runs the Global AI Regulation Tracker, [published a test](https://lnkd.in/p/gJFUrBZx) that shows how hard this is. The agent gets a short news alert and has to find the official document behind it, using only the web.

[techieray training lab](https://github.com/techie-ray/techieray_training_lab)

Fable 5.2 solved 40 of the 50 tasks, and GPT 6.2 Astra 37. That was one run each, too close to rank them. Five of the tasks were traps about things that never happened, and between them the models caught only 2 out of 10. So an agent has to be greedy yet discerning at the same time.

Here is a short version of the skill to paste into your own agent. The lines on cases are my addition, because the skill is about legislation. My run above used the full skill, and I haven't tested this version yet:

```text
Research this question under Singapore law: [question]

1. Search widely. Law firm articles, news and commentary are fine for
   finding what may apply. List what you find, even if unofficial.
2. Then open the official source for each item:
   - legislation: Singapore Statutes Online (sso.agc.gov.sg)
   - judgments: eLitigation (elitigation.sg)
   - guidelines: the regulator's own website
   - announcements: Parliament, ministry or Gazette pages
   Quote only from these, never from a search result or memory.
3. For legislation, give the version date shown on the page. Check
   that the provision was in force on [the date that matters, or today].
   An announced date is not a commencement date.
4. For cases, name the court. Prefer the Court of Appeal over lower
   courts. Look for later cases that disagree, and say that you
   can't confirm a case is still good law.
5. Say which sources are law and which are only guidelines.
6. If a site refuses you, don't work around it. Mark the item "found,
   not confirmed" and give me the link to check myself.
7. If you find no official source, say where you looked. Don't assume
   the law or case exists.
8. Give the answer first, then links to every source.
```

## The official source has to let the agent in

You may see "found, not confirmed" quite often. In my run, the usual Singapore Statutes Online address for the Act returned an error. The agent got the original Act from another official page, but it couldn't confirm the current version, and it said so.

Statutes Online is a very curious case. It blocks robots aggressively, but it also has some of the more progressive terms around. [They allow automated extraction](https://sso.agc.gov.sg/Terms-of-Use), between 3am and 7am Singapore time and on conditions, and they are clear about the boundaries of the data. The site is an unofficial version, for example, and the authoritative text is in the Gazette. If your agent is refused, open the page yourself.

So an agent can do without a commercial database only if the official sources let it in, and that isn't a given. A lot of official sources try to block agents, and some are not even aware of them, or don't care. I think that will change, although not necessarily for the better. More official sites will block agents once they notice them. But some will let them in, because governments at some level try to promote open access to information.

[Zeeker](https://zeeker.sg), which is free for now, helps with finding judgments. It indexes over 11,000 of them, so an agent can search their full text and follow the link to the official copy. It doesn't have the statutes yet.

## What LawNet has to prove

LawNet, the Singapore Academy of Law's subscription service, has judgments, legislation and books in one place. But if an agent can get to the right answer without it, just being there isn't enough.

[Will LawNet become Just A Bigger Bookcase?](https://www.alt-counsel.com/the-bigger-bookcase/?ref=does-your-agent-need-a-legal-database)

To be fair, LawNet did try to build up its citator, which tells you how later cases treated a judgment. Whether a case is still good law is hard to work out from a web search, and I'd love my agent to have that.

But if my agent can get close with the web, I'll only notice what LawNet adds when the agent can reach it. So I think there's a stronger case now for LawNet to open itself to agents. It's a bit ridiculous to say so, because LawNet is nowhere near that. There is [a pilot API](https://sal.org.sg/articles/singapore-academy-of-law-announces-legalweek-asia-partnership-with-law-com-to-build-asias-flagship-legaltech-conference-unveils-ai-powered-lawnet-upgrades-at-techlaw-fest-2026/), but it covers judgments, for selected legal tech platforms, whose users need a LawNet subscription. I found nothing in it for your own agent.

There's [an obvious eval](https://www.alt-counsel.com/2026-predictions-full-time/?ref=does-your-agent-need-a-legal-database) here, and I still haven't written it. Raymond's test is a good model, traps included. I'd compare plain web search, web search with the instructions above, and the same again with a commercial database. I can try the first two. For the third, I'd need LawNet to let my agent in.

For solo counsels and small teams, you can try the prompt today with any agent that can search the web, including a chat assistant with web search switched on. Even the best scores above are far from perfect, so check what it gives you. I'd like to know how it goes for you.
