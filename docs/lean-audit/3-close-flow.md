# Lean audit 3: the close, the non-call sections and the Live call flow

Scope: `scripts/v5-shahbaz-from-v4.md` lines 250 to 421, and `scripts/v5-shahbaz-from-v4.flow.json`. Nothing under `/home/user/hopelesswinter` was changed.

Line numbers are v5's. Word counts split on spaces and count a slot such as `[slot 1]` as one word.

The article stops at the first yes: "at which point you can shoot your shot on booking the meeting". So the test for every line below is whether the caller needs it to get from that yes to an accepted invite. The One Call Close Part numbers in the Source column were checked against the course file and all of them are right.

Three things drive most of the cuts:

1. The default path (meeting ask, then lock) says 104 words where 63 do the job. The two lines that go are spoken after the meeting is already booked.
2. The discovery detour is 265 words over seven screens, with seven stops for an answer. It can be 111 words over two screens, with four stops.
3. Two sections (Reserve lines, What the audit changed in version 3) are history and nothing in them is said on a call. To look up shrinks from 12 bullets to 9.

Where this report uses a Stage 2 sentence (voicemail, email) it uses the wording in `1-opener-pitch.md`, so the caller learns one version.

---

## Part 1: the script

### The direct meeting ask (lines 256 to 263)

| v5 line | Current (first 8 words) | Verdict | Replacement, exact words | Tag | Why |
|---|---|---|---|---|---|
| 260 | "Appreciate that. The easiest way is 30 minutes | KEEP | | **[30MPC]** instruction, **[OCC] Part 6** two slots, **[New]** wording | It already holds only what books a meeting: how long, with whom, what they see, two slots. It is also the answer to "what is it?" (see Stage 4). |
| 261 | *(wait for an answer)* | KEEP | | | |

Move the hesitation rows (302 to 308) up to sit under this ask. They belong to the default path, and today the caller has to read past two optional stages to find them.

### Stage 4: short discovery (lines 265 to 284)

| v5 line | Current (first 8 words) | Verdict | Replacement, exact words | Tag | Why |
|---|---|---|---|---|---|
| 271, 272, 273 (A, B, C) | "Thanks, Ian. Two or three quick questions, so | CUT on A, B and C | none | was **[OCC] Part 1** | Line 254 says "Never make them sit through questions to earn a meeting they have already agreed to." This line does that: "If I believe we can help, I'll suggest a time" puts the meeting back in doubt after the yes. 39 words. |
| 274 | *(wait for a yes)* | CUT | | | Goes with the frame. |
| 275, 276, 277 (A, B, C) | "Can you walk me through what's happening right | KEEP. Step text becomes "Current state. Skip it if they have already told you." | | **[OCC] Part 3**, step 1 | The detour now starts only when they begin describing how things work, so this question is often answered before it is asked. |
| 279 | "How's that impacting those 14 sales roles?" | KEEP | | **[OCC] Part 3**, step 2, trigger from the request | Seven words, and it uses the 14 roles the call opened on. |
| 281 | "If you could wave a magic wand and | CUT | none | was **[OCC] Part 3**, step 3 | The script already drops it "if they are short on time", and on a cold call they always are: "It's always a bad time for a busy prospect" (said of the "Bad time?" opener). It is also the stock question every rep asks: "Everything you do and say on a cold call must be different from the rest." |
| 282 | *(wait, and write down their words)* | CUT | | | Goes with the question. |

"What is it?" no longer leads here. Today a prospect who asks what it is gets "Two or three quick questions", which does not answer them. Treat "what is it?" as the yes and go to the meeting ask on line 260. That line tells them what they would see ("watch it run on a real interview"), which is the article's test drive: "You still don't want to sell your product."

### Stage 5: recap, ask and hesitation (lines 286 to 312)

