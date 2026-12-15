# Script versions

Each file in this folder is one version of the BrightHire cold call script. A version is never edited in place once it has been reviewed. A change becomes a new file, so any two versions can be compared line by line.

## Naming

`v<number>-<originator>.md`

| File | Originator |
| --- | --- |
| `v1-claude-by-hand.md` | Claude, written by hand before the `call-script` skill existed |
| `v2-call-script-skill.md` | The `call-script` skill, run fresh from its own reference files |

The next file would be `v3-shahbaz-from-v2.md`, or whichever version it starts from.

## Header

Every file opens with the same table:

| Field | What goes in it |
| --- | --- |
| Version | `v3` |
| Originator | Who wrote this version: a person, the skill, or Claude by hand |
| Date | The day it was written |
| Basis | The version it started from, and the sources it used |
| Status | Submitted for review, In revision, Approved or Retired |

## Source tags

Every scripted line keeps a tag for where it came from.

| Tag | Source |
| --- | --- |
| `[30MPC]` | The 30 Minutes to President's Club cold call framework |
| `[OCC]` | The One Call Close System |
| `[BH]` | A BrightHire fact from the skill's fact file |
| `[New]` | Wording written for this script |
| `[You]` | A line Shahbaz wrote or rewrote by hand |

When you change a line, change its tag to `[You]`. Then the next version shows which lines survived review and which were rewritten.

## Making a new version

1. Mark up the current version in the review doc, or edit a copy of the file here.
2. Save the result as the next numbered file, with a new header.
3. Set the old version's status to Retired once the new one is approved.
4. To have the skill produce the next version, ask for a `call-script` run and name the version it should start from and the notes it should apply.

## On the study page

The Call script tab of the study page (`index.html`) shows every version in this folder, with a button per version. Run `python3 site/build.py` after adding or changing a file here. The page opens on the newest version, then remembers the one you picked last. `#script/v1` in the address goes straight to a version.
