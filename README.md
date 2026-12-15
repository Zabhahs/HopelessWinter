# HopelessWinter

AI driven copy.

## What is here

| Path | What it is |
|---|---|
| `index.html` | The BrightHire SDR prep page: study guide, source-tagged call script, flashcards and a practice checklist. Download it and open it in a browser. It has no sound and needs no server. |
| `docs/brighthire-prep.md` | The same guide and script as Markdown. The page is built from this file. |
| `site/` | `cards.json` holds the 82 flashcards. `template.html` and `build.py` produce `index.html`. |
| `research/` | Raw notes from brighthire.com and outside sources, with a URL for every fact. |
| `.claude/skills/call-script/` | A skill that writes cold call scripts and outreach copy. It uses the 30MPC framework first, One Call Close second, and a company fact file for content. |
| `.claude/skills/humanizer/` | A writing-pass skill for documents: blader/humanizer v5 merged with Wikipedia's "Signs of AI writing" and the StoryScope paper. |
| `CLAUDE.md` | Rules that make Claude Code run the writing pass on human-facing docs and use the call-script skill for scripts. |

## Using the study page

Open `index.html`. The four tabs are Study guide, Call script, Flashcards and Practice.

- **Call script:** the chips at the top highlight the lines that come from one source, so you can see which parts are 30MPC and which are One Call Close.
- **Flashcards:** click the card to turn it over. Space turns it, the arrow keys move, 1 marks "still learning" and 2 marks "got it". Progress is saved in the browser you use.
- **Practice:** tick off drills as you do them.

## Rebuilding the page

```
pip install markdown
python3 site/build.py
```

## Using the skills elsewhere

Copy the folders under `.claude/skills/` into `~/.claude/skills/` to use them in every project. Copy the two rule sections from `CLAUDE.md` into `~/.claude/CLAUDE.md` to make them apply everywhere.

## Keep this repo private

It contains One Call Close course material and interview preparation.
