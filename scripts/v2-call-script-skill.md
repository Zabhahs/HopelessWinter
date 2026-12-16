# Cold call script, version 2

| | |
|---|---|
| Version | v2 |
| Originator | call-script skill v1.0.0, run by a fresh Claude agent that had not seen v1 |
| Date | 2026-12-15 |
| Basis | Skill instructions plus its three reference files only |
| Status | Submitted for review |
| Audit | Did not pass the 30MPC audit of 2026-12-16. Its verbatim lines are exact, but it pitches after "yes, I've heard of you", puts discovery before the meeting ask, sells product in the notetaker answer and trades a busy prospect for a call back. Wording left as written. Version 3 is the corrected script, and docs/30mpc-audit.md has the findings. |

Shahbaz, a sales development rep at BrightHire, is calling Ian, Head of Talent at a 2,000-person software company that uses Greenhouse and runs interviews on Zoom. Their careers page lists 14 open sales roles. The call is for one thing, a 30-minute meeting with an account executive, and it pitches one problem.

Rows in italics are pauses. Square brackets inside a spoken line are slots to fill before dialing or from Ian's answers. The 14 open roles, Greenhouse and Zoom come from the request, so the source column says "from the request" where a line leans on them.

## Stage 1: the opener

Use Opener 2 while the careers page still shows the roles. It puts the trigger in the first sentence, and 30MPC requires the problem proposition to connect back to that context, which the default in Stage 2 does. Opener 1 is for a second attempt, or for the day the postings come down.

### Opener 1: Heard The Name Tossed Around

| What to say | Step | Source |
|---|---|---|
| "Hey Ian, your team runs interviews on Zoom, and we're the hiring company Zoom bought last year." | Lead with context | **[30MPC]** structure, **[BH]** Zoom context line |
| "It's Shahbaz from BrightHire…" | Then the name | **[30MPC]** verbatim, names changed |
| "Heard the name tossed around?" | Heard the name? | **[30MPC]** verbatim |
| *(wait for an answer)* | Pause | |
| "Ha! Guess I'm not as popular as I thought. Well, the reason for my call is…" | If no. Carry on into Stage 2 from the word "most". | **[30MPC]** verbatim |
| "Oh! Well, we'd normally be working with someone like you by now. I guess, what'd you hear?" | If yes. Don't pitch. | **[30MPC]** verbatim |
| *(wait, and let them finish)* | Pause | |
| "Good to know. Well, the reason for my call is…" | Bridge after the yes branch. Carry on into Stage 2 from the word "most". | **[New]**, closing phrase **[30MPC]** verbatim |

"Last year" is true until December 31, 2026. From January, say "at the end of 2025".

### Opener 2: Tailored Permission

| What to say | Step | Source |
|---|---|---|
| "Ian, I just finished reading your careers page, and you've got 14 sales roles open." | Lead with context | **[30MPC]** structure, trigger from the request |
| "It's Shahbaz from BrightHire." | Then the name | **[New]** placement. The 30MPC lines for this opener have no name, and the skill wants it second. |
| "I'm gonna be honest, this is a cold call, but it is a well-researched one." | Own the cold call | **[30MPC]** verbatim |
| "Can I get 30 seconds to tell you why those 14 roles prompted me to call you specifically, then you can tell me whether or not it makes sense for us to speak?" | Get permission to pitch | **[30MPC]** verbatim, trigger changed |
| *(wait for an answer)* | Pause | |
| "Appreciate it." | If yes. Go to Stage 2 and start at "The reason I'm calling you is". | **[New]** |
| No line of its own. | If no. Treat it as an objection. "Not interested" is answer 2 in Stage 3, "I'm busy" is answer 7. | **[New]** routing. 30MPC gives this opener no "no" branch. |

## Stage 2: the problem proposition

Three versions follow. Pick one before dialing and stay on it for the whole call.