| v5 line | Current (first 8 words) | Verdict | Replacement, exact words | Tag | Why |
|---|---|---|---|---|---|
| 290 | "So right now you're dealing with [their words | REWRITE | "So right now you're dealing with [their words for the problem], and it's costing you [their words for the cost]. That's the reason we're talking, would you agree?" | **[OCC] Part 4**, first line, the goal clause dropped | Question 3 is cut, so there is no third slot to fill. "That gap" needs a goal to be a gap from. 27 words become 20. |
| 292 | "Based on what you've told me, here's how | KEEP | | **[OCC] Part 5**, opening line | It names the account executive, which nothing else on the detour does once the frame is gone. |
| 293, 294, 295 (A, B, C) | "You'd watch one interview go from the recording | KEEP | | **[OCC] Part 5**, step 1, **[BH]** | The one line that says what the 30 minutes holds. |
| 296, 297, 298 (A, B, C) | "You said [their first problem], so [AE] will | CUT on A, B and C | none | was **[OCC] Part 5**, step 2 | It says the row above again with their words in front, seconds after the recap gave their words back. "You mentioned [their second point], so they'll cover that too" promises the account executive will cover something not yet known. 24 words. |
| 299 | "Given what we've covered, do you feel a | **[You]**. Recommend CUT. Shahbaz decides. | not rewritten | **[You]** | Plainly: it is bloat. They have said yes to the Interest-Based CTA and yes to the recap, and this asks for a third yes before the slot question, which is itself the commitment ask. The article goes from the first yes to the meeting. "A move like that" and "right next step for your needs" are the closer's phrases that could come from any rep. If he keeps it, line 301 stays as written. |
| 300 | *(wait for an answer)* | CUT with 299 | | | |
| 301 | "Perfect. Let's get it on the calendar now. | REWRITE (only if 299 is cut) | "Would [slot 1] work, or is [slot 2] better?" | **[OCC] Part 6**, yes branch, two slots | "Perfect" answers the yes that line 299 asked for. Without 299 the slot question follows the outcome row directly. 15 words become 7. |
| 302 | "I get it. Just so no one calls | KEEP | | **[New]** "I get it", **[30MPC]** adapted, **[OCC] Part 6** reasons | It is the first two Miyagi moves in one breath: agree, then the article's incentive and an either/or. |
| 303 | *(wait for an answer)* | KEEP | | | |
| 304 | "That's fair, and I can't prove it on | REWRITE | "That's fair, and I can't prove it on a cold call. You'd see it run on a real interview and judge it yourself. Open to taking a look?" | **[30MPC]** sell the test drive ("Open to taking a look" is the article's), **[New]** wording | "That's what the 30 minutes is for" and "on those terms" add nothing the next sentence doesn't say. 38 words become 28. |
| 305, 306, 307 (A, B, C) | "Makes sense. Nobody's asking for a decision or | CUT on A, B and C | none | was **[30MPC]** sell the test drive, **[BH]** pricing | Cost is not one of the two reasons line 302 offers. If they raise it anyway, answer 8 ("How much is it?") and answer 1 ("No budget") already cover it, and both are one tap away in the objection bar. "You'd leave with a real number" is also a promise the fact file does not back: "No prices are published." |
| 308 | "Understood. Look, you're probably not gonna buy this | KEEP | | **[New]** "Understood", **[30MPC]** adapted, budget clause removed | The third Miyagi move in the article's own words. |

### Stage 6: lock it (lines 314 to 324)

| v5 line | Current (first 8 words) | Verdict | Replacement, exact words | Tag | Why |
|---|---|---|---|---|---|
| 318 | "I'm sending the invite now, while we're on | REWRITE | "I'm sending the invite now. Is [Ian's email] the right address?" | **[OCC] Part 8** | "Now" already says "while we're on the phone". 15 words become 10. |
| 319 | *(send it, then wait)* | KEEP | | | |
| 320 | "It should be in your inbox. Can you | KEEP | | **[OCC] Part 8**, **[New]** wording | An accepted invite is the whole point of the stage. It protects the show rate, which the article's map names. |
| 321 | "Is there anyone who should be in the | CUT | none | was **[New]**, **[BH]** who gets called | The meeting is booked when this is asked. It lengthens the call and invites "let me check with my team first", which can undo the booking. |
| 322 | "Tomorrow I'll send you a short note with | CUT as a spoken line. The note still gets sent. | none | was **[OCC] Part 8** | On the default path they have told the caller nothing, so "what you told me today" is empty. Sending the note is the step. Announcing it is not. |
| 323 | "Thanks, Ian. [AE] will see you [day]." | KEEP | | **[OCC] Part 8** | Seven words to end on. |
| 324 | "No problem, let's not force it. What does | REWRITE | "No problem. What does work this week?" | **[OCC] Part 8**, not resolved and high intent, **[New]** wording | The last sentence is line 318 said early, and 318 comes next anyway. 21 words become 7. |

