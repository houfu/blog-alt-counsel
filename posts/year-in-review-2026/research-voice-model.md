# Research: how much of his own writing does Houfu need to train a small "write like me" model?

Prepared 2026-12-10 for the year-in-review-2026 post (Houfu: "Perhaps I should train my own small llm to write like me." / "It's a thought"). Working note, not post copy. **(est.)** marks any number that is my estimate, not from a source or a repo count.

## Bottom line

1. **Minimum viable:** an "editor" model that cuts like him, trained on **~100–300 before→after edit pairs (est.)**; a full "writer" model from **~40k–100k words of his own prose (est.)**. No source gives a hard threshold for either.
2. **Good:** ~1,000 preference pairs (vendor guidance) and 150k+ words that include spoken material (est.).
3. **What he has now:** ~60,000 words published (~45,000 in 2026) across 33 posts. But most of it was drafted by Claude and edited by him. His purely hand-written prose is under ~5,000 words (est.). The git history holds ~140 clean paragraph edit pairs, plus a few hundred noisier ones.
4. **Narration:** his blog prose won't teach a spoken register. Transcripts of his talks would. Cloning his actual voice takes seconds of audio for zero-shot, or roughly 5–30+ minutes for a fine-tune.
5. **Cost:** a fine-tune costs free (Mac) to ~US$20 (rented GPU) (est.). The cheap, useful first step is an eval, not training.

## Approaches compared

| Approach | Data needed | Cost (est.) | Fit for him |
|---|---|---|---|
| Frontier model + 3–5 retrieved passages of his + short rule list | 10–20 canonical passages (has) | cents per draft | High. Close to what he does now; few-shot beats zero-shot in every study found |
| Small local model + retrieved passages, *no* long guide | Same | Free | Worth testing: his own 45→29 result says to keep instructions short |
| **"Editor" LoRA via DPO/ORPO on his edit pairs** | ~100–300 pairs (est.); DITTO claims <10 demos with generated negatives; AWS says 1,000 | Free on Mac to <US$10 cloud | **Best fit.** Matches his core trait (he cuts) and uses data no one else has |
| SFT LoRA "writer", 7–8B | ~40k–100k words (est.) | Free on Mac, ~1–3 h (est.) | Medium. Corpus is half Claude's voice; overfitting risk |
| SFT LoRA "writer", 27–32B | Same; QLoRA needs ~22–26 GB | US$5–20 rented GPU (est.) | Medium. Better fluency, same data problem |
| Voice-clone TTS for narration audio | 3–10 s (zero-shot); ~5–30+ min (fine-tune) | Free locally | Separate decision; consent issue below |

## 1. What he actually has (measured in the repo)

**Published prose.** 33 published post files, frontmatter, code, URLs and markdown stripped: **59,870 words**, of which **44,947** are dated 2026. Some posts lack `published_at`; for those I used the date the file entered git, so the 2026 split is approximate. At ~1.3 tokens per word (est.), that is ~80k tokens. It is a small corpus by any fine-tuning standard.

**The contamination problem.** This matters more than the word count. 132 of 193 commits in 2026 carry a Claude co-author trailer. The voice corpus doc says most posts are Claude drafts that Houfu then cut. So SFT on the published posts teaches a Claude-plus-Houfu hybrid, and it trains in the very flourishes he deletes. The only post the repo calls 100% hand-written is `my-voice-worked` (541 words locally; the corpus doc says the local file is a stub). Commit `73f7805` holds his rawest prose. The voice corpus also names `three-years-100-members...` as a likely Ghost-only hand-written post that is not in the repo.

**Edit pairs (preference data).** Method: I took 17 commits that sync his Ghost or hand edits (`git log --grep` for sync / Ghost edits / hand / "A human wrote", e.g. `cd89de1`, `b0d56f0`, `6811273`, `73f7805`). For each, I paired removed and added prose lines (8+ words, no frontmatter, links or images) by text similarity.
- **138** paragraph pairs changed but recognisably the same paragraph (similarity >0.4). These are clean before→after pairs.
- **~390** removed and **~370** added paragraphs with no match: heavy rewrites, moves, cuts, whole-file syncs.
- The hand-mined August corpus (`docs/voice-edit-corpus-2026-08.md`) attributes roughly **60–90** distinct deltas strictly to him. Its rule tallies overlap.

**Estimate: 100–250 usable pairs after cleaning (est.).** Caveat: some sync commits also carry Claude's mechanical fixes, so attribution needs a manual pass. A larger, noisier pool is first Claude draft vs. published final for each post. It mixes his edits with reviewer-driven rewrites.

**Sources he could add (not accessed):**
- LinkedIn posts
- Speaker notes and recordings of his five 2026 talks (spoken register; see §3)
- His pre-alt-counsel blog archive
- Ghost-only posts
- Newsletter intros
- Future edits: every final sync from now on adds pairs at no extra cost

