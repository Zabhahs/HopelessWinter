"""Rename the prospect from Dana to Ian and move the prospect's pronouns to they/them."""
import re
import sys
from pathlib import Path

VERBS = {
    "agrees": "agree", "answers": "answer", "asks": "ask", "brings": "bring", "corrects": "correct",
    "gives": "give", "hangs": "hang", "hesitates": "hesitate", "names": "name", "picks": "pick",
    "raises": "raise", "says": "say", "sounds": "sound", "starts": "start", "talks": "talk",
    "tells": "tell", "uses": "use", "wants": "want",
    "has": "have", "hasn't": "haven't", "is": "are", "isn't": "aren't", "does": "do", "doesn't": "don't",
    "was": "were", "wasn't": "weren't",
}
HAVE = {"answered", "finished", "read"}
THEM_AFTER = (" and end the c", " and the call ", " finish", " off the list", " sit through", " to hold",
              " two minutes", ", end the call", ", it swaps", ".")


def cap(src, out):
    return out[0].upper() + out[1:] if src[0].isupper() else out


def convert(t):
    t = t.replace("Dana", "Ian")
    # is she -> are they
    t = re.sub(r"\b([Ii])s she\b", lambda m: ("Are" if m.group(1) == "I" else "are") + " they", t)
    # she's + participle -> they've, else they're
    t = re.sub(r"\b([Ss])he's (\w+)", lambda m: cap(m.group(1), "they've" if m.group(2) in HAVE else "they're") + " " + m.group(2), t)
    t = re.sub(r"\b([Ss])he'(d|ll)\b", lambda m: cap(m.group(1), "they'" + m.group(2)), t)
    # she + verb
    t = re.sub(r"\b([Ss])he (\w+(?:'\w+)?)", lambda m: cap(m.group(1), "they") + " " + VERBS.get(m.group(2), m.group(2)), t)
    t = re.sub(r"\b([Ss])he\b", lambda m: cap(m.group(1), "they"), t)
    t = re.sub(r"\b([Hh])erself\b", lambda m: cap(m.group(1), "themselves"), t)
    # her -> them / their
    def her(m):
        rest = t[m.end():m.end() + 14]
        return cap(m.group(1), "them" if rest.startswith(THEM_AFTER) else "their")
    t = re.sub(r"\b([Hh])er\b", her, t)
    return t


for name in sys.argv[1:]:
    p = Path(name)
    old = p.read_text(encoding="utf-8")
    new = convert(old)
    if new != old:
        p.write_text(new, encoding="utf-8")
    print(p.name, "changed" if new != old else "same")