The default for Ian is A, feedback written from memory. Fourteen open sales roles tell us one thing for certain: a lot of interview loops are running, most of them with sales managers as interviewers, and each one ends in a scorecard somebody has to chase. The careers page says nothing about how many people applied, so B rests on a guess about volume. Nothing in the research points to fraud, so C would arrive with no context behind it. The proof also fits best on A, because the fact file files Toast under large tech with late feedback.

Switch to B if Ian says their problem is the number of applicants or the phone screens. Use C only if they bring up fake candidates themselves.

### A. Feedback from memory (Interview Intelligence), the default

| What to say | Step | Source |
|---|---|---|
| "The reason I'm calling you is most of the heads of talent filling more than a dozen sales roles think it's ridiculous that they have to chase interviewers for feedback." | Triggering problem | **[30MPC]** verbatim frame, **[BH]** "Never chase down interviewer feedback", trigger from the request |
| "The onsite was Thursday. On Monday the recruiter's still chasing scorecards, and what shows up is three lines written from memory." | Triggering problem, the scene | **[BH]** scene: feedback from memory |
| "We help talent teams like Toast get scorecards back in 18 hours on average, by recording the interview and filling in the scorecard so the interviewer just clicks submit." | One-sentence solution | **[30MPC]** structure, **[BH]** Toast, Interview Intelligence |
| "And I'm wondering if you might be open to learning more when I'm not completely calling you out of the blue?" | Interest-based ask | **[30MPC]** verbatim |
| *(wait for an answer)* | Pause | |

### B. Top of funnel (Screen)

| What to say | Step | Source |
|---|---|---|
| "The reason I'm calling you is most of the heads of talent filling more than a dozen sales roles think it's ridiculous that they have to pass on people they never spoke to." | Triggering problem | **[30MPC]** verbatim frame, trigger from the request |
| "A recruiter can phone-screen about ten people a week for each role. Everyone else who applied never gets a conversation." | Triggering problem, the scene | **[BH]** scene: screen bottleneck |
| "We helped Included Health run over 600 first screens in three months, with an AI interviewer that works at any hour and asks the questions the recruiter approved." | One-sentence solution | **[30MPC]** structure, **[BH]** Included Health, Screen |
| "And I'm wondering if you might be open to learning more when I'm not completely calling you out of the blue?" | Interest-based ask | **[30MPC]** verbatim |
| *(wait for an answer)* | Pause | |

If Ian's problem turns out to be the pile of applications and not the screens, swap in these two rows and keep the same ask. Inbound runs on Greenhouse. The fact file has no customer result for it, so the solution line carries none.

| What to say | Step | Source |
|---|---|---|
| "A req that used to pull 200 applicants pulls over 500. Half the resumes read the same, and the recruiter reviews the first hundred." | Triggering problem, the scene (Inbound swap) | **[BH]** scene: application flood |
| "We score every application against a rubric your team approves and flag the spam, so the recruiter picks from all of them and still decides who moves on." | One-sentence solution (Inbound swap) | **[30MPC]** structure, **[BH]** Inbound |

### C. The fake candidate (Fraud detection)

| What to say | Step | Source |
|---|---|---|
| "The reason I'm calling you is most of the heads of talent hiring over video think it's ridiculous that they have to wonder whether the candidate is real." | Triggering problem | **[30MPC]** verbatim frame |
| "The candidate pauses before every answer while something off-screen feeds the lines. Or a different person shows up on day one." | Triggering problem, the scene | **[BH]** scene: the fake candidate |
| "We flag fake applications, impersonation and deepfakes at every stage, and a person on your team reviews each flag, so you see it before the offer and not on day one." | One-sentence solution | **[30MPC]** structure, **[BH]** Fraud detection |
| "And I'm wondering if you might be open to learning more when I'm not completely calling you out of the blue?" | Interest-based ask | **[30MPC]** verbatim |
| *(wait for an answer)* | Pause | |
| "Since you're on Zoom, you'd get the identity, device and deepfake checks. Those only run on Zoom." | Only if they ask how it works | **[BH]** Fraud detection, Zoom-only signals |

