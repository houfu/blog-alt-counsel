---
title: The Year My Day Job and Night Job Collided
slug: day-job-night-job-collided
tags:
  - AI
  - LegalTech
  - OpenSource
  - WorkLifeBalance
status: scheduled
featured: false
github_folder: year-in-review-2026
post_id: 6b1aa2aa49e3b8000118894b
published_at: '2026-12-17T01:18:00.000Z'
feature_image: >-
  https://storage.ghost.io/c/33/4e/334edc26-d66c-4112-a0d8-6528c3cd17c4/content/images/2026/12/YF_tf2.png
custom_excerpt: >-
  In 2026 I spoke on stage, maintained an open source project, and kept this
  blog going until the year filled up. A look back at the first year my day job
  and night job collided, and what AI showed me about my own limits.
---

It's been a wild year. If you asked me at the beginning of 2026 whether I would be presenting my internal building efforts at a global meeting of colleagues, I would have smirked. I obviously would like to talk about what I built, but would others be interested in it?

The answer exceeded my expectations. I talked about my legal review agent, as well as my second brain at work. Like Dr Frankenstein, I've cobbled these components together from whatever functions I could find in my Microsoft environment.

Another aspect of what has changed this year for me is also legitimacy. Back in 2022, when I first implemented a document generator in my company, it was funded from my *welfare* budget. It was treated as a perk, a harmless side project. Now it's an official component of legal's budget and supported by the IT department.

These are just small vignettes. Here's the rest of the year.

## I started speaking in public

I did have a goal to do some public speaking in 2026. Maybe I would apply for some speaking slots and look out for opportunities. To be honest, I didn't expect it to happen so early, or so often.

