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
post_id: "6b2d4a3ac8b34a0001c54f54"
---

Most of the year so far I've been fighting about harnesses — the programs which run the loop and call the tools on the model. In June, I ran a legal benchmark on two of them and the same model, for over 2200 runs in total, and my stack was 10 points behind the default one.

[My Agent Did the Legal Work. The Benchmark Gave It Zero.](https://www.alt-counsel.com/my-agent-did-the-legal-work-the-benchmark-gave-it-zero/?ref=does-your-agent-need-a-legal-database)

This month, a study from Switzerland showed me something else, too: what the agent can read. I saved the link with a one-line note to myself, "This may support my work with zeeker" (my collection of legal information in Singapore).

It does show how much more effective the agent can get by looking things up on the internet. This presents an interesting challenge to the premise that you have to use a legal commercial database like LawNet and not the Internet. The internet holds a lot of legal information and agents can get a lot of answers there. The thorny questions are whether they are allowed to access the information and whether they can make sense of it the way a lawyer would online.

## Looking things up works

Joel Niklaus and Jonas Hertner used one open-source model, Qwen 3.8 27B (my favourite), in five harnesses and then fed them 518 hard law exam questions. These are the lowest and highest average scores (out of 100) of the 5 harnesses:

| What the agent could read | Lowest | Highest |
|---|---|---|
| Nothing | 24.8 | 27.5 |
| A database of court decisions | 29.8 | 39.5 |
| OpenCaseLaw: decisions, statutes and commentary | 39.5 | 48.4 |

[The legal database is more important than the agent harness](https://huggingface.co/blog/joelniklaus/lexam-hard-agents)

With OpenCaseLaw, each harness improved by at least 14.7 points, and the harnesses started to matter. This is consistent with what I found in June when both of mine had documents to read.

Web search is also useful. On [SG-LegalClarify](https://www.imda.gov.sg/resources/blog/blog-articles/imda-and-scale-advance-ai-evaluation-with-new-legal-reasoning-benchmark), 19 models improved from 53.8% to 63.0% on average in meeting the mandatory marking criteria on the Singapore benchmark from IMDA and Scale. The search methods were different between the providers.

A word of caution. Some caution: the Swiss study is a blog post on mostly Swiss law, and an AI did the marking. OpenCaseLaw is run by Hertner, which the authors refer to. I also run a legal database, but it's not commercial.

## I couldn't find proof that you need Westlaw or Lexis

The first study compares legal databases to nothing. The second compares web search to nothing. I tried to find an independent study that shows that an agent linked to Westlaw or Lexis is better than an agent with web access. No luck.

The closest I found is [Vals AI's legal research report](https://www.vals.ai/industry-reports/vlair-10-14-25) published in 2025. ChatGPT with web access was as accurate as 3 legal research tools on 200 US questions (around 80%). It scored 6 points lower on the authority of sources as it was penalised for citing a lower court or amended law.

[A study of German statutes](https://arxiv.org/abs/2605.23497) also found the same problem. If the law had changed, the web agent would recommend the latest version of the law. However, if the question referred to the previous version, the web agent would still use the latest one. The web agent performed better when using the researchers' collection of laws, searched by date.

Here's a result which goes against using the web to answer the question. [OpenAI's Astra for Law](https://openai.com/index/astra-for-law/) refers to OpenAI's legal index, and answered 54.0% of 200 questions for the US, against 38.7% for the same model using web search alone. It's OpenAI trying out its product, which is also tailored for law.

So I don't think the question is answered, and nobody has tested the web head to head with LawNet in a jurisdiction which might be less known to the models. In two separate studies, the web missed the point that the source should be reliable and correct. You can at least tell an agent to check those.

## Tell the agent what the web is for

One of the best examples I am familiar with is the regulatory skill in LegalQuants' open-source plugin. (I help maintain LQ.AI, another LegalQuants project.) It allows the agent to search broadly, but it is limited in what the agent can rely on.

> Secondary sources tell you an instrument exists. Only the official publisher tells you what it says.

[The regulatory skill, LegalQuants](https://github.com/LegalQuants/lq-plugin-oss/tree/main/skills/core/regulatory)

When I wondered when Singapore's anti-discrimination law in employment will commence, in less than 2 minutes, it told me that the Workplace Fairness Act is expected to commence in late 2027, based on an answer from the Ministry of Manpower in Parliament in November 2026. It also noted that it cannot confirm the commencement date because the Act specifies that the date will be notified in the Gazette. An announced timeline is not a commencement date, and it treated them as different.

The good thing is that it separates finding from sourcing. Sourcing is only for official materials. So, everything else is still there as something found, and I don't exclude too easily.

As a member of LegalQuants like me, Raymond Sun, who also runs the Global AI Regulation Tracker, [published a test](https://lnkd.in/p/gJFUrBZx) which shows how difficult this is. The agent receives a brief news alert and has to find the official document using only the web.

[techieray training lab](https://github.com/techie-ray/techieray_training_lab)

Fable 5.2 and GPT 6.2 Astra managed to find most of the documents. 5 out of 50 tasks were a trick about things that never happened, and 2 out of 10 were found by them. This shows that an agent needs to be greedy but also selective at the same time.

Here is a compact version of the skill you can use on your agent. The comments on cases were added by me because the skill is about legislation. I used the entire skill in my run above and haven't tried this one out:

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

If you look closely, you will see the phrase "found, not confirmed". In my test, the website for the Act on Singapore Statutes Online returned a 404 error, which means page not found. The agent managed to get the original Act from another official page, but it can't confirm whether it is the current version. It states this in the text.

Singapore Statutes Online is a very strange website. It aggressively blocks robots, but it has some of the most liberal terms online. [They allow automated extraction](https://sso.agc.gov.sg/Terms-of-Use) between 3am and 7am (Singapore time) and under certain conditions, and they also specify the scope of the data. If your robot is not allowed, open the page on your own.

So an agent can't work without a commercial database unless the information is provided by official sources, which isn't guaranteed. Many official sources turn agents away, and some don't know they exist or don't care. I reckon this will be different, but maybe not for the better. More official websites will reject agents once they become aware of them. But some will allow them to come in, because at some level, governments try to provide open access to information.

[Zeeker](https://zeeker.sg) is free for now and useful for searching judgments. It catalogues more than 11,000 of them so an agent can search their full text and click on the link to the original source. Unfortunately, it doesn't have the statutes.

## What LawNet has to prove

Having all the judgments, legislation and books you need to practise law is great. LawNet, the subscription service from the Singapore Academy of Law, provides all that in one place. However, if an agent can get to the right answer without it, then having it isn't enough.

[Will LawNet become Just A Bigger Bookcase?](https://www.alt-counsel.com/the-bigger-bookcase/?ref=does-your-agent-need-a-legal-database)

To be fair, LawNet has a citator that shows you how subsequent cases treated the decision. Deciding whether a case is still good law is not straightforward from a search engine, and it'd be nice if my agent could do this.

However, if my agent can find the answer using the web, then I will only notice what LawNet adds if the agent can get there. In other words, the official sources can't always allow an agent to access them. So, a database that lets agents in is worth something. I think there is now a stronger argument why LawNet should open up to agents. I know it's a bit ridiculous to claim this because LawNet is nowhere near this. There is [a pilot API](https://sal.org.sg/articles/singapore-academy-of-law-announces-legalweek-asia-partnership-with-law-com-to-build-asias-flagship-legaltech-conference-unveils-ai-powered-lawnet-upgrades-at-techlaw-fest-2026/), but it only contains judgements on selected legal tech platforms whose users need a subscription to LawNet. I couldn't find anything on it for your agent.

The writing of [an obvious eval](https://www.alt-counsel.com/2026-predictions-full-time/?ref=does-your-agent-need-a-legal-database) has not been completed. Raymond's test is a good model, and it has traps. I would like to compare: web search, web search with the instructions above, and web search with the instructions again with a commercial legal database. I can try the first two. For the third, I need LawNet to allow my agent in.

If you are a solo counsel or working in a small team, you can try the prompt on any agent that can access the web today (including a chatbot with web access enabled). Choose a question you already know the answer to and ask it once with the prompt and once without. See what it found and what it sourced. I am curious to hear how it does for you.
