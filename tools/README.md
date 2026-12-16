# Tools

Working files from the sessions that built the scripts and the study page. They were written in a scratch folder and copied here as a record. The paths inside the one-off scripts point at that scratch folder, so those will not run as they are.

## Browser checks

These drive the built page in headless Chromium. Each takes `index.html` as its first argument and a place to write screenshots as its second. They need `playwright`.

| File | What it checks |
| --- | --- |
| `livecheck.js` | The Live call tab of versions 1 to 4 at desktop and phone width: every step reachable, no dead ends, no untagged lines, no overflow, no audio or video. Second argument is a folder. |
| `routecheck.js` | Version 5: the A, B and C calls each reach "Meeting booked", and each objection shows that call's lines. Second argument is a PNG path. |
| `routecheck6.js` | The same for version 6, plus "what is it?", a yes after a no to the 30 seconds, and a real no. |
| `linkcheck.js` | The "Practice this in Live call" buttons and the links back to the script. Second argument is a folder. |
| `cardcheck.js` | Solves every flashcard activity with one wrong click first, and flips every flip card. Second argument is a PNG path. |
| `vcheck.js`, `newest.js`, `shot.js`, `shot3.js`, `clozeshot.js`, `heldshot.js`, `scrolldbg.js` | Smaller checks and screenshots for single features. |

Run one from the repo root after a build:

```
python3 site/build.py
node tools/routecheck6.js index.html /tmp/v6.png
```

## One-off scripts

| File | What it did |
| --- | --- |
| `make_v5.py`, `v5_stage3.md`, `fix_s3.py` | Built version 5 and its flow from version 4 |
| `make_v6.py` | Assembled version 6 from three draft parts, derived its flow from version 5's, counted the words and checked every call for dead ends |
| `merge_cards.py`, `cards_v3.py` | Merged the flashcard audit into `site/cards.json` |
| `rename_prospect.py` | Renamed the prospect across the repo |
| `extract_article.py`, `extract_images.py`, `html2txt.py` | Pulled text out of the source material |

The reports the auditors wrote for version 6 are in `docs/lean-audit/`.