## 2. How much data style fine-tuning needs

- **Style is the cheap part.** LIMA tuned a 65B model on 1,000 curated examples. Its "superficial alignment hypothesis" holds that tuning mostly teaches format and style; knowledge comes from pretraining. A writer model won't learn new facts from his posts. It will learn his surface habits. (LIMA, 2023)
- **Small-author imitation is still hard.** Patel et al. gave target authors only 16 posts (~500 words). In-context methods were the strongest baseline, but "current approaches do not yet fully master the task." Wang et al. (EMNLP Findings 2025) tested 400+ authors. Models approximate style in news and email but "struggle with nuanced, informal writing in blogs and forums", which is his genre. Jemama & Kumar (2025): prompting strategy mattered more than model size, with few-shot up to 23.5× zero-shot on style matching.
- **Practitioner datapoints, not thresholds.** One write-up tuned Llama 3.1 70B on ~20 full blog posts plus ~94 instruction/Q&A examples (search excerpt only). Flavio Copes (29 Nov 2026) did two runs. On a Mac (M4 Pro), a 7B LoRA trained on 153 pairs gave an adapter that "worked surprisingly well on style". In Colab, a Gemma 4 31B LoRA used 1,516 examples, split by post. I found **no source with a minimum word count**. The 40k–100k range above is my estimate, extrapolated from these.
- **Parroting risk.** With ~80k tokens, a few epochs make memorisation likely. Studies find LoRA memorises less than full fine-tuning. Risk rises with epochs, learning rate and LoRA rank, and perplexity can rise while task scores look fine. Mitigations: 1–2 epochs, low rank, hold out whole posts, and run prefix-completion checks.

## 3. Alternatives that need less data

- **Preference tuning on demonstrations (DITTO).** Stanford's DITTO (ICLR 2025) uses **fewer than 10 demonstrations**. It treats the user's version as preferred over the model's own outputs, then trains with DPO. In its user study (N=16), people *edited GPT-4 email drafts*, which is exactly his Claude-draft→Houfu-edit loop. Win rates: DITTO 68.8% > SFT 55.5% > few-shot 51.6% > zero-shot 27.3%. The authors say demonstrations are an order of magnitude more sample-efficient than pairwise preferences.
- **Counter-evidence.** AWS recommends ≥1,000 preference pairs for DPO. A 2026 study of small models on sonnet generation found DPO "limited in extremely low-resource settings": its best result used 97 pairs, and a 325-pair set collapsed because the prompts repeated. Prompt diversity matters more than pair count.
- **A cutting editor, not a writer.** His edits mostly delete (bookmark lead-ins 9/9 deleted; aphoristic kickers; inferred emotion). An editor only learns *what to remove* from a draft. That is narrower, easier to evaluate, and suits a small model. The large model still writes. (est.: the most promising design given his data)
- **Prompting, done short.** IFScale (NeurIPS 2025) shows instruction-following degrades as instruction count rises, with size-dependent patterns. That is consistent with his 45→29. For a small model, use 3–5 retrieved paragraphs of his and a handful of rules, not the 3,000-word voice guide.

## 4. Narration for videos

**(a) Script text.** Narration is written for the ear: shorter sentences, no bullets or bookmark cards, spoken signposting. Recent work on speech-friendly output uses preference tuning (speech-style preferred over written-style) and rewrites that strip markdown and lists. His blog corpus has almost no spoken register. Best source: transcribe his talk recordings. At ~130 words per minute (est.), a 30-minute talk is ~4,000 words; all five 2026 talks might give 10–15k words (est.). Practical route: the editor model cuts the blog draft, then a frontier model makes a spoken pass with 2–3 of his transcript excerpts as examples.

**(b) His actual voice.**
- **Zero-shot:** Qwen3-TTS Base (open weights, 0.6B/1.7B) advertises a 3-second clone. Chatterbox claims ~5 s (MIT; reported retired as research in Aug 2026). XTTS-v2 needs ~6 s (non-commercial licence).
- **Fine-tune:** one XTTS guide says 2 min gives a noticeable likeness and 5–10 min sounds natural. A RunPod F5-TTS tutorial asks for ≥30 min, best at 1–2 h.
- **Consent:** cloning his own voice is fine, but a 3-second clone means anyone can clone him from a talk video. Label synthetic narration and keep the reference audio private.

## 5. Cost, time, hardware