The fact file has no customer result for fraud, so C names none. If a number is wanted, the only usable one is "Gartner projects that one in four candidate profiles will be fake by 2028", and it has to keep the word "projects".

## Stage 3: objections

Jump here from anywhere in the call. Each answer makes the three Miyagi moves in order: agree, ask a question with two plausible answers, sell a look.

A yes to the look counts as interest. Go to the frame in Stage 4 if they have a few minutes, or straight to the two time slots in Stage 5 if they are rushed. If the either/or question brings back a real no, thank them, end the call and take them off the list. Five of these answers promise that no one will call again, and the promise has to be kept.

### 1. "We have no budget."

| What to say | Step | Source |
|---|---|---|
| "I hear ya. Nowadays, it's hard enough to keep your budget, let alone add something new." | Agree | **[30MPC]** verbatim |
| "Just so no one calls you again, is it that you're out of budget for this fiscal year or you get put through the wringer every time you try to buy something?" | Incentivize conversation | **[30MPC]** verbatim |
| *(wait for an answer)* | Pause | |
| "Hey, thanks for opening up. Look, you're probably not gonna buy this thing now. But if budget ever frees up, the people that get it at least have a directional sense of what they'd want. Open to taking a look, so you at least know what's out there?" | Sell the test drive | **[30MPC]** verbatim |

### 2. "Not interested."

| What to say | Step | Source |
|---|---|---|
| "I hear ya. I called out of the blue, so there's no reason you would be." | Agree | **[30MPC]** structure, "I hear ya" verbatim |
| "Just so no one calls you again, is it that scorecards already come back on time, or is it that this isn't a priority with 14 roles to fill?" | Incentivize conversation | **[30MPC]** verbatim frame, trigger from the request |
| *(wait for an answer)* | Pause | |
| "Hey, thanks for opening up. Look, you're probably not gonna buy this thing now. But if feedback ever turns into a priority, the people that get it at least have a directional sense of what they'd want. Open to taking a look, so you at least know what's out there?" | Sell the test drive | **[30MPC]** verbatim, problem changed |

### 3. "We already have a notetaker."

| What to say | Step | Source |
|---|---|---|
| "Makes sense. If the notes are already getting taken, why add another tool." | Agree | **[30MPC]** structure, **[New]** wording |
| "Just so no one calls you again, is it that those notes already land in the scorecard, or is it that interviewers get a transcript and still write the scorecard themselves?" | Incentivize conversation | **[30MPC]** verbatim frame, **[BH]** notetaker facts |
| *(wait for an answer)* | Pause | |
| "Hey, thanks for opening up. Look, you're probably not gonna buy this thing now. A notetaker captures what was said in the meeting. We capture what the candidate said about the things you're assessing them on, and that fills in the scorecard. Open to taking a look at the two side by side, so you at least know what's out there?" | Sell the test drive | **[30MPC]** verbatim frame, **[BH]** notetaker quotation, adapted |
| "Fair. They do sourcing and outreach, and we don't. Where we go further is the live guide for the interviewer and the fraud signals." | Only if they name Metaview. Say it before the test drive. | **[BH]** Metaview comparison |

### 4. "Just send me an email."

| What to say | Step | Source |
|---|---|---|
| "Sure, happy to." | Agree | **[30MPC]** structure, **[New]** wording |
| "Just so I don't send you a brochure, is it the late scorecards you'd want to read about, or more the top of the funnel, the applications and phone screens?" | Incentivize conversation | **[30MPC]** structure, **[New]** wording |
| *(wait for an answer)* | Pause | |
| "Got it, thanks. It'll be in your inbox within the hour. Look, you're probably not gonna buy this thing off an email. Open to holding 30 minutes for a look as well, and if the email doesn't earn it, you cancel?" | Sell the test drive | **[30MPC]** structure and "Look, you're probably not gonna buy this thing" verbatim, **[New]** for the rest |

