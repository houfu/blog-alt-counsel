---
title: 'The Database Beat the Agent'
slug: the-database-beat-the-agent
tags:
  - AI
  - LegalTech
  - Singapore
  - zeeker
status: draft
featured: false
github_folder: database-beat-the-agent
custom_excerpt: >-
  I've spent a lot of this year arguing about harnesses. A Swiss study says the
  bigger lever was what the agent gets to read, and it shows me what my own
  database is missing.
---

I've spent a lot of this year arguing about harnesses. In June I ran over 2,200 legal benchmark tasks through two of them with the same model, and my own stack finished ten points behind the default one. Since then I've been telling people that a benchmark score belongs to the harness as much as to the model.

[My Agent Did the Legal Work. The Benchmark Gave It Zero.](https://www.alt-counsel.com/my-agent-did-the-legal-work-the-benchmark-gave-it-zero/?ref=the-database-beat-the-agent)

This month a Swiss study pointed me at something else: what the agent gets to read. Joel Niklaus and Jonas Hertner put one open model into five harnesses and gave them 518 hard law exam questions, first with nothing to look things up in, then with a legal database. The database moved the scores more than the harness did.

[The legal database matters more than the agent harness](https://huggingface.co/blog/joelniklaus/lexam-hard-agents)

I saved the link with a one-line note: "This may support my work with zeeker". It does. It also shows me what Zeeker, my collection of Singapore legal data, is missing.

[HOUFU: one or two lines on what you actually thought when you read it. Your note is the only reaction of yours I could find.]

## One model, five harnesses

A harness is the program around the model: it runs the loop, calls the tools and decides when the work is done. The set-up was simple enough:

- **The model:** Qwen 3.8 27B, an open model small enough to run on a good laptop
- **The harnesses:** mini-swe-agent, OpenCode, Hermes Agent, DeerFlow and Mike, the open source legal assistant
- **The databases:** one server with court decisions only, one with federal statutes only, and OpenCaseLaw, which has decisions, statutes with their past versions, and commentary
- **The marking:** a second AI model graded each answer against the exam solution, three times over

These are the lowest and highest average scores among the five harnesses, out of 100:

| What the agent could read | Lowest | Highest |
|---|---|---|
| Nothing | 24.8 | 27.5 |
| Court decisions only | 29.8 | 39.5 |
| OpenCaseLaw | 39.5 | 48.4 |

With nothing to read, the choice of harness barely registered. One harness used 19 times the tokens of another, and all five still finished within three points of each other. The model on its own, with no harness at all, scored 25.1.

With OpenCaseLaw, every harness gained, by 14.7 to 21.8 points.

The harness didn't stop mattering. With court decisions only, the best and worst harnesses were 9.7 points apart, and with OpenCaseLaw they were 9.0 apart. But those gaps opened up only once there was something to read.

## I don't think June was wrong

Harvey's benchmark gives the agent a closed set of documents for each task. Both of my set-ups were reading the same file, so what separated them was everything around the model: when the run ended, how the Word document got written, whether the judge could open it. The Swiss study let the reading change as well, and the reading turned out to be the bigger lever.

Neither is wrong. If your agent works on documents you hand to it, like a contract review, I'd look at the harness first. If it has to go and find the law, I'd look at what it can open.

## Statutes did most of the work

The authors also took the sources apart, using two of the harnesses. OpenCaseLaw's statute tools alone recovered about 80% of its gain. The court decisions server alone recovered between 51% and 59%. The two overlap, because decisions can quote statutes.

This is where the study points back at me. As I write this, Zeeker holds 11,110 judgments, along with PDPC decisions, commentaries, ministry press releases and, since this month, an index of Hansard. It doesn't hold the statutes. In the study's terms, Zeeker looks more like the court decisions server than like OpenCaseLaw.

I ran into this in October, when I built Marshall, my proof of concept for a Singapore law agent. It runs on the same open model as the study. The statutes came from Joshua Ng's Statutes MCP and Hansard from Yu Chou Teo's gateway, because Zeeker had neither. Where the content was thin, so was Marshall.

[HOUFU: one real example of Marshall coming up short because a source wasn't there. I looked and couldn't find one.]

[Full-Time: The Year My Predictions Rode a Roller Coaster](https://www.alt-counsel.com/2026-predictions-full-time/?ref=the-database-beat-the-agent)

There's a more encouraging result in the same section. The authors paired the court decisions server with the separate statutes server. On OpenCode, the average went from 26.7 with nothing to 44.9 with the pair, against 48.4 for OpenCaseLaw. You don't need one database that has everything. Two separate ones, plugged into the same agent, got most of the way there.

## The bookcase gets a point back

In September I worried that LawNet was becoming a bigger bookcase: more content, and none of it doing a piece of work for you.

[Will LawNet become Just A Bigger Bookcase?](https://www.alt-counsel.com/the-bigger-bookcase/?ref=the-database-beat-the-agent)

If reading matters this much, the bookcase deserves more credit than I gave it. LawNet has the judgments, the legislation and the books in one place, which is closer to OpenCaseLaw than Zeeker is. The difference is that the agents in the study could open theirs. LawNet has a pilot API for selected legal tech platforms, and I don't have access to it.

[HOUFU: this section is my suggestion, not something you've said. Keep it only if you agree that the study cuts against your September post.]

## Some reasons to go slowly

Jonas Hertner, one of the two authors, develops and runs OpenCaseLaw. They disclose it. I should do the same: I run a legal database, so this is a convenient result for me.

It's one model, with one attempt at each question. An AI did the marking, and the authors haven't checked it against human graders on this set. The questions are ones that strong models did badly on, which may favour looking things up. Mike was tested on a single chat turn, not on the document work it was built for.

Reading isn't free either. With OpenCaseLaw, the harnesses used 3 to 25 times the tokens they used without it, and the authors say they can't separate the benefit of the sources from the benefit of the extra tokens. The best average was still only 48.4 out of 100.

And it's mostly Swiss law. The nearest thing I've seen for Singapore is [the benchmark IMDA and Scale announced](https://www.imda.gov.sg/resources/blog/blog-articles/imda-and-scale-advance-ai-evaluation-with-new-legal-reasoning-benchmark), where giving 19 models web search raised the average from 53.8% to 63.0%. So looking things up helps here too. It doesn't tell you which sources to look in.

In November I said there was an obvious eval sitting in Zeeker: can an agent find the right sources of Singapore law? I still haven't written it. This study is a decent template for one.

## Ask what it reads

For solo counsels and small teams, this is the easier half of the problem. Most of us will never tune a harness. We can choose what the agent is connected to.

In June I suggested three questions to ask about a benchmark score. When someone shows you a legal AI tool, I think of three more:

1. **Which sources of Singapore law can it open?** For anything else, it is relying on its training or a web search.
2. **Are the statutes in there, or only the cases?** On this study, I'd want the statutes first.
3. **Can I connect a source of my own?** If you can, adding a source may do more for you than changing tools.

Zeeker is free and takes about five minutes to connect. It covers cases and not statutes, so pair it with something that does.

The pieces for Singapore are already here, in different hands. There's Zeeker, Joshua's Statutes MCP, Royce Hoe's Open Hansard, and SOLID from SMU, which I paired with Marshall and Zeeker at a workshop this month. The study got most of the way with two. I'd like to see how far we get with ours.