- **Mac (MLX, `mlx_lm.lora`).** One guide estimates 1,000 iterations of a 7B LoRA at ~20 min on an M3 Max (unverified). For his corpus, ~1–3 h for 8B (est.); 27B QLoRA plausibly overnight on 64GB+ unified memory (est.; I found no benchmark). Cost: electricity.
- **Rented GPU.** Unsloth's QLoRA minimums are ~6 GB (8B), ~22 GB (27B) and ~26 GB (32B). Its Qwen3.8-27B page says 24 GB is enough. RunPod 2026 rates: A100 ~US$1.19–2.19/h, H100 ~US$1.99–4.39/h depending on tier. A 27B run of 2–4 h ≈ **US$5–15, ~SGD 7–20 (est.; 1 USD ≈ 1.3 SGD est.)**. That is within his ~US$25 weekend-test budget.
- **The real cost is his time:** cleaning 100–250 pairs by hand, about an evening per 100 (est.).

## 6. How he'd know it worked

Build the eval before training, the way he scored models in December.

1. **Canary-cut test (editor).** Hold out ~30 edit pairs from posts after the August corpus, split by post. Each Claude paragraph contains a known canary: the sentence he actually deleted (bookmark lead-in, kicker, inferred feeling). The case fails if the canary survives. Also fail if the output gets longer, since he cuts. Compare three arms: base Qwen 3.8 + short prompt, a frontier model + voice guide, and the tuned editor.
2. **Blind A/B (writer).** 20 held-out paragraphs, his real one vs. the model's, shuffled. Houfu, or a reader who knows his work, picks the human. Near 50% means indistinguishable. Above ~75% means the model gives itself away (thresholds est.).
3. **Parrot check.** Give the model the first 30 words of training paragraphs. Flag any 20+ word verbatim continuation.
4. **Fact canaries.** Ask for a post on a topic he hasn't written about. Fail if it invents his numbers, hours or opinions. This is his own rule: "numbers must be lived."

## Uncertainty

- No source gives a minimum word count or pair count for personal-style LoRA. All thresholds above are extrapolations, marked (est.).
- I could not fetch full papers or pages in this session (network allowlist). Findings come from search-engine excerpts. Verify DITTO's per-user demo count and the Copes results tables before quoting them in the post.
- The pair counts are heuristic (line similarity). Attribution to Houfu rather than Claude was not checked pair by pair.
- 2026 word split uses git-add dates for posts missing `published_at`.
- Mac training times for 27B are unbenchmarked. GPU prices changed several times in 2026.
- The 45→29 result is from his own talk (one task, one small model). It supports "keep prompts short for small models", not "small models can't do style".

## Sources (all accessed 2026-12-10, via search excerpts)

- LIMA: https://arxiv.org/abs/2305.11206
- Patel et al., Low-Resource Authorship Style Transfer: https://arxiv.org/abs/2212.08986
- Wang et al., Catch Me If You Can? (EMNLP Findings 2025): https://arxiv.org/abs/2509.14543
- Jemama & Kumar, How Well Do LLMs Imitate Human Writing Style?: https://arxiv.org/abs/2509.24930
- Shaikh et al., DITTO / Aligning LMs with Demonstrated Feedback: https://arxiv.org/abs/2406.00888 ; code https://github.com/SALT-NLP/demonstrated-feedback
- SFT–DPO in small language models (sonnets): https://arxiv.org/pdf/2603.20100
- AWS DPO guidance: https://docs.aws.amazon.com/sagemaker/latest/dg/nova-dpo.html
- IFScale: https://arxiv.org/abs/2507.11538
- LoRA memorisation: https://arxiv.org/abs/2507.21009 ; https://arxiv.org/html/2506.20856v1
- Speech-worthy alignment: https://arxiv.org/html/2603.12565
- Flavio Copes, Gemma 4 31B LoRA on pre-AI writing: https://flaviocopes.com/train-lora-writing-style/
- Blog fine-tune (Llama 3.1 70B): https://didierlopes.beehiiv.com/p/fine-tuning-an-llm-on-my-blog-posts
- Unsloth requirements: https://unsloth.ai/docs/get-started/fine-tuning-for-beginners/unsloth-requirements ; Qwen3.8 training: https://unsloth.ai/docs/models/qwen3.8/train
- MLX LoRA guide: https://towardsdatascience.com/lora-fine-tuning-on-your-apple-silicon-macbook-432c7dab614a
- RunPod pricing: https://www.runpod.io/pricing ; change log https://pricingsaas.com/companies/runpod/diffs/2026W37
- Qwen3-TTS: https://github.com/QwenLM/Qwen3-TTS
- Open-source TTS overview (Chatterbox, XTTS, F5): https://www.resemble.ai/resources/best-open-source-ai-voice-cloning-tools ; https://www.cekura.ai/blogs/open-source-tts
- XTTS fine-tune minutes: https://botmonster.com/ai/train-custom-text-to-speech-voice-coqui-tts/
- F5-TTS fine-tune: https://www.runpod.io/blog/clone-your-voice-f5-tts
- Repo: `docs/voice-edit-corpus-2026-08.md`, `docs/Houfu_Voice_Guide.md`, `posts/year-in-review-2026/discussion.md`, git history.