### 5. "We're barely hiring right now."

| What to say | Step | Source |
|---|---|---|
| "I hear ya. If there aren't many interviews, there's not much to fix." | Agree | **[30MPC]** structure, "I hear ya" verbatim |
| "Just so no one calls you again, is it that the sales roles on your careers page are old postings, or is it that sales is the one team still hiring?" | Incentivize conversation | **[30MPC]** verbatim frame, trigger from the request |
| *(wait for an answer)* | Pause | |
| "Hey, thanks for opening up. Look, you're probably not gonna buy this thing now. But if hiring ever picks back up, the people that get it at least have a directional sense of what they'd want. And most customers are set up in less than a day, so there's no need to start early. Open to taking a look, so you at least know what's out there?" | Sell the test drive | **[30MPC]** verbatim, problem changed, **[BH]** setup time |

If they say sales is still hiring, skip the test drive line and go to the frame in Stage 4.

### 6. "AI in hiring makes legal nervous."

| What to say | Step | Source |
|---|---|---|
| "They should be. I'd be nervous too if software were deciding who gets hired." | Agree | **[30MPC]** structure, **[New]** wording |
| "Just so no one calls you again, is it that they worry about AI making the call on a candidate, or about candidates being recorded and where that data goes?" | Incentivize conversation | **[30MPC]** verbatim frame, **[New]** for the two reasons |
| *(wait for an answer)* | Pause | |
| "Thanks, that helps. Nothing is auto-rejected on an AI score. A person on your team makes every call, and an outside firm audits it for bias every year." | If it's the decision | **[BH]** legal and AI facts |
| "Thanks, that helps. Candidates are told up front and they can opt out. And your data never trains third-party models." | If it's the recording or the data | **[BH]** legal and AI facts |
| "Look, I'm not gonna settle legal's questions on a cold call. Open to taking a look with [AE], so legal has something concrete to react to?" | Sell the test drive | **[30MPC]** structure, **[New]** wording |
| "SOC 2 Type II, and we're covered on GDPR and CCPA." | Only if they ask about security or privacy | **[BH]** legal and AI facts |

### 7. "I'm walking into a meeting."

| What to say | Step | Source |
|---|---|---|
| "Go, I won't make you late." | Agree | **[30MPC]** structure, **[New]** wording |
| "Quick one before you do: is later today better for a two-minute call back, or tomorrow morning?" | Incentivize conversation | **[30MPC]** structure, **[New]** wording |
| *(wait for an answer)* | Pause | |
| "Done, I'll call you then. It's about the 14 sales roles on your careers page. All I'm after is whether a look makes sense, and if it doesn't, you tell me and that's that." | Sell the test drive | **[30MPC]** structure, **[New]** wording, trigger from the request |

Send the follow-up email as soon as they hang up, so the name is familiar on the call back.

### 8. "How much is it?"

| What to say | Step | Source |
|---|---|---|
| "Fair question. I'd want a number before I gave up 30 minutes too." | Agree | **[30MPC]** structure, **[New]** wording |
| "I'm gonna be honest, I don't have one to quote you. The interview piece is priced by company size, and the screening pieces by volume." | Answer what can be answered | **[BH]** pricing, "I'm gonna be honest" **[30MPC]** verbatim |
| "Just so I point you the right way, is it that you need a ballpark to see if it's even in range, or is there a budget cycle you'd be timing it against?" | Incentivize conversation | **[30MPC]** structure, **[New]** wording |
| *(wait for an answer)* | Pause | |
| "Thanks, that helps. Look, you're probably not gonna buy this thing now. [AE] can put a real number on it for a company your size, and there's no extra fee for setup or training. Open to taking a look, so you at least know what's out there and what it costs?" | Sell the test drive | **[30MPC]** verbatim frame, **[BH]** pricing and setup |

## Stages 4 to 6: qualify, ask and lock

Ian has said yes to the interest-based ask, or yes to a look. From here they should be talking about 80% of the time. Write down their exact words, because Stage 5 repeats them back to them.

