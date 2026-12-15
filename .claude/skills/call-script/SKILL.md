---
name: call-script
description: |
  Write or edit cold call scripts, talk tracks, voicemails, objection handling and
  cold outreach copy. Builds every script on the 30MPC cold calling framework first,
  fills the gaps with the One Call Close System, grounds claims in a company fact
  file, and tags each line with its source. Use for cold calls, mock call prep,
  call openers, problem propositions, objection responses, voicemail and follow-up
  email copy, or when the user mentions 30MPC, One Call Close, SDR or BDR scripts.
metadata:
  version: "1.0.0"
---

# Call script

Write scripts a person can say out loud to a stranger without sounding like a telemarketer. Every line has a source, and the reader can see it.

## Source order

Three sources, in strict order. When two disagree, the higher one wins.

1. **30MPC** is the spine. Read [references/30mpc.md](references/30mpc.md) before writing anything. The opener, the problem proposition and objection handling always follow it.
2. **One Call Close** fills what 30MPC leaves open: the stretch between the prospect showing interest and a booked meeting. Read [references/one-call-close.md](references/one-call-close.md), including the table at the end that says which parts fit a cold call and which are overridden.
3. **Company facts** supply the content: the problems, the customers and the numbers. Use the fact file for the company, such as [references/brighthire.md](references/brighthire.md). Never invent a statistic, a customer or a feature. If a fact is missing, write the line without it and tell the user what to look up.

Do not add a third sales method from memory. If neither framework covers a moment, write the line fresh and tag it **[New]**.

## Before writing

Find out, from the request or by asking once:

- Who is being called: title, company size, industry, the tools they use.
- What the call is for. An SDR call ends in a booked meeting. A closing call ends in a sale. This changes how much of One Call Close applies.
- The trigger, if there is one: open roles, funding, a launch, a new hire.
- Which one problem to pitch. One call, one problem.

## The six stages

| Stage | What happens | Source |
|---|---|---|
| 1. Opener | Context about them first, then the caller's name. Heard The Name Tossed Around, or Tailored Permission. | 30MPC |
| 2. Problem proposition | Triggering problem as a scene, one-sentence solution, interest-based ask. | 30MPC |
| 3. Objection | Agree, incentivize conversation, sell the test drive. | 30MPC |
| 4. Short discovery | A frame with an agreed ending, then two or three excavation questions. | One Call Close, Parts 1 and 3 |
| 5. Recap and ask | Their words repeated back, the meeting tied to those words, two time slots. | One Call Close, Parts 4, 5 and 6 |
| 6. Lock it | Invite sent while on the phone, follow-up inside 48 hours. | One Call Close, Part 8 |

Stage 3 can happen anywhere. Write the objection answers as a separate block so the caller can jump to them.

### Rules that hold in every script

- The first sentence contains something about the prospect. The caller's name comes second.
- Never open with "How's your day?" or "Is this a bad time?". 30MPC rejects both, even though One Call Close opens that way.
- The triggering problem is a scene: who, where, what went wrong, how it felt. A listener should be able to picture it.
- The solution is one sentence in the form "we do X so that the problem goes away". Name a customer and a number from the fact file when one fits.
- Ask for interest before asking for time.
- Every objection answer starts by agreeing. The second move is a question with two plausible answers. The third move sells a look, not the product.
- After the prospect shows interest, they talk about 80% of the time.
- Keep 30MPC's own wording where the reference marks a line as a quotation. Its phrasing is tested. Change only the parts that name a company, a person or a problem.

## Source tags

End each scripted line with its tag. Combine tags when a line uses a framework's structure with company content.

| Tag | Meaning |
|---|---|
| **[30MPC]** | Structure or wording from the 30MPC framework. Add "verbatim" when the words are theirs. |
| **[OCC]** | From One Call Close. Name the part: "[OCC] Part 3". |
| **[BH]** or the company's initials | A fact from the company file. Name the customer or page. |
| **[New]** | Written fresh. Neither framework covers it. |

Present talk tracks as tables with three columns: what to say, the step it belongs to, the source. Put the tags in the source column so the spoken line stays clean.

## How a spoken line should read

A script is speech. Judge it by saying it aloud.

- Short sentences. One breath each.
- Contractions and plain words. "I'm gonna be honest" is correct here.
- Numbers a person can say: "over 500", "within a day", "about a third". Do the arithmetic honestly. If applications are up 2.7x, 200 becomes "over 500".
- No buzzwords. 30MPC names "single source of truth", "all-in-one platform" and "leading provider". Company sites add their own. Translate each into what the product does to the thing the prospect touches.
- One customer name per sentence at most.
- Mark a pause or a wait in italics on its own row, such as *(wait for an answer)*.

The humanizer skill is for written documents. Do not run it over script lines, because several of its rules would remove wording that works in speech. Run it over the explanatory prose around a script, and over emails, with the scripted lines protected as quotations.

## Written outreach

A cold email, voicemail or LinkedIn message uses the problem proposition as its whole body: triggering problem, one-sentence solution, interest-based ask. Keep an email under 70 words. A voicemail points to the email and asks for nothing.

## Check before returning

1. Read the opener aloud. Does the first sentence mention the prospect?
2. Could a stranger picture the triggering problem?
3. Does every objection answer agree first?
4. Is every number and customer name in the fact file, with any caution it carries?
5. Does every line have a tag, and does every [OCC] line follow the override table?
6. Is the total talk time before the first question under 45 seconds?

## Adding a company

Copy the shape of [references/brighthire.md](references/brighthire.md) into `references/<company>.md`: what they sell, who buys, the problems as scenes, customer proof with numbers, context lines for openers, facts for objections, and numbers to avoid. Every fact carries its source URL.
