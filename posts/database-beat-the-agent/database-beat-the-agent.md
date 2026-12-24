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
  Agents do much better at legal questions when they can look things up. Whether
  they need a commercial legal database, or just good instructions for searching
  the web, is a question nobody seems to have tested.
---

I've spent a lot of this year arguing about harnesses. In June I ran over 2,200 legal benchmark tasks through two of them with the same model, and my own stack finished ten points behind the default one.

[My Agent Did the Legal Work. The Benchmark Gave It Zero.](https://www.alt-counsel.com/my-agent-did-the-legal-work-the-benchmark-gave-it-zero/?ref=does-your-agent-need-a-legal-database)

This month a Swiss study pointed me at something else: what the agent gets to read. I saved the link with a one-line note: "This may support my work with zeeker", my collection of Singapore legal data.

I thought so because letting an agent look things up has been shown to make a huge improvement to its work. The Swiss study shows it with legal databases, and a Singapore study shows it with web search. But the interesting question is whether it makes sense to connect an agent to a true legal database when it can already search the web. These studies don't really show that. I think agents can get to the right answer without a commercial legal database, if you tell them how to treat what they find. It's for databases like LawNet to prove their value.

## Looking things up works

Joel Niklaus and Jonas Hertner put one open model, Qwen 3.8 27B, into five harnesses and gave them 518 hard law exam questions. A harness is the program around the model that runs the loop and calls the tools. These are the lowest and highest average scores among the five, out of 100:

| What the agent could read | Lowest | Highest |
|---|---|---|
| Nothing | 24.8 | 27.5 |
| A database of court decisions | 29.8 | 39.5 |
| OpenCaseLaw: decisions, statutes and commentary | 39.5 | 48.4 |

[The legal database matters more than the agent harness](https://huggingface.co/blog/joelniklaus/lexam-hard-agents)

With nothing to read, the choice of harness barely registered. With OpenCaseLaw, every harness gained at least 14.7 points. Statutes did most of the work: on the two harnesses where the authors took the sources apart, the statute tools alone recovered about 80% of the gain.

For Singapore, there is [SG-LegalClarify](https://www.imda.gov.sg/resources/blog/blog-articles/imda-and-scale-advance-ai-evaluation-with-new-legal-reasoning-benchmark), the benchmark from IMDA and Scale. Giving 19 models web search raised the average from 53.8% to 63.0%.

Some reasons to go slowly. Hertner develops and runs OpenCaseLaw, which the authors disclose. I run a legal database too, so this is a convenient result for me. An AI did the marking, and the authors can't separate the benefit of the sources from the benefit of the extra tokens spent reading them.

## Nobody has shown me the database beats the web

One study compares legal databases with nothing. The other compares web search with nothing. Neither puts the two side by side.

I went looking for an independent study showing that an agent connected to Westlaw or Lexis does better than one with web access. I couldn't find one. These came closest:

- **[Vals AI's legal research report](https://www.vals.ai/industry-reports/vlair-10-14-25) (2025):** ChatGPT with web search matched three legal research tools on accuracy, at about 80%. It trailed them on the authority of its sources, 70% to 76%. Westlaw and Lexis weren't in it.
- **[A study of German statutes](https://arxiv.org/abs/2605.23497) (2026):** searching a curated collection of the law beat searching the web. The web agent leaned towards newer versions of the law, even when the question turned on an older one.
- **[OpenAI's Astra for Law](https://openai.com/index/astra-for-law/) (2026):** 54.0% with its own legal index, against 38.7% with web search only. That's OpenAI testing its own product.

So I think agents can get to the right answer without a commercial legal database. Where these studies show the web falling short is on whether the source is authoritative, and whether it is the right version. You can tell an agent to check both.

## Tell the agent what the web is for

The best example I know is the regulatory skill in LegalQuants' open source plugin. (I help maintain LQ.AI, another LegalQuants project.) It lets the agent search widely, but it's strict about what the agent may rely on:

> Secondary sources tell you an instrument exists. Only the official publisher tells you what it says.

[The regulatory skill, LegalQuants](https://github.com/LegalQuants/lq-plugin-oss/tree/main/skills/core/regulatory)

I used it to check the status of the Workplace Fairness Act, Singapore's anti-discrimination law for employment. What I liked was that it kept finding and sourcing apart. Sourcing is reserved for official materials, which for legislation here means Singapore Statutes Online. Everything else it turned up was still there as something found. That helped me see what I could rely on, without being too quick to exclude the other materials.

Raymond Sun, who runs the Global AI Regulation Tracker, [says from experience](https://lnkd.in/p/gJFUrBZx) that it's easy for AI to curate news, but "not so easy to retrieve the correct primary source from the news, especially non-English sources in the Global South". He published a test of exactly that. The agent gets a short news alert and has to find the official document behind it, using only the web. Fable 5.2 solved 40 of the 50 tasks, and GPT 6.2 Astra solved 37.

[techieray training lab](https://github.com/techie-ray/techieray_training_lab)

Five of the tasks were traps about things that never happened. Fable caught none of them, and Astra caught two. So the agent has to be greedy, or it will miss law that is hard to find. It also has to be discerning, or it will hand you a source for a law that doesn't exist.

Here is a short version of the skill to paste into your own agent. The lines on cases are my addition, because the skill is about legislation:

```text
Research this question under Singapore law: [question]

1. Search widely to find what applies, including law firm articles,
   news and commentary. Keep a list of everything that may be
   relevant, even if it isn't official.
2. Then open the official source for each one. For legislation, use
   Singapore Statutes Online (sso.agc.gov.sg). For judgments, use
   eLitigation (elitigation.sg). Quote only from those pages, never
   from a search result, an article or memory.
3. For legislation, give the version date shown on the page. Check
   that the provision was in force on [date].
4. For cases, name the court. Prefer the Court of Appeal over lower
   courts, and look for later cases that disagree.
5. Keep law and regulators' guidelines apart. Guidelines are not law.
6. If you can't open an official source, mark that item "found, not
   confirmed". Don't quote someone else's copy instead.
7. If you find no official source, tell me where you looked. The
   law may not exist, or may not have been passed.
8. Give the answer first. End with links to every source, official
   ones listed separately.
```

Rule 6 matters more than it looks. The skill's notes say Statutes Online refuses some automated requests, and there are many law firm copies of any Act, "all of which look fine".

## Being there isn't enough

Good instructions only get an agent as far as what it can open. Zeeker helps with part of that. It indexes 11,110 judgments, so an agent can search their full text and follow the link to the official copy. It doesn't have the statutes.

LawNet has judgments, legislation and books in one place, which makes it the nearest thing Singapore has to OpenCaseLaw. But if an agent can get to the right answer without it, a commercial database has to prove its value by more than just being there. That's what I didn't like about LawNet in September.

[Will LawNet become Just A Bigger Bookcase?](https://www.alt-counsel.com/the-bigger-bookcase/?ref=does-your-agent-need-a-legal-database)

To be fair, they did try to build up their citator functions. Whether a case is still good law is hard to work out from a web search, and I'd love my agent to have that.

So I think there's a stronger case now for LawNet to open itself to agents. It's a bit ridiculous to say so, because it is nowhere near that. There is a pilot API, but it covers judgments, for selected legal tech platforms, whose users need a LawNet subscription. It's certainly not for your own agent.

In November I said there was an obvious eval sitting in Zeeker: can an agent find the right sources of Singapore law? I still haven't written it. Now I'd want it to compare three agents: one with plain web search, one with the instructions above, and one with a true legal database. Raymond's test is a good model, traps included. I'd mark finding and sourcing separately. I can try the first two. For the third, I'd need LawNet to let my agent in.

For solo counsels and small teams, the second one is free to try today. I'd like to know how it goes for you.
