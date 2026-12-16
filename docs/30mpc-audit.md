# 30MPC compliance audit

December 16, 2026

Ian's team grades the mock call against 30MPC, so everything in this repo that claims to follow it was checked against the source: "The Ultimate 30MPC Cold Calling Framework" by Armand Farrokh, as pasted into the session, and its five images (the framework map, the two opener talk tracks, the problem proposition and the Miyagi cartoon).

## How it was run

Four auditors worked in parallel, each a separate Claude agent with read-only access. Each got the article text, a transcription of the images, and one target:

| Auditor | Target |
| --- | --- |
| 1 | The `call-script` skill: `SKILL.md` and its 30MPC and One Call Close reference files |
| 2 | Script version 1 and its Live call flow |
| 3 | Script version 2 and its Live call flow |
| 4 | The study materials: `site/cards.json`, `docs/brighthire-prep.md` and the page template |

They were asked for four things: quotations that differ from the article, steps out of order or with something inserted, claims attributed to 30MPC that the article does not make, and parts of the framework that were missing. Claude checked each finding against the article before changing anything. A fifth auditor then re-checked the corrected files, and its results are in the last section.

The source has limits. It is one article. The course it summarizes, "Cold Calls to President's Club", was not available, and neither was the audio behind the QR codes, so tone could not be checked. The article names the Gatekeeper Slideby, Double Tap Voicemails, Follow-Up Email Templates and the six Part III items on its map and says nothing more about them.

## Results

| Target | Result | What happened |
| --- | --- | --- |
| Skill, version 1.0.0 | Long quotations exact. Several rules wrong or unsupported. | Fixed. The skill is now version 1.1.0. |
| Script version 1 | Did not pass | Left as written, with an Audit row in its header |
| Script version 2 | Did not pass | Left as written, with an Audit row. Version 3 is the corrected script. |
| Flashcards and study guide | No step out of order. Several misquotes and gaps. | Fixed |

Every line the scripts tagged plain "verbatim" matched the article word for word. The failures were in what the scripts did around those lines.

## What was wrong

### The skill

The skill is where version 2's faults came from, so it was fixed first.

- It put One Call Close's discovery questions between the prospect's yes and the meeting ask. The article says that after the first yes "you can shoot your shot on booking the meeting". Discovery is now optional and comes after the ask is on the table.
- It applied "your name comes second" to both openers. That is true of Heard The Name. The Tailored Permission talk track has three steps and no name.
- It let a One Call Close line stand in for Miyagi's second step. The article defines that step by its incentive, "we're never gonna cold call you again", so every second move now carries it or says why it can't.
- It stated the either/or question as a 30MPC rule. The article shows it once, in its one example, and never states it.
- It allowed a number or a customer result in the opener's context line. The article's context is "something familiar to them".
- It had a 45-second check that the article does not contain. The article's time figures are 5 seconds, 30 seconds and "The First 60 Seconds".
- It misquoted four phrases, including "Is this a bad time?" for "Bad time?".
- It said 30MPC's phrasing "is tested". The article makes no such claim.
- The reference file left out parts of the article: the lower-status telemarketer line, the Advil and nonstick pan examples, why each opener works, and the reason behind each Miyagi step. It was rewritten from the source with exact quotations.

### Version 1

- After "yes, I've heard of you" the flow went on to the full pitch. The article: "If they say yes: You don't need to pitch."
- The third Miyagi move in the legal, hiring and notetaker answers argued product features. The article: "You still don't want to sell your product because that red alert defense mode goes right back up."
- The busy-prospect and email answers skipped the three moves, and the email answer asked for a meeting.
- The Live call flow had an ending called "Call back agreed". The article: "The moment you try to call them back, they'll never pick up again."
- It defined a "double tap" as two calls in a row. The article gives the name and no definition.
- It carried the same misquotes as the skill, and tagged one One Call Close line as 30MPC.

### Version 2

- The same yes-branch pitch, call back and email-answer faults as version 1.
- Opener 1 led with Zoom, a tool the prospect uses. The article's opener "leads with the context about how you work with people like them".
- Opener 2 had a name line inserted between its steps.
- The notetaker answer sold the product and pitched against Metaview in the third move.
- Two solution lines carried a customer number or a second claim. The article's formula is one sentence: "we do X so that the problem goes away".
- Some tags said "verbatim" on lines that had been changed.

