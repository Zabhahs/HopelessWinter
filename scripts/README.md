# Script versions

Each file in this folder is one version of the BrightHire cold call script. A version is never edited in place once it has been reviewed. A change becomes a new file, so any two versions can be compared line by line.

## Naming

`v<number>-<originator>.md`

| File | Originator |
| --- | --- |
| `v1-claude-by-hand.md` | Claude, written by hand before the `call-script` skill existed |
| `v2-call-script-skill.md` | The `call-script` skill, run fresh from its own reference files |
| `v3-30mpc-audit.md` | Version 2, corrected after an audit against the 30MPC article |
| `v4-shahbaz-from-v3.md` | Shahbaz, one line of version 3 rewritten by hand and tagged `[You]`, plus one line held in reserve |
| `v5-shahbaz-from-v4.md` | Shahbaz and Claude, version 4 split into a live call for each of A, B and C with objection answers for each |
| `v6-lean-30mpc.md` | Claude, version 5 cut back to the 30MPC article's shapes after an audit: three-sentence propositions, three-move objection answers, proof held until asked for |
| `v7-scherezad-storytelling.md` | The `call-script` skill, written from zero on Scherezad's storytelling feedback without sight of versions 1 to 6. The full story runs past 30MPC's first minute |
| `v8-story-slots-from-v7.md` | Claude, version 7 with the story moved into eight slots where 30MPC allows it, so the call keeps the article's shape and its 60 seconds |

The next file would be `v9-shahbaz-from-v8.md`, or whichever version it starts from.

Versions 1 and 2 carry an Audit row in their headers. It says where each one broke the framework. Their wording was left alone so the three can be compared. `docs/30mpc-audit.md` has the full findings.

## Header

Every file opens with the same table:

| Field | What goes in it |
| --- | --- |
| Version | `v4` |
| Originator | Who wrote this version: a person, the skill, or Claude by hand |
| Date | The day it was written |
| Basis | The version it started from, and the sources it used |
| Status | Submitted for review, In revision, Approved or Retired |
| Audit | Optional. The result of a check against the framework, with a pointer to the report |

## Source tags

Every scripted line keeps a tag for where it came from.

| Tag | Source |
| --- | --- |
| `[30MPC]` | The 30 Minutes to President's Club cold call framework |
| `[OCC]` | The One Call Close System |
| `[BH]` | A BrightHire fact from the skill's fact file |
| `[New]` | Wording written for this script |
| `[You]` | A line Shahbaz wrote or rewrote by hand |
| `[SZ]` | Wording or guidance from Scherezad's review notes. `[SZ] held` marks her wording that a check of brighthire.com could not support. Those lines sit in a "Held lines" table and are not said on a call |

When you change a line, change its tag to `[You]`. Then the next version shows which lines survived review and which were rewritten.

## Making a new version

1. Mark up the current version in the review doc, or edit a copy of the file here.
2. Save the result as the next numbered file, with a new header.
3. Set the old version's status to Retired once the new one is approved.
4. To have the skill produce the next version, ask for a `call-script` run and name the version it should start from and the notes it should apply.

## Live call flows

A version can have a flow file beside it, named the same with `.flow.json` in place of `.md`. The Live call tab reads it to show one step at a time, with a button for each thing the prospect might say.

A flow can also list `routes`, one per call. Versions 5 and 6 have three, for propositions A, B and C. Versions 7 and 8 pitch one problem and have no routes. Each route has a `swap` table that replaces a step with that call's own step, so the B call reaches the B objection answers from the same buttons. The Live call tab shows one chip per route.

A flow holds routing only. Each step lists the lines to say by their opening words, and the build copies the full wording and the source tags from the script file. If a line in the flow is not in the script, the build stops and names it. So when you reword a line in a new version, copy the flow file from the version you started from, run the build, and fix the lines it names.

| Field | What it holds |
| --- | --- |
| `stages` | The stage names shown across the top of the Live call tab, in order |
| `start` | The step a new call opens on |
| `objections` | The buttons that are always on screen, each pointing at a step |
| `nodes` | The steps. Each has a `stage`, a `title`, the lines to `say`, an optional `note`, and `options` that each name the next step |

A `say` entry can also be an object with a `cue`, such as "Only if they ask how it works". A step with `"end": true` finishes the call.

A version with no flow file still shows in the Call script tab. The Live call tab says it has no flow yet.

## On the study page

The Call script tab of the study page (`index.html`) shows every version in this folder, with a button per version. The Live call tab runs the same version as a decision tree. Run `python3 site/build.py` after adding or changing a file here. The page opens on the newest version, then remembers the one you picked last. `#script/v1` or `#live/v1` in the address goes straight to a version.