### Gatekeeper (lines 330 to 335)

| v5 line | Current (first 8 words) | Verdict | Replacement, exact words | Tag | Why |
|---|---|---|---|---|---|
| 334 | "Hi, I'm calling for Ian about the 14 | KEEP | | **[New]**, trigger from the request | Who, why, the caller's name and the ask in 21 words. Nothing to take out. |
| 335 | "No, it's a first call. It's about the | REWRITE. Stays an only-if-asked row. Cue: only if they ask whether Ian is expecting the call. | "No, it's a first call, and it'll take them two minutes." | **[New]** | "It's about the sales hiring" repeats what line 334 said seconds earlier. 16 words become 11. |

### Voicemail (lines 337 to 346)

| v5 line | Current (first 8 words) | Verdict | Replacement, exact words | Tag | Why |
|---|---|---|---|---|---|
| 343 | "Ian, I'm calling about the 14 sales roles | KEEP | | **[New]**, context first as in a 30MPC opener | |
| 344 | "Most of the heads of talent filling more | REWRITE | "Most of the heads of talent filling more than a dozen sales roles think it's ridiculous that they have to chase interviewers on Monday for scorecards from Thursday's onsite." | **[30MPC]** adapted frame ("most of the … think it's ridiculous that they have to" are the article's words), **[BH]** scene: feedback from memory | One sentence with the scene inside it, as in the article's example. It is the new Stage 2 problem sentence stopped before its last clause, so the caller learns one wording. 36 words become 29. |
| 345 | "We help talent teams like Toast get scorecards | CUT | none | was **[30MPC]** structure, **[BH]** Toast | This is the sentence Shahbaz called detached. The voicemail asks for nothing and exists to get the email opened, and the email states the solution. If the writer keeps a solution here, use the new Stage 2 sentence for A word for word: no customer, no number. |
| 346 | "No need to call me back. I'm sending | REWRITE | "No need to call me back. I'm emailing you now, subject line 14 open sales roles." | **[New]** | Three sentences become two. 21 words become 16. |

### Follow-up email (lines 348 to 372)