### Flashcards and study guide

Nothing taught the steps in the wrong order. The faults were smaller: truncated or reworded quotations, the invented double-tap definition, "context then your name" stated for both openers, and the either/or question shown as the article's rule. The cards also covered the steps and left out the reasoning behind them.

## What changed

| File | Change |
| --- | --- |
| `.claude/skills/call-script/SKILL.md` | Version 1.1.0. Rules and checks corrected as listed above. Tags now distinguish verbatim, adapted and structure. |
| `.claude/skills/call-script/references/30mpc.md` | Rewritten from the article. Anything that is the skill's own reading is marked "Skill note". |
| `.claude/skills/call-script/references/one-call-close.md` | The mapping table no longer lets a One Call Close part replace a 30MPC step |
| `scripts/v3-30mpc-audit.md` and its flow | New. Version 2 with every confirmed fault fixed. Its last section lists each change beside the article's wording. |
| `scripts/v1-claude-by-hand.md`, `scripts/v2-call-script-skill.md` | An Audit row in the header. No wording changed. |
| `site/cards.json` | The 30MPC deck went from 12 cards to 40, with the reasoning, the map and the article's examples added. The objection deck is rebuilt from version 3's lines. |
| `docs/brighthire-prep.md` | The old copy of version 1 is removed and replaced by a pointer to `scripts/`. The practice drills and the recording checklist match version 3. |

## Left open

These are judgment calls the audit could not settle. Version 3 lists them too.

1. Talk time. Opener 2 followed by proposition A runs about 68 seconds at a normal speaking pace. The map calls this stretch "The First 60 Seconds", and the opener asks for 30. Dropping the scene row from proposition A brings it to about 60.
2. "Most of the heads of talent think it's ridiculous" is the article's frame with the title changed. No BrightHire source backs it as a fact about heads of talent.
3. "Just so no one calls you again" is a promise, and version 3 makes it in eight places. It is only honest if BrightHire has a do-not-call list. That is a question for Ian.
4. The meeting-ask wording comes from One Call Close, because the article gives none.
5. The gatekeeper, voicemail and email lines are written fresh. If Ian asks about the Slideby or the Double Tap, the honest answer is that you know the names from the map.

## Re-check

A fifth auditor checked the corrected files: version 3 and its flow, the two rewritten flashcard decks, the practice plan, and the skill. It tested every quoted string against the article by script. Every line tagged "verbatim" in version 3 matched. It found three places where version 3 still broke the article's order, and all three are fixed:

| Finding | Fix |
| --- | --- |
| The legal answer stated a product fact before the test drive | The facts are "only if they ask" rows. The answer goes from "Thanks, that helps" to the look. |
| A proposition switched to mid-call ended on its solution, with no Interest-Based CTA | The switch now says the scene, the solution and the ask |
| In proposition B a customer figure sat between the solution and the ask | Moved below the ask |

It also found smaller faults, fixed in the same pass:

- Five quotations had a capital letter added, a period placed inside the quote marks where the article has a colon, or two separate sentences joined inside one pair of marks.
- Four "adapted" tags did not say what had changed.
- The 30MPC reference said the article gives three time figures "and no others". The map also names "Hitting 40 Dials in 1 Hour".
- In the Live call flow, the Opener 1 button still said "Zoom", and a real no could only be recorded one step after the either/or question.
- A prospect who says they're busy during Opener 2 was sent to an answer that mentions interview feedback before they have heard the pitch. They now goes to answer 9.

The auditor raised four readings of the article that are this repo's and may not be the author's. They are now marked as such in the script and the skill.

1. "you can shoot your shot on booking the meeting" permits the meeting ask after a yes. The script treats it as the next move.
2. "The moment you try to call them back, they'll never pick up again" is the article's reason "Bad time?" is a junk opener. The script applies it to a prospect who is walking into a meeting.
3. "If they say yes: You don't need to pitch." The script skips the pitch when they can say what they heard, and give it when they can't.
4. Ending the call when the either/or question brings back a real no. The article has no branch for it.

The corrected files were not audited a third time. The page build confirms that every line in the Live call flow exists in the script, and the browser checks pass.