### Stage 4: short discovery

| What to say | Step | Source |
|---|---|---|
| "Thanks, Ian. Two or three quick questions, so I get clear on how feedback works today. If I believe we can help, I'll suggest a time with an account executive. If not, that's fine too. Does that sound fair?" | Frame with an agreed ending | **[OCC] Part 1**, set context and decision expectation, 15-second version |
| *(wait for a yes)* | Pause | |
| "Can you walk me through what's happening right now with scorecards after a sales interview?" | Current state | **[OCC] Part 3**, step 1 |
| *(wait, and write down their words)* | Pause | |
| "How's that impacting those 14 sales roles?" | Problem and consequence | **[OCC] Part 3**, step 2, trigger from the request |
| *(wait, and write down their words)* | Pause | |
| "If you could wave a magic wand and fix this perfectly, what would that look like?" | Future vision | **[OCC] Part 3**, step 3 |
| *(wait, and write down their words)* | Pause | |

If they are short on time, drop the third question. Never ask a fourth. On proposition B, the first question ends "with applicants before the first phone screen". On C, it ends "when an interviewer suspects a candidate isn't who they say they are".

### Stage 5: recap and ask

| What to say | Step | Source |
|---|---|---|
| "So right now you're dealing with [their words for the problem], it's costing you [their words for the cost], and your goal is to [their words for the fix]. That gap is the reason we're talking, would you agree?" | Recap in their words | **[OCC] Part 4**, first line |
| *(wait for a yes)* | Pause | |
| "Based on what you've told me, here's how I'd use 30 minutes with [AE], one of our account executives." | Bridge to the meeting | **[OCC] Part 5**, opening line |
| "You'd watch one interview go from the recording to a filled-in scorecard." | The outcome of the meeting in one line | **[OCC] Part 5**, step 1, **[BH]** Interview Intelligence |
| "You said [their first problem], so [AE] will show you how the scorecard gets written without the chasing. You mentioned [their second point], so they'll cover that too." | Tie the agenda to their words | **[OCC] Part 5**, step 2 |
| "Given what we've covered, do you feel a look like that is the right next step for you?" | Commitment ask | **[OCC] Part 6** |
| *(wait for an answer)* | Pause | |
| "Perfect. Let's get it on the calendar now. Would [slot 1] work, or is [slot 2] better?" | If yes. Two time slots. | **[OCC] Part 6**, yes branch, two slots in place of card or ACH |
| "I get it. Usually when people pause here, it's one of three things, they're not fully convinced it will work, they're concerned about the investment, or they're not ready to make the change right now. Which is it for you?" | If they hesitate | **[OCC] Part 6**, hesitation line as written |
| *(wait for an answer)* | Pause | |
| "That's fair, and I can't prove it on a cold call. That's what the 30 minutes is for. You'd see it run on a real interview and judge it yourself. Open to taking a look on those terms?" | They aren't convinced it will work | **[30MPC]** sell the test drive, **[New]** wording |
| "Makes sense. Nobody's asking for a decision or a dollar. It's 30 minutes, and you'd leave with a real number for a company your size. Open to taking a look, so you at least know what it costs?" | They are worried about the investment | **[30MPC]** sell the test drive, **[BH]** pricing by company size |
| "Understood. Look, you're probably not gonna buy this thing now. But the people that get it at least have a directional sense of what they'd want. Open to taking a look, so you at least know what's out there?" | They aren't ready right now | **[30MPC]** verbatim, budget clause removed |

After any of the last three, a yes goes back to the two time slots.

### Stage 6: lock it

