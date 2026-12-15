# StoryScope: structural tells

Source: Jenna Russell, Rishanth Rajendhran, Chau Minh Pham, Mohit Iyyer and John Wieting, "StoryScope: Investigating idiosyncrasies in AI fiction", arXiv 2604.03136v6, 2026 (https://arxiv.org/abs/2604.03136). The paper is a preprint with no venue stated. This file summarizes it and quotes short phrases. It does not reproduce the paper's text, data or code.

Section G of [SKILL.md](../SKILL.md) is built on this file. Read it when you need the figure behind a structural check, the full list of fiction tells or the limits of the evidence.

## What the paper did

The authors took 10,272 human short stories from published anthologies and had a model write a short prompt for each one. Five LLMs then wrote a story from each prompt: Claude Sonnet 4.6, GPT-5.4, Gemini 3 Flash, DeepSeek V3.2 and Kimi K2.5. The corpus holds 61,608 stories with a mean length of 4,753 words.

Each story was scored on 304 features that describe narrative choices such as plot, time, setting, characters and perspective. A classifier trained on the 257 features that don't depend on prose style told human stories from AI stories with 93.2% macro-F1. It attributed a story to one of the six sources with 68.4% macro-F1. Style features alone reached 85.8% on the human-or-AI task.

All figures below are human first, then AI, unless a row says otherwise. Scale features are means on a 1–5 scale. Ordinal features are means of an ordinal code.

## Non-fiction: what carries over

The paper studied fiction only. Everything in this section is an inference from its findings to reports, documentation, emails and essays. None of it has been tested.

| Check in SKILL.md | Paper features behind it | Human | AI | How well it carries over |
|---|---|---|---|---|
| G1. Spelling out the meaning | Thematic explicitness and moralizing | 3.28 | 3.94 | Directly. A closing "lesson" or "takeaway" is the non-fiction twin of a moralizing narrator. |
| | Narrator comments on the theme | 52% | 77% | Directly. Compare "This highlights the importance of..." laid over the content. |
| G2. Generic references | Explicit named reference to a work or author | 47% | 24% | Directly. The paper says AI "avoids naming real brands, places, or works". |
| | References as vague "implicit echoes" | 50% | 72% | Directly. Compare "studies show" and "experts note" with no name. |
| | Balanced mix of explicit and implicit references | 37% | 16% | Directly. |
| G3. Every loop closed | No subplots | 57% | 79% | Partly. The analogue is an argument with no tangent, dead end or caveat. Good documentation also avoids digression. |
| | Continuity of a single causal chain | 3.92 | 4.20 | Partly. The analogue is a linear argument without friction. |
| | Morally ambivalent protagonist | 59% | 38% | Partly. The analogue is a tradeoff presented without a verdict. |
| | Conflict resolved by internal understanding | 27% | 47% | Partly. The analogue is a tidy conclusion that resolves on a "key insight". |
| G4. The same skeleton | Convergence of AI stories across the corpus | see below | see below | Directly, with a limit: the paper measured it across a corpus, and a single document can only be checked against the outline its content would suggest. |
| G5. Epilogues and recaps | Epilogue or flash-forward endings (a Claude fingerprint) | no cross-model figure | | Loosely. The analogue is an appended "looking ahead" section. |
| | Extended denouements (reported for Gemini) | no cross-model figure | | Loosely. The analogue is a drawn-out conclusion that recaps everything. |

The paper also says, without a separate figure, that "humans are more comfortable with ambiguous endings" and that "human stories are messier, with time jumps and disjointed causal chains." G3 leans on both.

Some other features may carry over in part. Unprompted ethical framing in an essay resembles the paper's moral and philosophical weighting (3.26 against 3.68). A single-thesis essay with no digression resembles thematic unity (4.41 against 4.74), though unity is usually a virtue in a report. Human stories span more locations (1.34 against 1.08, ordinal), which may correspond to drawing examples from a wider range of cases. One model's even tone and flat escalation may correspond to prose with no peaks. Each of these is speculation.

Some features do not carry over. Direct reader address is human-leaning in fiction, but documentation says "you" as a matter of course. Non-linear time is human-leaning in fiction, but most non-fiction should run in order. Front-loaded context is reported as one model's habit, and it is good practice in a report. The features about bodies, senses, settings, dialogue and character introductions need a story to apply to.

## Fiction: what AI stories do more

These 20 features hold across all five models. They are ranked by the paper's importance score.

| Rank | Tell | Human | AI | Human-leaning alternative |
|---|---|---|---|---|
| 1 | Thematic explicitness and moralizing | 3.28 | 3.94 | Let the events carry the theme and leave the inference to the reader |
| 2 | Emotion conveyed through the body | 38% | 81% | Name the feeling at times. Plain labels such as "felt afraid" are human-leaning (29% against 8%) |
| 3 | Thematic unity: every thread serves one concern | 4.41 | 4.74 | Allow a scene or thread that serves something else |
| 4 | Smell among the dominant senses | 57% | 82% | Use smell when the scene calls for it |
| 5 | Central character introduced by external description | 30% | 52% | Introduce the character in dialogue or in action |
| 6 | Setting as a mirror of the character's mind | 3.58 | 4.07 | Let the weather and the room be indifferent |
| 7 | Continuity of a single main causal chain | 3.92 | 4.20 | Allow interruption, coincidence and events that don't follow from the last |
| 8 | Sensory density | 3.66 | 3.93 | Describe less and choose what to describe |
| 9 | Resolution driven by the protagonist's choice | 46% | 69% | Let outside events, other people or chance settle some endings |
| 10 | Narrator comments on the theme | 52% | 77% | Keep the narrator out of the lesson |
| 11 | Clear physical setting at the opening | 2.12 | 2.33 (ordinal) | Open on a voice or an event before the place |
| 12 | Dialogue used for philosophical debate | 34% | 59% | Let characters talk about what they want, and around it |
| 13 | Fine-grained physical space | 2.27 | 2.53 (ordinal) | Map the room only when the layout matters |
| 14 | No subplots | 57% | 79% | Add a second thread. Thematically parallel subplots are human-leaning (42% against 21%) |
| 15 | Moral or philosophical weighting | 3.26 | 3.68 | Let a story be about what happened |
| 16 | References as vague "implicit echoes" | 50% | 72% | Name the work, the author, the brand or the place |
| 17 | Environmental and ecological emphasis | 2.83 | 3.21 | Bring in the natural world when the story needs it |
| 18 | Conflict resolved by acceptance or understanding | 27% | 47% | Resolve through events, or leave the conflict open |
| 19 | Character build-up before the threat | 2.76 | 2.99 | Let the trouble start earlier |
| 20 | Depth of interior access | 3.67 | 3.93 | Stay outside a character's head at times |

Embodied emotion has the widest gap of any core feature, at 42 points. The paper's example is that AI "renders fear as a tightening chest, cold sweat, and dimming lamplight".

## Fiction: what human stories do more

These 13 features are the human-leaning side, ranked the same way. Each one is an alternative to a default above.

| Rank | Feature | Human | AI |
|---|---|---|---|
| 1 | Explicit named references to specific works or authors | 47% | 24% |
| 2 | Direct address to the reader | 0.28 | 0.07 (ordinal) |
| 3 | A balanced mix of explicit and implicit references | 37% | 16% |
| 4 | A surprise that forces the reader to reread what came before | 3.28 | 2.95 |
| 5 | More dialogue relative to narration | 2.95 | 2.70 |
| 6 | Breaking the fourth wall | 0.67 | 0.39 (ordinal) |
| 7 | Subplots that parallel the theme | 42% | 21% |
| 8 | Time jumps | 2.40 | 2.12 |
| 9 | More locations | 1.34 | 1.08 (ordinal) |
| 10 | Flashbacks and flash-forwards | 2.58 | 2.31 |
| 11 | A morally ambivalent protagonist | 59% | 38% |
| 12 | Plain emotion labels | 29% | 8% |
| 13 | Non-linear framing that delays a disclosure | 1.96 | 1.68 |

The paper's illustration of row 13: "a human mystery might open at the funeral and spiral backward through decades, while AI tells the same story from first clue to the grand reveal".

## Convergence

AI stories sit close together on these features. The mean distance between the human centroid and an AI centroid is 1.6 times the mean distance between two AI centroids (6.6 against 4.3). Even the closest human and AI pair is farther apart than the most distant AI pair (6.2 against 6.0).

Human stories are more spread out and more often unusual. 24.7% of human stories fall in the rarest tenth of the corpus, against 7.1% of AI stories. Within a prompt, the human story is the rarest of the six 57.8% of the time, where chance is 16.7%. The paper cautions that "all distributions overlap substantially".

No single dimension carries the signal. Removing any one costs at most 1.2 points. The authors read the AI profile as a bundle of traits that occur together: "more linear plots, tighter causal structure, more explicit thematic framing, and less diverse character and social structure often co-occur."

## Per-model quirks

These are fiction findings and they date quickly. They explain why a tell seen in one model's output may be absent from another's.

- Claude is the most distinctive of the five. Event intensity escalates less than in any other source. It favors epilogues and quiet endings, avoids dream sequences and has the most uniform narrative voice.
- GPT makes gossip and rumor salient (64% of stories against 44–55% for the other sources), frames stories as recollections from years later and leaves reconciliations ambiguous.
- Gemini has the tidiest endings, extended denouements and the bleakest settings (88% tagged bleak and oppressive).
- DeepSeek front-loads context that other sources hold back.
- Kimi has the fewest fingerprints and sits at the generic center of the AI group. It tends to open in the middle of the action.

Gemini, DeepSeek and Kimi are hard to tell apart on structure. Their per-class scores are 0.55–0.60 F1, against 0.77 for Claude and 0.89 for human stories.

## Surface editing

The authors ran a style-editing tool over 278 Gemini stories. It rewrites artifacts such as "cliché, redundant exposition, purple prose". The structure-based detector scored 93.9% F1 on the edited stories and 95.5% on the same stories before editing. Their reading is that removing clichés "does not alter the structural narrative choices (causal linearity, thematic explicitness, sensory over-description) that drive our classifier."

This is the reason SKILL.md puts the structural read before the sentence-level patterns. The test is narrow: one tool, one model's stories, and that same model doing the rewriting.

## Caveats

From the paper:

- It studied short fiction in English of about 5,000 words. It makes no claim about other genres.
- Style is still the stronger signal for detection. Classifiers that read the raw text reach 99.7% F1 or more, well above the 93.2% from structure. The authors offer structure as interpretable and harder to edit away.
- The distributions overlap. AI stories appear in every rarity tail, and the rarest 1% of the test set holds 42 human and 41 AI stories.
- Human stories are longer, and three of the models fell about 3,000 words short of the requested length. Results held on a length-matched subset, but the authors say this "alone does not establish perfect length invariance."
- The features were proposed and scored by LLMs. Human validation covered 12 stories and 240 items with two annotators. The feature set depends on the pipeline: without the intermediate story templates, only 6 of the top 20 features were the same.
- Topic shifts the scores somewhat, from 90.0 F1 for mystery to 96.2 for historical fiction.
- The human stories come from a corpus with copyright problems and are not released.

Inconsistencies in the paper, noted while preparing this summary:

- Direct reader address and fourth-wall breaking are given as ordinal means in the tables (0.28 against 0.07, and 0.67 against 0.39) but as percentages in the running text ("28% vs. 7%", "67% vs. 39%"). This file uses the table values.
- The abstract attributes external character description to Gemini. The tables list it as a feature of all five models.
- The paper says there are 75 fingerprint features, but the per-source counts add up to 90.
- Split sizes differ slightly between the main text and an appendix.

One further point comes from preparing this summary, and the authors do not make it. The prompts were derived from the human stories, so each human story is the original and each AI story is written from a short summary of it. That asymmetry could inflate some human-side features, named references among them.