I took the stage in a public space no less than 3 times this year, seemingly out of obscurity and talking about AI, and about lawyers building with AI. My favourite talk was the one I gave to compliance professionals at the Society of Corporate Compliance and Ethics (SCCE) conference in Singapore. Here, I got an opportunity to use AI to map out and execute [over 200 slides for a one-hour talk](https://houfu.github.io/what-ai-demands/) complete with handouts and research.

A familiar theme I wandered around was the lawyer **co-existing** with AI. I wrote the material on how lawyers were giving up applying their expertise to happily agreeing with their AI chatbot as well as suffering burnout due to the successful use of AI. I wrote that material in February and March this year — I was secretly glad it was still relevant in July!

Besides the stage, I was also involved in one to one mentoring with senior lawyers from around the world both in law firms and in house departments. I took on four this year, each spending a month building a project. It’s great to be around and feel inspired by other lawyers who are just starting to build their own things.

Honestly when I started public speaking, I thought I would struggle at it, but it seems to be more natural than I expected.

In January I brought flash cards to ensure that I didn’t miss out on points or forget what to say. Instead I left them in my bag and had to speak from my gut, which turned out to be fine. By the end of the year, I had honed my speaking practice till I didn’t need any notes to speak. The fact is that I knew my stuff and was speaking from the heart. Authenticity is one of the nicest things people who have heard me speak say about me.

I really wonder if I’d be able to find new opportunities to speak in 2027. I suppose I have to keep my eye out and continue writing here!

## I became a maintainer

Another goal I wanted to accomplish this year was to be an open source maintainer. Specifically I wanted to do a project where I maintained someone else’s  code. This was part of my objective of writing [a post about legal open source like MikeOSS and others](https://www.alt-counsel.com/lawyers-not-on-each-others-code/). I knew even from the research that such opportunities will be rare.

A great opportunity came when I was offered a chance to be a maintainer of [LQ.AI](https://legalquants.github.io/lq-ai/). I had benefited a lot from the LQ community so I was very grateful to give back. However, selfishly, this project provided a platform for me to work on advanced CI and open source project management, as well as cool stuff like writing my own harness and UI. It ain’t MikeOSS, but I’m proud to say we’ve been able to tap on the expertise and energy of many LQ members in making LQ.AI.

[I'm the Official Cat Herder of a Legal AI Project](https://www.alt-counsel.com/official-cat-herder/?ref=day-job-night-job-collided)

You can see the change in my GitHub contribution profile. My GitHub activity used to be almost all commits. These days, much of my LQ work is code review and pull requests, which means I'm growing as a maintainer and not just a coder.

![My GitHub contribution activity for 2026, showing code review and pull requests alongside commits](https://storage.ghost.io/c/33/4e/334edc26-d66c-4112-a0d8-6528c3cd17c4/content/images/2026/12/image-2.png)

While there have been several wins for me on this front, I haven’t been able to implement LQ.AI for myself at work. Open source projects have limits, and unfortunately the stage of its development right now meant that it wasn’t ready to endure day to day work. I felt quite despondent that it didn't work out that way but that doesn’t mean the software can’t make someone happy. I still had fun working with people all over the world to develop what is a pretty impressive piece of software.

Do I think that being able to run an open source project, reviewing code and encouraging contributors is an important skill today? I think it is, even if I won’t put it on my CV just yet. There are still a lot of meaty challenges in LQ.AI for me to sink my teeth in, but if anybody in the legal fraternity in Singapore wants to do an open source project and needs a partner, talk to me.

## I ran out of infrastructure

I'm still surprised I kept this blog going at that pace for so long.

This blog runs on what I call a writing machine: this repository, an AI coding agent, and a set of rules that grew around them. About two-thirds of the commits to this blog in 2026 were co-written with Claude. There are reviewer personas that remember what I rejected last time. There are hooks that stop a post from going out with formatting that breaks Ghost. There are research agents that give every post factual backing. In August I rebuilt my voice guide from six months of my own edits, mostly cuts.

It worked, until the year filled up. From January to August, I published two or three posts every month. In September I published once. In October, not at all.

The machine made writing faster. It didn't make me more available. Speaking takes preparation. Maintaining takes an hour a day, sometimes a lot more. The day job takes the day. Now that I expect to build almost every hour, sometimes I just lie in bed deep in the night, wondering about the computer games I don’t play anymore.

I also didn’t expect advancement in frontier models would work against me here. As frontier models become more tuned to coding and performing agentic tasks, in my experience their ability to generate readable content seems to have suffered. The more I tuned the workflow, the more I hated how I sounded here.

It’s definitely a problem. Blogs may not be as popular as they were several years ago, but they have long been the nexus of where my thinking gets fleshed out, and the platform for action. The article for my policy suggestions started here before being fanned out to LinkedIn. My thinking and work on open source started with an article here too. This place is valuable.

So I’ve been feeling vexed about how to solve this. For now, I have settled on building more infrastructure by setting up a second brain to collect more of my thoughts so I can create a pipeline for the blog. Perhaps more ambitiously, I decided that I could train a small model to write the way I sound. I don't know yet if it will work.

## My day job and night job collided

For most of my career, my day job and my night job lived in separate rooms. At work I was in-house counsel. At night I wrote code, then blog posts, about legal technology.

This year the wall came down.

My building gained a ton of legitimacy and traction at work. I was more than ready with all the knowledge and skills I already acquired during my night job to whip out something during the day. Open source management also made other project management much easier. I was able to be confident enough to plan projects and work with owners to implement them. That’s a shade of the new lawyer, I believe.

[Full-Time: The Year My Predictions Rode a Roller Coaster](https://www.alt-counsel.com/2026-predictions-full-time/?ref=day-job-night-job-collided)

Outside of work, these skills were in demand and appreciated, and they let me hone my public speaking and presence.

The thing I keep coming back to is a slide from my July talk. I was talking about AI in compliance, and the line was that the always-on machine doesn't only whisper at your colleagues. It whispers at you.

![A projected slide reading "The always-on machine doesn't only whisper at your colleagues. It whispers at you."](https://storage.ghost.io/c/33/4e/334edc26-d66c-4112-a0d8-6528c3cd17c4/content/images/2026/12/image-1.png)

*My favourite slide of the year.*

In that part of the presentation, I was talking about analytics. A very capable machine can draw interesting conclusions about the work you have to do, but also about you. I’ve long wondered how far I can go and how much more I can pull out of AI. What it showed me was that the limits of my capabilities were in my mind, and that I had more to give.

When I look at how people in other jurisdictions are doing, I wonder whether I have truly explored everything that is possible with AI, or I am just in a place where these things are less important. I’m OK with that, as long as I know I’ve tried my best, and any failure is not for want of trying.

I’m still excited every day, a bit tired and fearful. Do you feel the same way too?