| What to say | Step | Source |
|---|---|---|
| "I'm sending the invite now, while we're on the phone. Is [Ian's email] the right address?" | Send the invite on the call. The invite is the deposit. | **[OCC] Part 8** |
| *(send it, then wait)* | Pause | |
| "It should be in your inbox. Can you accept it while I've got you?" | Confirm it landed | **[OCC] Part 8**, **[New]** wording |
| "Is there anyone who should be in the room with you, like whoever runs recruiting operations?" | Add the second buyer | **[New]**, **[BH]** who gets called |
| "Tomorrow I'll send you a short note with what you told me today, so [AE] walks in already knowing it." | Follow-up inside 48 hours | **[OCC] Part 8** |
| "Thanks, Ian. [AE] will see you [day]." | Close clean | **[OCC] Part 8** |
| "No problem, let's not force it. Can I call you [a day inside the next 48 hours] once you've looked at your calendar?" | If they want the meeting and no slot works | **[OCC] Part 8**, not resolved and high intent |

## Gatekeeper, voicemail and email

30MPC names the Gatekeeper Slideby and Double Tap Voicemails on its map and gives no script for either, so the gatekeeper lines and the voicemail's opening and closing are written fresh.

### Gatekeeper

| What to say | Step | Source |
|---|---|---|
| "Hi, I'm calling for Ian about the 14 sales roles on your careers page. It's Shahbaz from BrightHire. Are they free?" | Context, then the name, then the ask | **[New]**, trigger from the request |
| "No, it's a first call. It's about the sales hiring, and it'll take them two minutes." | If asked whether they're expecting the call | **[New]** |

### Voicemail

The voicemail is proposition A without its ask. It points Ian to the email and asks for nothing, so it gives no number to call back. It runs 96 words, about 38 seconds.

| What to say | Step | Source |
|---|---|---|
| "Ian, I'm calling about the 14 sales roles on your careers page. It's Shahbaz from BrightHire." | Context, then the name | **[30MPC]** opener structure, trigger from the request |
| "Most of the heads of talent filling more than a dozen sales roles think it's ridiculous that they have to chase interviewers for feedback. The onsite was Thursday, and on Monday the recruiter's still chasing scorecards." | Triggering problem | **[30MPC]** verbatim frame, **[BH]** scene: feedback from memory |
| "We help talent teams like Toast get scorecards back in 18 hours on average, by recording the interview and filling in the scorecard." | One-sentence solution | **[30MPC]** structure, **[BH]** Toast |
| "No need to call me back. I'm sending you an email right now. The subject line is 14 open sales roles." | Point to the email | **[New]** |

### Follow-up email

Send it right after the voicemail. The body is 65 words with the greeting and the sign-off, and 69 with the subject line.

> Subject: 14 open sales roles
>
> Ian,
>
> I left a voicemail about your 14 sales roles.
>
> The onsite was Thursday. On Monday the recruiter is still chasing interviewers for scorecards, and what arrives is three lines from memory.
>
> We help teams like Toast get scorecards back in 18 hours on average, by recording the interview and filling in the scorecard so the interviewer clicks submit.
>
> Open to learning more?
>
> Shahbaz
> BrightHire

| Sentence | Step | Source |
|---|---|---|
| "I left a voicemail about your 14 sales roles." | Context | **[30MPC]** opener structure, trigger from the request |
| "The onsite was Thursday" to "from memory." | Triggering problem | **[30MPC]** structure, **[BH]** scene: feedback from memory |
| "We help teams like Toast" to "clicks submit." | One-sentence solution | **[30MPC]** structure, **[BH]** Toast, Interview Intelligence |
| "Open to learning more?" | Interest-based ask | **[30MPC]** structure |

## Skill check results

Talk time is counted at 150 words per minute.

