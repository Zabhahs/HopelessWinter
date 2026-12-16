# HopelessWinter

AI driven copy. This repo holds two skills and the BrightHire interview prep built with them.

## Writing pass for human-facing docs

Before you finish any change that creates or substantially edits prose meant for people to read, run the `humanizer` skill on that prose in "edit files" mode, then re-check the result once.

- Applies to: `README*`, `docs/**`, `*.md` and `*.mdx` guides, reports, proposals, release notes, PR descriptions, and emails or announcements you draft.
- Skip: code, code comments, commit messages, config, generated files such as `index.html` and lockfiles, license text, direct quotations, and chat replies.
- Edit only prose. Never change code blocks, commands, paths, links or numbers.
- The pass starts with structure (the skill's section G) and then moves to sentences. Swapping words does not fix a document that is built to a template.

## Call scripts and sales copy

Use the `call-script` skill for any cold call script, talk track, objection response, voicemail or cold outreach copy.

- 30MPC comes first. One Call Close fills only what 30MPC leaves open. Company facts come from the fact file in the skill's `references/`.
- 30MPC is never traded for anything else. Its steps, its quoted lines and its 60-second budget hold as the article gives them. Storytelling, proof and reviewer feedback go only where the article asks for a story (the Triggering Problem scene) or has stopped giving instructions: after the prospect shows interest or asks a question, in the meeting ask, in voicemail and email. When feedback conflicts with the article, keep the article, put the feedback in the nearest such slot, and say so.
- Tag every scripted line with its source: `[30MPC]`, `[OCC]`, the company's initials, or `[New]`.
- Script lines are speech. Do not run the humanizer over them. Run it over the prose around them, with the lines protected as quotations.
- Never invent a statistic or a customer. If the fact file lacks it, leave it out and say what to look up.

## The study page

`index.html` is generated. Edit `docs/brighthire-prep.md`, `docs/products.md` (the Products tab), `scripts/v*.md` or `site/cards.json`, then run `python3 site/build.py` (needs `pip install markdown`). Do not edit `index.html` by hand.

A card in `site/cards.json` is a flip card unless it carries one of four fields: `match` (pairs), `order` (items in sequence), `choice` (options and the index of the answer) or `cloze` (a line with `{{blanks}}` and optional `extra` words). The activity must agree with the card's `a`, and wrong options come from other cards, never from invented facts.

The Call script tab is built from `scripts/`, one file per version. Never edit a reviewed version in place. Save a change as the next numbered file with its own header, as `scripts/README.md` describes.

The Live call tab is built from the `.flow.json` file beside each version. A flow holds routing only. The build takes each line's wording and tags from the script, and stops if a flow names a line the script does not have. Never write script wording into a flow file.

Live assist is a stub. The panel at the foot of the Live call tab and the `LiveAssist` object in `site/template.html` mark where conversation prediction and tone analysis will go. Nothing calls them. Do not build either without being asked.

The page must stay silent: no audio, no video, nothing that plays or moves without a click.

## Private material

`.claude/skills/call-script/references/one-call-close.md` is paid course material kept for the owner's use. Keep this repo private, and do not copy that file's contents into anything published.
