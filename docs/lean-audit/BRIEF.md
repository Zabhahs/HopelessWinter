# Lean audit of the cold call script: brief for each auditor

Read-only. Do not edit, create or delete anything under /home/user/hopelesswinter. Write one report file to the path given in your task.

## The job

`/home/user/hopelesswinter/scripts/v5-shahbaz-from-v4.md` is a cold call script for an SDR mock call at BrightHire. Its owner (Shahbaz) says it has bloat and no longer follows "30MPC's very careful method". Two examples he gave:

- the words "Picture this:" in front of the scene sentence in proposition A;
- "irrelevant and detached facts" like "We help talent teams like Toast get scorecards back in 18 hours on average, …" inside the pitch.

His instruction: "Lean it out without hollowing it out." A new, leaner version will be written from your findings. Your job is to say, row by row for your part of the script, what stays, what goes, what is held back for when the prospect asks, and what is rewritten shorter, and to give the exact replacement wording.

## The standard

The standard is the article itself: `/home/user/hopelesswinter/.claude/skills/call-script/references/30mpc.md` (quotations from the article, plus lines marked "Skill note" that are the repo's own reading and carry less weight). Measure every spoken line against what the article's own talk tracks and examples contain. Things worth noticing there:

- Each opener talk track is three lines.
- The article's example problem proposition is three sentences: one Triggering Problem sentence that carries the scene inside it, one One-Sentence Solution of the form "We help other [peers] [result] by [the one thing we do]", and the Interest-Based CTA. Its solution sentence names no customer and no number. "If you nail the problem, you only need one sentence to make it go away."
- It warns against "vague telemarketer buzzwords".
- The Mr. Miyagi Method is three moves: Agree With The Objection, Incentivize Conversation, Sell The Test Drive. "You still don't want to sell your product".
- "Validate their interest before you ask for a meeting (meetings feel heavy)."

Company facts may come only from `/home/user/hopelesswinter/.claude/skills/call-script/references/brighthire.md` or the script's scenario (prospect "Ian", Head of Talent, 2,000-person software company, Greenhouse, interviews on Zoom, careers page lists 14 open sales roles). Never invent a fact, a number or a customer.

"Hollowing out" means cutting something the call needs: the scene that makes the problem triggering, the one thing BrightHire does, the ask, a move of the objection method, a branch the caller will really hit, or a fact the prospect is likely to ask for (those move to "only if they ask" rows, they are not deleted).

## Rules for your proposals

- Lines tagged `[30MPC] verbatim` stay word for word. Do not shorten them.
- Lines tagged `[You]` are Shahbaz's own. Do not rewrite them. If one is bloat or breaks the article's method by the standard above, say so plainly and recommend keep, hold back or cut; the decision is his.
- A rewrite must be shorter than what it replaces, must be sayable aloud in one breath per sentence, and must keep the article's sentence frame where the current line is tagged "adapted" (say which words are the article's).
- Give each proposed line its source tag in the script's style: `[30MPC]` verbatim / adapted (say what changed) / structure, `[OCC] Part N`, `[BH]` plus the fact, `[New]`, `[You]`.
- The script has three calls, A, B and C (rows marked "on A", "on B", "on C"). Keep them parallel: if a row is cut on A it is cut on B and C unless you say why not.
- Do not propose new features, new sections or new facts. This is a cutting job.

## Report format

Markdown, one table per section of your scope:

| v5 line | Current (first 8 words) | Verdict | Replacement, exact words | Tag | Why (quote the article where you can) |

Verdict is one of KEEP, CUT, HOLD BACK (becomes an "only if they ask" row; give the cue), REWRITE.

Then:
- **Word counts**: spoken words on the default path through your scope, before and after.
- **Prose to cut**: explanatory paragraphs in your scope that can go or shrink (line numbers and one line on why). The reader is the caller studying the night before, not an auditor.
- **Risks**: anything your cuts could hollow out, and what you kept to prevent it.

Keep reasons to one line each. Your final message to the main session: the path of your report and a five-line summary.