| Check | Result | What was found and fixed |
|---|---|---|
| 1. First sentence mentions the prospect | Pass | Opener 1 uses the fact file's Zoom line, which starts with their team. The file's customer line, "We work with the talent teams at Toast and OneTrust", was rejected while drafting because it says nothing about Ian. Opener 2, the gatekeeper line, the voicemail and the email all start with their careers page. |
| 2. A stranger could picture the problem | Pass | Each proposition has a scene row with people, a time and a thing going wrong: Thursday's onsite and Monday's chasing, ten phone screens a week, the candidate pausing before every answer. The feeling comes from 30MPC's "think it's ridiculous". |
| 3. Every objection answer agrees first | Pass | All eight open with an agreement, and so does the hesitation line ("I get it"). The price answer says "Fair question" before it gives any pricing facts. |
| 4. Every number and customer is in the fact file, with its caution | Pass, with three wordings corrected while drafting | "Under a day" became "18 hours on average", because the Toast figure is an average. "Anybody else's models" became "third-party models". "Your Greenhouse scorecard" became "the scorecard", because the file never says Interview Intelligence writes to Greenhouse. The setup line keeps "most customers". The 14 roles, Greenhouse and Zoom come from the request. One claim has no source anywhere: "most of the heads of talent think it's ridiculous" is 30MPC's frame, and the fact file cannot back it. |
| 5. Every line has a tag, and every [OCC] line follows the override table | Pass after one fix | Every spoken row has a tag, and pause rows have none. The Stage 4 frame came out at 43 words, about 17 seconds, against the override table's 15-second version, and was cut to 39 words. From One Call Close: Part 1's rapport opener is not used. Part 2 is not used, and its only trace is proof placed in context and solution lines. Part 3 gives three questions, one per step. Part 4 gives the first line only. Part 5 gives steps 1 and 2 and no future pacing. Part 6 gives the yes branch with two slots and the hesitation line as written. Part 7 is not used. Part 8 is used. |
| 6. Talk time before the first question is under 45 seconds | Pass on two readings, fail on a third | Opener 1 reaches "Heard the name tossed around?" after 21 words, about 8 seconds. Opener 2 reaches its permission question after 34 words, about 14 seconds. The longest stretch the caller talks without a reply runs from "Ha! Guess I'm not as popular" through proposition A and its ask: 111 words, about 44 seconds. After Opener 2 the same stretch is 103 words, about 41 seconds. Counted another way the check fails: every word from hello through the interest-based ask is 137 words (55 seconds) on Opener 1 and 170 words (68 seconds) on Opener 2. That cannot be brought under 45 seconds without cutting 30MPC's verbatim lines, so it is left as is and raised below. |
| Written outreach rule: email under 70 words | Pass after a fix | The email first counted 70 words with its greeting and sign-off. It was trimmed to 65, or 69 with the subject line. |

## To look up and skill feedback

### To look up

- A named customer on Greenhouse, and confirmation that Interview Intelligence fills Greenhouse scorecards. The fact file names a Workday customer and an Ashby customer and nobody on Greenhouse, so the "same ATS" opener could not be used for Ian.
- A customer result for Inbound. The file's only number is "up to 80%", and it does not say 80% of what.
- A customer result for fraud detection.
- Which product produced Overjet's 9% month-over-month rise in SDR hires. It is the one sales-hiring result in the file and would suit this call, but it can't be attached to a solution line without knowing.
- Which products produced OneTrust's 1,800 hours.
- What "My Notes" is in the notetaker quotation. If it is Zoom's own notes feature, that matters for a Zoom customer like Ian.
- A source for the scene numbers "200 applicants, now over 500" and "ten phone screens a week per role".
- The account executive's name, two real open slots, Ian's email address, and whether Shahbaz joins the meeting.
- Whether the SOC 2 report and the bias audit can be sent to a prospect's legal team before a contract.
- Any price range an SDR is allowed to say out loud.
- Whether Shahbaz can keep "no one calls you again", meaning whether there is a do-not-call list that other reps respect.
- How many applicants Ian's sales roles pull, and whether the roles are remote. The first decides between A and B, and the second makes C more or less relevant.

### Skill feedback

