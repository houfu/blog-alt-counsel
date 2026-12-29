---
title: Does Your Agent Need a Legal Database?
slug: does-your-agent-need-a-legal-database
tags:
  - AI
  - LegalTech
  - Singapore
  - zeeker
status: published
featured: false
github_folder: database-beat-the-agent
custom_excerpt: >-
  Agents do better at legal work when they can look things up. But do they need
  a commercial legal database, or is the web enough? I looked for proof, found
  less than I expected, and ended up with a prompt, a problem with official
  sources, and a question for LawNet.
post_id: 6b2d4a3ac8b34a0001c54f54
feature_image: >-
  https://storage.ghost.io/c/33/4e/334edc26-d66c-4112-a0d8-6528c3cd17c4/content/images/2026/12/photo-1542722577-bdee40a0ee89.jpeg
published_at: '2026-12-29T00:53:57.000Z'
---

Most of the year so far I've been fighting about harnesses — the programs which run the loop and call the tools on the model. In June, I ran a legal benchmark on two of them and the same model, for over 2200 runs in total, and my stack was 10 points behind the default one.

[My Agent Did the Legal Work. The Benchmark Gave It Zero.](https://www.alt-counsel.com/my-agent-did-the-legal-work-the-benchmark-gave-it-zero/?ref=does-your-agent-need-a-legal-database)

This month, a study from Switzerland showed me something else, too: what the agent can read. I saved the link with a one-line note to myself, "This may support my work with zeeker" (my collection of legal information in Singapore).

It does show how much more effective the agent can get by looking things up on the internet. This presents an interesting challenge to the premise that you have to use a legal commercial database like LawNet and not the Internet. The internet holds a lot of legal information and agents can get a lot of answers there. The thorny questions are whether they are allowed to access the information and whether they can make sense of it the way a lawyer would online.

## Looking things up works

<!--members-only-->

Joel Niklaus and Jonas Hertner recently published an article titled [The legal database is more important than the agent harness](https://huggingface.co/blog/joelniklaus/lexam-hard-agents). They used one open-source model, Qwen 3.8 27B (one of my favourites), in five harnesses and then fed them 518 hard law exam questions.

![Chart of average scores for five agent harnesses on 518 legal tasks, without a legal server and with OpenCaseLaw. Every harness gains at least 14.7 points with OpenCaseLaw.](https://storage.ghost.io/c/33/4e/334edc26-d66c-4112-a0d8-6528c3cd17c4/content/images/2026/12/image-3.png)

Average score of each harness without a legal server (hollow) and with OpenCaseLaw (filled). Capped lines show 95% bootstrap intervals, estimated by repeatedly sampling from the 518 tasks. Each arrow marks a harness's gain from OpenCaseLaw, given in points on the right. The dashed line is the single model call without tools. [[Source](https://huggingface.co/blog/joelniklaus/lexam-hard-agents)]

With [OpenCaseLaw](https://opencaselaw.ch/?lang=en), an open record of Swiss law similar to Zeeker, **each harness improved by at least 14.7 points**. The gain from using a legal server like OpenCaseLaw and a harness, compared to just using a harness and a plain call, is astronomical to say the least.

The value of Web search is also demonstrable closer to home. The headline finding of [SG-LegalClarify](https://www.imda.gov.sg/resources/blog/blog-articles/imda-and-scale-advance-ai-evaluation-with-new-legal-reasoning-benchmark) is that models frequently fail to recognise when they need more information and leave substantial room for improvement when tested in question answering for the Singapore legal jurisdiction. However it is also clear from its findings that plain, native web search does improve performance. **19 models improved from 53.8% to 63.0% on average in meeting the mandatory marking criteria on the Singapore benchmark from IMDA and Scale**.

![Chart of SG-LegalClarify results for 19 AI models with and without web search. All 19 improve with web search, by varying amounts.](https://storage.ghost.io/c/33/4e/334edc26-d66c-4112-a0d8-6528c3cd17c4/content/images/2026/12/CleanShot-2026-12-25-at-12.09.31-PM.png)

SGLegalClarify's results show that all 19 models improve with web search with varying gains. [Source: [https://arxiv.org/pdf/2611.19643](https://arxiv.org/pdf/2611.19643)]

## I couldn't find proof that you need Westlaw or Lexis

The first study compares legal databases to nothing. The second compares web search to nothing. I tried to find an independent study that shows that an agent linked to Westlaw or Lexis is better than an agent with web access. No luck.

The closest I found is [Vals AI's legal research report](https://www.vals.ai/industry-reports/vlair-10-14-25) published in 2025. ChatGPT with web access was as accurate as 3 legal research tools on 200 US questions (around 80%). It scored 6 points lower on the authority of sources as it was penalised for citing a lower court or amended law.

[A study of German statutes](https://arxiv.org/abs/2605.23497) also found the same problem. If the law had changed, the web agent would recommend the latest version of the law. However, if the question referred to the previous version, the web agent would still use the latest one. The web agent performed better when using the researchers' collection of laws, searched by date.

Here's a result which goes against using the web to answer the question. [OpenAI's Astra for Law](https://openai.com/index/astra-for-law/) refers to OpenAI's legal index, and answered 54.0% of 200 questions for the US, against 38.7% for the same model using web search alone. It's OpenAI trying out its product, which is also tailored for law.

So I don't think the question is answered, and nobody has tested the web head to head with a specialised legal database (like LawNet) in a jurisdiction which might be less familiar to the models.

## Tell the agent what the web is for

In the studies I mentioned in the previous section, the web missed the point that the source should be reliable and correct. An obvious fix: tell an agent to check it.

One of the best examples of such a workflow I am familiar with is [the regulatory skill](https://github.com/LegalQuants/lq-plugin-oss/tree/main/skills/core/regulatory) in LegalQuants' open-source plugin. (I contributed `$my-lq-moment` to that plugin) It allows the agent to search broadly, but it is limited in what the agent can rely on.

> Secondary sources tell you an instrument exists. Only the official publisher tells you what it says.

When [I wondered when Singapore's anti-discrimination law in employment will commence](https://chatgpt.com/s/cx_6b2ded8e20288191af707837b509abc4), in less than 2 minutes, it told me that the Workplace Fairness Act is expected to commence in late 2027, based on an answer from the Ministry of Manpower in Parliament in November 2026. It also noted that it cannot confirm the commencement date because the Act specifies that the date will be notified in the Gazette. An announced timeline is not a commencement date, and it treated them as different.

The good thing is that it separates finding from sourcing. Sourcing is only for official materials. So, everything else is still there as something found, and I don't exclude too easily.

As a member of LegalQuants like me, Raymond Sun, who also runs the Global AI Regulation Tracker, [published a test](https://lnkd.in/p/gJFUrBZx) which shows how difficult this is. The agent receives a brief news alert and has to find the official document using only the web.

Fable 5.2 and GPT 6.2 Astra managed to find most of the documents. 5 out of 50 tasks were a trick about things that never happened, and 2 out of 10 were found by them. This shows that an agent needs to be greedy but also selective at the same time.

Here is a compact version of the skill you can use on your agent. You could treat this like a simple schematic as a suggestion for what your agent should do. (If you have access to plugins and can install them, why don't you just use the LQ Plugin, right?)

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

So an agent can't work without a commercial database unless the information is provided by official sources, which isn't guaranteed. Many official sources turn agents away, and some don't know they exist or don't care. I reckon that in 2027 things will be different, but maybe not for the better. More official websites will reject agents once they become aware of them, being concerned with security and managing the load on their websites. But some will allow them to come in, because at some level, governments try to provide open access to information to their citizens.

For now, [Zeeker](https://data.zeeker.sg) is free and useful for searching judgments. It catalogues more than 11,000 of them so an agent can search their full text and click on the link to the original source. Unfortunately, it doesn't have the statutes, but that's something I am working on. There appear to be more than a handful of sites focused on providing Singapore law, so I can't sit on my laurels for too long.

## What LawNet has to prove

Having all the judgments, legislation and books you need to practise law is great. It's a fundamental principle which lawyers have learned for decades. LawNet, the subscription service from the Singapore Academy of Law, provides all that in one place. The challenge is that if you, powered by an AI agent, can find those same materials on the web, then LawNet is not as useful or critical as it used to be.

[Will LawNet become Just A Bigger Bookcase?](https://www.alt-counsel.com/the-bigger-bookcase/?ref=does-your-agent-need-a-legal-database)

The studies above show that having access to the broader net counts, and if you can get the agent to figure out what to do with the broad (and somewhat unreliable) nature of the information it found, then I think good enough for a first pass is within reach.

All these challenges mean that a service like LawNet needs to prove that it can provide more than a curated list of reading materials. To be fair, LawNet has introduced a citator, which tells you how later cases and materials treated a judgment. Whether a case is still good law is hard to work out from a web search, and I'd love my agent to have that. LawNet is also [piloting API access](https://sal.org.sg/articles/singapore-academy-of-law-announces-legalweek-asia-partnership-with-law-com-to-build-asias-flagship-legaltech-conference-unveils-ai-powered-lawnet-upgrades-at-techlaw-fest-2026/) for selected legal tech platforms. But it is going to take some time before LawNet gets anywhere close to letting your own agent in.

For a small firm, LawNet was the equaliser. Now smaller firms need help just to afford the AI tools. Jimmy Yim SC, who was recently elected to the Law Society's Council, [has proposed](https://www.linkedin.com/feed/update/urn:li:activity:7540615227789389824/) collective bargaining with AI providers to bring down the cost for smaller firms and sole practitioners. But a cheaper agent still can't open LawNet, and that part of the need feels ignored.

In the meantime, I would suggest that the net is a great place to start. If you are a solo counsel or working in a small team, you can try the prompt on any agent that can access the web today (including a chatbot with web access enabled). Choose a question you already know the answer to and ask it once with the prompt and once without. See what it found and what it sourced. I am curious to hear how it does for you.
