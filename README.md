# HopelessWinter

AI driven copy.

## What is here

| Path | What it is |
|---|---|
| `index.html` | The BrightHire SDR prep page: study guide, source-tagged call script, flashcards and a practice checklist. Download it and open it in a browser. It has no sound and needs no server. |
| `docs/brighthire-prep.md` | The study guide and practice plan as Markdown. The page's Study guide and Practice tabs are built from this file. |
| `docs/30mpc-audit.md` | The audit of the skill, the scripts and the study materials against the 30MPC article: what failed, what changed and what is left open. |
| `scripts/` | One file per version of the cold call script, each with a header naming who wrote it, and a `.flow.json` beside it for the Live call tab. `scripts/README.md` has the rules. |
| `site/` | `cards.json` holds the 113 flashcards. `template.html` and `build.py` produce `index.html`. |
| `research/` | Raw notes from brighthire.com and outside sources, with a URL for every fact. |
| `.claude/skills/call-script/` | A skill that writes cold call scripts and outreach copy. It uses the 30MPC framework first, One Call Close second, and a company fact file for content. |
| `.claude/skills/humanizer/` | A writing-pass skill for documents: blader/humanizer v5 merged with Wikipedia's "Signs of AI writing" and the StoryScope paper. |
| `CLAUDE.md` | Rules that make Claude Code run the writing pass on human-facing docs and use the call-script skill for scripts. |

## Using the study page

Open `index.html`. The five tabs are Study guide, Call script, Live call, Flashcards and Practice.

- **Call script:** the Version row switches between script versions. The chips below it highlight the lines that come from one source, so you can see which parts are 30MPC and which are One Call Close.
- **Live call:** runs the selected version as a decision tree. It shows one step at a time, with a button for each thing the prospect might say. The objection buttons work from any step, and "Back to where I was" returns you afterward. Keys 1 to 9 pick an option and Backspace goes back. The box for their exact words is saved with the call.
- **Flashcards:** click the card to turn it over. Space turns it, the arrow keys move, 1 marks "still learning" and 2 marks "got it". Progress is saved in the browser you use.
- **Practice:** tick off drills as you do them.

## Planned, not built

Live assist is a stub. Two things are marked for later:

- Follow a call as it happens, summarize it, and predict the likely next branch of the flow.
- Read tone of voice for signals such as hesitation, interest or irritation.

The panel at the foot of the Live call tab and the `LiveAssist` object in `site/template.html` mark where they go. Both need a live transcript, which means microphone access the user turns on, and the other person's consent where recording law requires it. The page itself stays silent.

## Rebuilding the page

```
pip install markdown
python3 site/build.py
```

## Using the skills elsewhere

Copy the folders under `.claude/skills/` into `~/.claude/skills/` to use them in every project. Copy the two rule sections from `CLAUDE.md` into `~/.claude/CLAUDE.md` to make them apply everywhere.

## Keep this repo private

It contains One Call Close course material and interview preparation.