1. Check 6 doesn't say what "the first question" is. Both 30MPC openers ask a question within 15 seconds, so read literally the check can't fail. Read as "everything up to the interest-based ask", it can't pass: the Tailored Permission opener is 67 words on its own once the name is added. The check needs a definition, such as "the problem proposition runs under 30 seconds" or "no caller stretch over 45 seconds without a question".
2. The Tailored Permission opener asks for "30 seconds". 30MPC's own example proposition is 87 words, about 35 seconds at 150 words per minute. Proposition A is 101 words, about 40 seconds. The skill should set a word budget for the proposition, or say that "30 seconds" is a figure of speech.
3. The Tailored Permission lines in the reference never say who is calling. The skill's rule is "the caller's name comes second", so a name line had to be inserted between two verbatim lines.
4. The reference gives yes and no branches for Heard The Name only. Tailored Permission has no "no" branch, and the Heard The Name "yes" branch ends on "what'd you hear?" with no line to get from their answer to the proposition.
5. The written outreach section contradicts itself on voicemail. The body is "triggering problem, one-sentence solution, interest-based ask", and then "a voicemail points to the email and asks for nothing". The voicemail here drops the ask.
6. Three rules pull against each other on the solution line: one sentence, name a customer and a number, and "short sentences, one breath each". The solution lines here run 28 to 31 words, and 30MPC's example runs 26. The skill should say which rule gives way, or allow the proof as a second sentence.
7. The verbatim frame "most of the [title] think it's ridiculous that they have to…" is a claim about what most peers think, and the skill also says never to invent a statistic. Either the skill should say the frame is exempt, or the fact file should carry a sourced line to stand behind it.
8. "Just so no one calls you again" is a promise the caller may not be able to keep, and the skill says nothing about what happens when the either/or question gets a real no. It also doesn't fit three of the eight objections here (send an email, walking into a meeting, how much is it), so a different incentive had to be written for those.
9. The override table says to use the hesitation line "as written", and it offers three reasons. The skill's rule for the second move is "a question with two plausible answers". The line also talks about "the investment" and "the change", which fits a purchase and sounds odd when the ask is a 30-minute meeting. Its comma-joined middle is also hard to say in one breath.
10. The override table for Part 4 skips "how important is it to change today" and is silent on the line before it, "Why make the change now instead of waiting 6 months?". It was left out.
11. The interest-based ask ends "when I'm not completely calling you out of the blue", which asks for a later conversation. Stage 4 then starts asking questions on the same call. The frame line covers the join, but the skill should say so, and should say whether Stage 4 can be skipped when the prospect offers a time straight away.
12. The skill doesn't say where to go after a yes to a test drive: into Stage 4, or straight to the two slots. This script lets the caller choose by how rushed they sound.
13. There is no tag for facts about the prospect that come from the caller's research, such as the 14 roles or Greenhouse. This script writes "from the request" beside the tag.
14. The fact file's customer context line, "We work with the talent teams at Toast and OneTrust", breaks two skill rules. It puts two customer names in one sentence, and as a first sentence it doesn't mention the prospect.
15. The skill says every fact in a company file carries its source URL. The BrightHire file has none, so no caution could be checked beyond what the file itself states.
16. The skill gives no way to choose the problem from the trigger. The fact file's "fits" column matches proof to company type and says nothing about which trigger suggests which problem. The default here was reasoned from what 14 open roles does and doesn't show.
17. The fact file's Zoom context line says "last year". That is true for 16 more days.
18. Check 5 says "every line has a tag" and doesn't say whether pause rows and routing rows count. They are untagged here.
19. The rule that the prospect talks 80% of the time after showing interest is not in the check list, so nothing tests Stages 4 to 6 for length.
20. The skill says to run the humanizer over emails "with the scripted lines protected as quotations". An email built from the problem proposition is nothing but scripted lines, so there was nothing left for the pass to edit.
21. Stage 6 says "follow-up inside 48 hours" and nothing about a meeting booked more than 48 hours out, where a reminder the day before would do more for the show rate. It also doesn't say whether the caller names the account executive or stays on the meeting.
22. This script carries adapted One Call Close lines, and the hesitation line is word for word. CLAUDE.md says that material must not be published, so this file should stay off any public page unless those rows are rewritten.
