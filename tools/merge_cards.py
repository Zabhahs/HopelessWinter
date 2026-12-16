"""Validate the auditors' activity data and merge it into site/cards.json.

Usage: python3 merge_cards.py /path/to/repo file1.json file2.json ...   (add --write to save)
"""
import html
import json
import pathlib
import re
import sys

args = [a for a in sys.argv[1:] if a != "--write"]
write = "--write" in sys.argv
repo = pathlib.Path(args[0])
path = repo / "site/cards.json"
data = json.loads(path.read_text(encoding="utf-8"))
cards = {c["id"]: c for d in data["decks"] for c in d["cards"]}
deck_of = {c["id"]: d["key"] for d in data["decks"] for c in d["cards"]}
KINDS = ("match", "order", "choice", "cloze")


def plain(s):
    s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    return re.sub(r"\s+", " ", s).strip()


def squash(s):
    return re.sub(r"[^a-z0-9]+", "", s.lower())


errors, warns, seen, flips, notes = [], [], {}, [], []
for f in args[1:]:
    blob = json.loads(pathlib.Path(f).read_text(encoding="utf-8"))
    notes += [f"{pathlib.Path(f).stem}: {n}" for n in blob.get("notes", [])]
    flips += blob.get("flip", [])
    for cid, act in blob.get("cards", {}).items():
        if cid not in cards:
            errors.append(f"{cid}: no such card"); continue
        kinds = [k for k in act if k in KINDS]
        if len(kinds) != 1 or len(act) != 1:
            errors.append(f"{cid}: needs exactly one activity, has {list(act)}"); continue
        k, v, a = kinds[0], act[kinds[0]], plain(cards[cid]["a"])
        texts = []
        if k == "match":
            if not (3 <= len(v) <= 7) or any(len(p) != 2 for p in v):
                errors.append(f"{cid}: match needs 3 to 7 pairs"); continue
            texts = [t for p in v for t in p]
            for side in (0, 1):
                col = [p[side] for p in v]
                if len(set(col)) != len(col):
                    errors.append(f"{cid}: match has a repeated item on side {side}")
        elif k == "order":
            if not (3 <= len(v) <= 6) or len(set(v)) != len(v):
                errors.append(f"{cid}: order needs 3 to 6 different items"); continue
            texts = v
        elif k == "choice":
            o = v.get("options", [])
            if not (3 <= len(o) <= 4) or len(set(o)) != len(o) or not isinstance(v.get("answer"), int) or not 0 <= v["answer"] < len(o):
                errors.append(f"{cid}: choice needs 3 or 4 different options and a valid answer"); continue
            texts = o
            if squash(o[v["answer"]]) not in squash(a) and squash(o[v["answer"]]) not in squash(plain(cards[cid]["q"])):
                warns.append(f"{cid}: right option not found in the answer: {o[v['answer']]!r}")
            for i, x in enumerate(o):
                if i != v["answer"] and len(squash(x)) > 3 and squash(x) in squash(a):
                    warns.append(f"{cid}: wrong option also appears in the answer: {x!r}")
        else:
            blanks = re.findall(r"\{\{(.+?)\}\}", v.get("text", ""))
            if not (2 <= len(blanks) <= 5):
                errors.append(f"{cid}: cloze needs 2 to 5 blanks, has {len(blanks)}"); continue
            whole = re.sub(r"\{\{(.+?)\}\}", r"\1", v["text"])
            if squash(whole) not in squash(a):
                errors.append(f"{cid}: cloze text is not in the answer: {whole[:70]!r}")
            for x in v.get("extra", []):
                if x in blanks:
                    errors.append(f"{cid}: extra word {x!r} is also a blank")
            if set(v) - {"text", "extra"}:
                errors.append(f"{cid}: cloze has unknown fields")
            texts = [v["text"], *v.get("extra", [])]
        for t in texts:
            if not isinstance(t, str) or "<" in t or not t.strip():
                errors.append(f"{cid}: bad item {t!r}")
            elif len(t) > 170 and k != "cloze":
                warns.append(f"{cid}: long item ({len(t)} chars)")
        if k in ("match", "order"):
            for t in texts:
                if len(squash(t)) > 6 and squash(t) not in squash(a) and squash(t) not in squash(plain(cards[cid]["q"])):
                    warns.append(f"{cid}: {k} item not found word for word in the card: {t[:60]!r}")
        seen[cid] = (k, v)

missing = sorted(set(cards) - set(seen) - set(flips))
both = sorted(set(seen) & set(flips))
counts = {}
for cid, (k, _) in seen.items():
    counts.setdefault(deck_of[cid], {}).setdefault(k, 0)
    counts[deck_of[cid]][k] += 1
print("activities:", len(seen), "| flip:", len(set(cards) - set(seen)), "| per deck:", json.dumps(counts))
print("not covered by any auditor:", missing)
print("listed as both:", both)
print("ERRORS", len(errors)); [print("  ", e) for e in errors]
print("WARNINGS", len(warns)); [print("  ", w) for w in warns]
print("NOTES"); [print("  ", n) for n in notes]

if write and not errors:
    for c in cards.values():
        for k in KINDS:
            c.pop(k, None)
    for cid, (k, v) in seen.items():
        cards[cid][k] = v
    out = ['{', '  "decks": [']
    for di, d in enumerate(data["decks"]):
        out += ['    {', f'      "key": {json.dumps(d["key"])},', f'      "name": {json.dumps(d["name"], ensure_ascii=False)},', '      "cards": [']
        out += [f'        {json.dumps(c, ensure_ascii=False)}' + ("," if i < len(d["cards"]) - 1 else "") for i, c in enumerate(d["cards"])]
        out += ['      ]', '    }' + ("," if di < len(data["decks"]) - 1 else "")]
    out += ['  ]', '}']
    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    json.loads(path.read_text(encoding="utf-8"))
    print("wrote", path)