| v5 line | Current (first 8 words) | Verdict | Replacement, exact words | Tag | Why |
|---|---|---|---|---|---|
| 352 | Subject: 14 open sales roles | KEEP | | **[New]** | The voicemail names this subject line. |
| 356 | I left a voicemail about your 14 sales | KEEP | | **[New]** | Dropped when there was a conversation, as line 350 says. |
| 358 | The onsite was Thursday. On Monday the recruiter | KEEP | | **[30MPC]** structure, **[BH]** scene: feedback from memory | In writing, the fact file's scene reads well as two short sentences. |
| 360 | We help teams like Toast get scorecards back | REWRITE | We help other talent teams stop chasing scorecards by recording the interview and filling in the scorecard, so the interviewer just clicks submit. | **[30MPC]** adapted ("We help other … by …" are the article's words), **[BH]** Interview Intelligence | Same sentence as the call. The article's solution "names no customer and no number". 29 words become 23. |
| 360 | "…like Toast … in 18 hours on average" | HOLD BACK. Cue: only if they reply and ask who uses it. | "Toast gets scorecards back in 18 hours on average." | **[BH]** Toast | Same held row as Stage 2. It is the answer to a reply. |
| 362 | Open to learning more? | KEEP | | **[30MPC]** structure | |
| 367 to 372 | Source table for the email | KEEP. Update the tag on row 371. | | | The repo's rule is a tag on every scripted line. |

### Reserve lines (lines 374 to 380)

| v5 line | Current (first 8 words) | Verdict | Replacement, exact words | Tag | Why |
|---|---|---|---|---|---|
| 380 | "When is your schedule open for a real | **[You]**. Recommend CUT from the new version. Shahbaz decides. | not rewritten | **[You]** | No step of any call says it, so it is not script. Versions 4 and 5 keep the record. If he wants it back it can only go after the yes, in place of the two-slot ask, and an open "when" is harder to answer than a choice of two. "A real discovery" is the seller's word for the meeting. |
| 376 | Shahbaz wrote the line below and took it | CUT with the section | | prose | |

### What the audit changed in version 3 (lines 382 to 406)

| v5 line | Current (first 8 words) | Verdict | Replacement, exact words | Tag | Why |
|---|---|---|---|---|---|
| 384 | Four auditors checked version 2 against the 30MPC | CUT | none | prose | A changelog from version 2 to version 3. It is already in `scripts/v3-30mpc-audit.md`, version 4 and `docs/30mpc-audit.md`. |
| 386 to 398 | Table: Where, Version 2, Version 3, The article | CUT | none | prose | Same. Nothing in it is said or decided on a call. |
| 400 | A fifth auditor then re-checked this version. It | CUT | none | prose | Same. |
| 404 | **Talk time.** Opener 2 is 63 words. | CUT | none | prose | Every number in it is version 3's and is wrong once the pitch is cut. The new version needs its own count, in the header's Audit row. |
| 405 | **"Most of the heads of talent think it's | KEEP as one sentence, moved to the notes under Stage 2 | "Most of the heads of talent think it's ridiculous" is the article's frame and no BrightHire source backs it. If Ian asks how you know, say that is how 30MPC teaches the line. | prose | The one caveat the caller may be asked about in the mock call. |
| 406 | **"Just so no one calls you again."** The | CUT here. It is already line 420 in To look up. | none | prose | Duplicate. The count is also stale: 12 spoken rows carry the promise in version 5, not eight. |

### To look up (lines 408 to 421)

Reorder so the things that must be known before dialing come first.

| v5 line | Current (first 8 words) | Verdict | Replacement, exact words | Tag | Why |
|---|---|---|---|---|---|
| 417 | The account executive's name, two real open slots, | KEEP, move to first | The account executive's name, two real open slots and Ian's email address. | prose | These fill the slots in lines 260, 318 and 323. "Whether Shahbaz joins" changes no line as written. |
| 420 | Whether Shahbaz can keep "no one calls you | KEEP, move to second | Whether there is a do-not-call list that makes "no one calls you again" true. | prose | The script makes the promise 12 times. |
| 421 | How many applicants Ian's sales roles pull, and | KEEP, move to third | How many applicants the sales roles pull, and whether they are remote. It decides between A, B and C. | prose | It picks the call. |
| 410 | A named customer on Greenhouse, and confirmation that | REWRITE | Confirmation that Interview Intelligence fills Greenhouse scorecards, and a named customer on Greenhouse. | prose | The second sentence explains an opener that is not in the script. |
| 411, 412 | A customer result for Inbound. / A customer | REWRITE, two into one | A customer result for Inbound and one for fraud detection. | prose | Same gap twice. |
| 413, 414 | Which product produced Overjet's 9% / Which products | REWRITE, two into one | Which products produced OneTrust's 1,800 hours and Overjet's 9% rise in SDR hires. | prose | Opener 1 names OneTrust, so "what did you do for them?" is a fair question. |
| 415 | What "My Notes" is in the notetaker quotation. | KEEP | | prose | The held row in answer 3 adapts that quotation. |
| 416 | A source for the scene numbers "200 applicants, | KEEP if B keeps its numbers | | prose | |
| 418 | Whether the SOC 2 report and the bias | CUT | none | prose | No line depends on it. The legal answer hands the question to the account executive. |
| 419 | Any price range an SDR is allowed to | KEEP | | prose | It would change answer 8. |

### Word counts

Spoken words by the caller, v5 against the proposal.

| Path | Before | After |
|---|---|---|
| Default: meeting ask, slot picked, lock (260, 318 to 323) | 104 | 63 |
| Detour on A: discovery, recap, ask, lock (271 to 301, 318 to 323) | 265 | 111 |
| Detour on A if Shahbaz keeps line 299 (and so 301 as written) | 265 | 138 |
| Hesitation, "not convinced" (302, 304) | 62 | 52 |
| Neither slot works (324) | 21 | 7 |
| Gatekeeper, both rows | 37 | 32 |
| Voicemail | 96, about 38 seconds | 61, about 24 seconds |
| Email body with greeting and sign-off | 65 | 61 |

The detour also drops from seven stops where the caller waits for an answer (frame, three questions, recap, commitment ask, slots) to four (two questions, recap, slots).

### Prose to cut

| Line | What | Why |
|---|---|---|
| 252 | Shrink to: "After a yes, ask for the meeting. The article says only that you 'can shoot your shot on booking the meeting', so the words are One Call Close's." | Line 61 already says the same thing in Stage 2. Keep it once. |
| 254 | Shrink to: "Discovery is for a prospect who starts describing how things work today. Never make them answer questions to earn a meeting they have agreed to." | "A detour, not a toll" plus two more sentences say one rule. |
| 263 | Cut | The rows' own Step column says where each answer goes once the hesitation rows sit under the ask. |
| 267 | Shrink to: "Write down their exact words. The recap says them back." | The 80% figure is the course's rule for a whole sales call, not for two questions. |
| 284 | Shrink to: "Never ask a third question." | The rest describes rows that are labelled A, B and C already. |
| 310 | Keep | One line of routing. |
| 312 | Cut | It explains to an auditor why the course's line was changed. The Source column on row 302 already says it. |
| 328 | Shrink to: "The article names the Gatekeeper Slideby, Double Tap Voicemails and Follow-Up Email Templates on its map and says nothing more, so every line here is new. If Ian asks, say so and ask how the team runs them." | Five sentences for one caution. |
| 339 | Shrink to: "It points Ian to the email, asks for nothing and gives no number. About 24 seconds." | The word count is the auditor's working. |
| 350 | Cut the last sentence (the word counts) | Same. |
| 376 | Cut with the section | |
| 384, 400, 402 to 406 | Cut with the section, except the one sentence from 405 | History of version 3. |

### Risks

- **Discovery could be what the mock call is marked on.** An SDR interview may want to hear a qualifying question. The detour is kept, with both questions that give the recap something to say. What went is the permission frame, the magic wand and the second pitch. If Ian wants discovery on every call, the caller can step into it from the meeting ask.
- **The frame is the course's "agreed ending".** Cutting it loses that. The recap's "would you agree?" keeps a small yes before the slots. If the writer wants a frame anyway, it has to stop making the meeting conditional.
- **"What is it?" gets the meeting ask.** The article gives no words for this. If the writer wants a plain one-line answer first, the only sourced wording is the fact file's "What they sell" row. That would be a new row, so it is not written here.
- **Line 321 (who else should be in the room).** Cut as a risk to the booking. If the role is judged on bringing in a second buyer, it is the one line to put back, after the invite is accepted.
- **Voicemail without a solution sentence.** The listener hears the problem and where to look, and not what BrightHire does. The email carries it. The fallback is in the table.
- **Email without Toast.** An email is where a proof number costs least, because nobody is waiting on the line. It is cut to match the call. Putting it back as its own sentence after the solution is Shahbaz's call.
- **Cost at the hesitation.** With 305 to 307 gone, a cost reply goes to answer 8, which is longer. Kept because it is one answer to learn where there were two.
- **A repeat no cut fixes.** A prospect who came through an objection and then hesitates at the slots hears "Just so no one calls you again" and the whole "you're probably not gonna buy this thing now" line a second time. The caller should end that call and send the email, not say the look line twice.
- **The voicemail and the email are proposition A on all three calls.** Left as it is. Writing B and C versions would be new lines.

---

## Part 2: the Live call flow

86 steps today. Each call (A, B, C) can reach 60 of them. The principle used below: a step should end where the prospect speaks. A click between two things the caller says in one breath is a click wasted, and so is a step whose note or option only describes what is already on the screen.

### Steps to merge or remove

| Node ids | Change | Why |
|---|---|---|
| `pick-opener` | Remove. `dial` "Ian picks up" goes to `o2`. Add a `dial` option "Ian picks up, second attempt" to `o1`. `gatekeeper` "Puts you through" goes to `o2`. | A menu with no lines at the moment Ian says hello. The opener is chosen before dialing, as the call is. |
| `o2-yes` | Remove. Put its line first in `p-a`, `p-b-full` and `p-c-full` with the cue "First, if you have not said your name". `o2` "Yes, go ahead" goes to `p-a`. | One option that only leads on, and there is no pause between the name and "The reason I'm calling you is". It also gives the name to a prospect who arrives from `obj-no30-look`, who today never hears it. |
| `gatekeeper-2` | Remove. Its line becomes a held line in `gatekeeper`, cue "Only if they ask whether Ian is expecting the call". | A whole step for one conditional sentence. |
| `s4`, `s4-b`, `s4-c` (the frame) | Remove the frame line. Reuse each node as the one discovery step: question 1 for that call, then question 2. | The frame is cut from the script. |
| `s4-q1`, `s4-q1-b`, `s4-q1-c`, `s4-q2` | Fold into the discovery step above. | Each has one option, "They've answered". Two questions fit one screen. |
| `s4-q3` | Remove. | Question 3 is cut from the script. |
| `s5`, `s5-slots` | Fold into `s5-ask`, `s5-ask-b`, `s5-ask-c`: recap, bridge, outcome, slots. Options: they pick a slot, neither slot works, they hesitate. | `s5` has one real option. Its second, "They correct it: fix the recap and say it again", points back at itself and is an instruction, not a branch. `s5-slots` repeats `ask-direct`. |
| `s5-h-cost`, `s5-h-cost-b`, `s5-h-cost-c` | Remove. | The rows are cut from the script. "How much?" is in the objection bar. |
| `obj-email-unsent`, `obj-email-unsent-c`, `obj-email-look` | Remove, with the `obj-email` option that leads to them. | "The email has not gone out yet" is not something the prospect does. It is known before dialing, and it sits third under a line that is untrue in that case. Make it a pre-dial check in the `dial` note. This rests on Shahbaz keeping his answer 4. |
| `p-b`, `p-c`, `p-a-switch`, `p-b-inbound` | Keep the steps. Drop the scene line from each, and drop the option "What is it?, or they start describing how it works today". | They have just named the problem, so the scene tells it back to them. The discovery and recap steps always carry the wording of the call that was picked, so a detour from a switch shows the wrong questions. |
| `obj-budget-dig`, `obj-interest-dig` (+`-b`, `-c`), `obj-hiring-dig`, `obj-legal-dig` | If the dig questions survive the Stage 3 audit, put each one first in its "sell the look" step and remove the dig step. If they are cut, the steps go with them. | A third screen per objection for one question. "A real no" is offered on all three screens, and nobody answers "how long before the last scorecard is in?" with it. |
| `obj-notetaker-dig` (+`-b`, `-c`) | Keep as a step if the dig survives. | It also holds Shahbaz's statement, and the look step already has a held line. |
| `voicemail` to `end-voicemail`, `s6` to `end-booked` | Keep both pairs. | Each has one option, but the click comes after the call has ended, so it costs nothing on the phone. |
| `o1`, `o1-no`, `o1-yes`, `o1-ask`, `o1-bridge` | Keep. | Opener 1 is not used on the mock call, but it is in the script and behind one option at the dial. |

After these changes the flow has 70 steps, or 64 if the six dig steps fold in as well.

Route swaps that go: `s4-q1` and `s5-h-cost` on B and C, `obj-email-unsent` on C, and `obj-interest-dig` on both if the digs fold.

### Steps with too many options

Only `p-b-full` is over four. Five more sit at four, and three of those lose one for free.

| Node | Options now | Change | Options after |
|---|---|---|---|
| `p-b-full` | 5 | Drop "They bring up fake candidates". Change "Yes" to "Yes, or 'what is it?'". Change the second label to "They start describing how it works today". | 4: yes / they start describing / it's the pile of applications / their problem is late feedback |
| `p-a` | 4 | Same two label changes. Shorten the third to "Their problem is applicants or phone screens". | 4 |
| `p-c-full` | 4 | Same two label changes. | 4 |
| `ask-direct` | 4 | Drop "What is it?". The line already says what they would see. | 3: they pick a slot / neither slot works / they hesitate |
| `s5-hesitate` | 4 | Drop "They raise cost". | 3: not convinced / now isn't the time / a real no |
| `obj-email` | 4 | Drop "The email has not gone out yet". | 3: they name a time or say fine / they want to read it first / a real no |
| `dial` | 3 | Gains "Ian picks up, second attempt". | 4. It is the one screen read with nobody on the line. |
| `s4`, `s4-b`, `s4-c` | 2 | "Sure" and "They'd rather just book it" go with the frame. | 1: they've answered |

Why the C switch can go from the B call: the script says to use C "only if they bring up fake candidates themselves" and that "nothing in the research points to fraud". On the B call the Inbound switch already covers spam and fraud.

Two smaller fixes to what the options show:

- `obj-notetaker` lists the Metaview alternative before the main line, so the first thing on screen is a conditional. Put it last.
- `obj-legal-look` shows one line and five held lines. That is the heaviest screen in the flow. The Stage 3 audit should bring the held rows down to three.

### Notes

Twenty-six steps carry a note that only says to wait: "Ask, then stop talking." (13 steps), "Stop and wait. Then sell the look." (9) and "Stop and wait." (4). Every one of those steps ends in a question with the prospect's answers listed under it. A note on every screen stops being read, and then the few that matter are missed. Delete them. The merged `s5-ask` gets the note in the table.

| Node ids | Note now (words) | Replacement |
|---|---|---|
| `s4-q1`, `s4-q1-b`, `s4-q1-c` | Write down their words. On problem B, end the question … (33) | "Skip question 1 if they've already answered it. Write their words down." On the B and C calls the note tells the caller to change the ending to the one already on screen. |
| `p-b-inbound` | On a switch, skip the "reason I'm calling" sentence … (29) | "No customer result exists for Inbound. Don't quote one." |
| `p-b`, `p-c`, `p-a-switch` | On a switch, skip the "reason I'm calling" sentence … (18) | Delete. The step shows only the lines to say, so the note describes the screen. |
| `end-booked` | Tomorrow, send the short note with what they told you … (24) | "Tomorrow, send the short note. Copy their words from the box first." |
| `pick-opener` | Opener 2 while the careers page still shows the roles … (22) | Goes with the step. |
| `end-email` | Send it within the hour, on the problem they picked … (22) | "They already have the email. Do not promise a call back." See the note under "Wrong, not only long". |
| `end-open` | Send the follow-up email now, without its voicemail sentence … (22) | "Send the follow-up email without its voicemail sentence. No call back." |
| `o1-no`, `o1-bridge` | The next step opens "The reason I'm calling you is" … (20) | "Next step: start reading from the word "most"." |
| `s4`, `s4-b`, `s4-c` | Only if they asked what it is or started talking … (19) | Replaced by the discovery note in the first row. |
| `end-no` | Thank them, end the call and take them off the list … (19) | "Thank them, hang up, and take them off the list." |
| `end-voicemail` | Send the follow-up email now. Subject: 14 open sales roles … (18) | "Send the follow-up email now. It is in the Call script tab." |
| `s6` | Send the invite before you say the second line. The invite is the deposit. (14) | "Send the invite before you say the second line." |
| `obj-no30` | They have heard no pitch, so nothing here mentions scorecards … (14) | "They've heard no pitch yet. Don't mention scorecards." |
| `o1` | Stop and wait. It does not matter whether they have heard of you. (13) | "Wait. Either answer is fine." |
| `obj-email` | Only true if the email went out before you dialed. Stop and wait. (13) | "Say it only if the email went out before you dialed." |
| `ask-direct` | 30MPC: after the first yes, shoot your shot on booking the meeting. (12) | Delete. It is a citation. The caller cannot act on it mid-call. |
| `p-a`, `p-b-full`, `p-c-full` | Stop and wait. After a yes, ask for the meeting. (10) | "Stop and wait." The Yes button already previews the meeting ask. |
| `obj-meeting`, `obj-meeting-b`, `obj-meeting-c` | Ask, then stop talking. Do not offer a call back. (10) | "Do not offer a call back." |
| `voicemail` | About 38 seconds. It asks for nothing. (7) | "About 24 seconds. It asks for nothing." |
| `s5`, then the merged `s5-ask` | Fill the slots from the box below. (7) | "Slots come from the box. Wait for a yes after the recap." |
| `dial` | none | Add the one new note: "Before dialing: email sent, [AE]'s name, two slots, Ian's email." It replaces a mid-call option and three steps. |

Notes that are fine as they are: `o1-yes`, `o1-ask`, `o2`, `obj-legal-look`, `obj-meeting-look`.

### Titles

| Node ids | Title now | Replacement | Why |
|---|---|---|---|
| `s4`, `s4-b`, `s4-c` | Stage 4: the frame (optional detour) | Discovery: two questions | Stage numbers mean nothing mid-call, and the frame is gone. |
| `s4-q2` | Question 2: what it costs | Goes with the merge | Beside a "How much?" button it reads as BrightHire's price. |
| `s5-ask`, `s5-ask-b`, `s5-ask-c` | Stage 5: the meeting ask | Recap, then two slots | "The meeting ask" is also the title of `ask-direct`, so the map shows two steps with one name. |
| `ask-direct` | The meeting ask | Ask for the meeting: two slots | Says what to do. |
| `s6` | Stage 6: lock it | Send the invite now | "Lock it" is the script's label, not an action. |
| `s6-no-slot` | They want the meeting and no slot works | Neither slot works | Matches the button that leads to it. |
| `o1-ask` | They told you what they heard: go to the ask | They told you what they heard | A title is not the place for a direction. |
| `p-b` | Switch to B: top of funnel (Screen) | Switch to B: too few phone screens | The caller picks it by what the prospect just said. "(Screen)" reads as a screen, not a product. |
| `p-b-inbound` | Switch to the application pile (Inbound) | Switch to B: too many applications | Same. |
| `p-c` | Switch to C: the fake candidate (Fraud detection) | Switch to C: fake candidates | Same. |
| `end-email` | Email promised | Email only | On the path that survives, the email has already been sent. |

### Clicks from the dial to "Meeting booked" on the A call

Counting option buttons only, on a call spoken in order.

| Path | Before | After |
|---|---|---|
| Shortest: Ian picks up, yes to the 30 seconds, yes to the ask, picks a slot | 7: `dial`, `pick-opener`, `o2`, `o2-yes`, `p-a`, `ask-direct`, `s6`, `end-booked` | 5: `dial`, `o2`, `p-a`, `ask-direct`, `s6`, `end-booked` |
| The same, counting only clicks made while Ian is on the line | 6 | 4 |
| Through discovery | 12 (13 with question 3) | 6 |
| From tapping "Not interested" to booked | 6 | 5 if the digs fold in, 6 if not |

The B and C calls give the same numbers.

The objection bar makes a shorter path on paper (four clicks before and after: `dial`, the "Send an email" chip, "They name a time", "They pick a slot", "Invite accepted"), but no call opens with that objection.

### Wrong, not only long

These came up while counting. They are flow faults in v5, not length.

- **`obj-email-read` to `end-email`.** The caller has said "Already sent it to you", the prospect says "email only", and the end note says "Send it within the hour, on the problem they picked". No problem was picked and the email has gone. The replacement note and title above fix it.
- **Switches and the detour.** On the A call, switching to B and then entering discovery shows A's frame, A's Stage 5 lines and a 33-word note asking the caller to re-word question 1 in their head. Dropping the discovery option from the four switch steps removes the case.
- **`obj-no30-look` to `p-a`.** A prospect who said no to the 30 seconds and then asks "what is it?" gets the pitch from a caller who has not said their name. The cue line from `o2-yes` covers it.
- **`ask-direct` and `p-a`, "What is it?".** Both lead to "Two or three quick questions", which does not answer the question.
- **Line 406 of the script** says the promise is made in eight places. Version 5 has it in 12 spoken rows.
