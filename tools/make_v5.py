"""Build scripts/v5 from v4: one live call each for A, B and C, with objection answers for each.

Usage: python3 make_v5.py /path/to/repo
"""
import copy
import json
import pathlib
import re
import sys

repo = pathlib.Path(sys.argv[1])
here = pathlib.Path(__file__).parent
SRC = repo / "scripts/v4-shahbaz-from-v3.md"
DST = repo / "scripts/v5-shahbaz-from-v4.md"
v4 = SRC.read_text(encoding="utf-8")
stage3 = (here / "v5_stage3.md").read_text(encoding="utf-8")


def rep(text, old, new):
    assert text.count(old) == 1, (old[:60], text.count(old))
    return text.replace(old, new)


def after(text, anchor, extra):
    """Insert extra on the line after the one line that starts with anchor."""
    lines = text.split("\n")
    hits = [i for i, l in enumerate(lines) if l.startswith(anchor)]
    assert len(hits) == 1, (anchor[:60], len(hits))
    lines[hits[0] + 1:hits[0] + 1] = extra.strip("\n").split("\n")
    return "\n".join(lines)


def relabel(text, anchor, old, new):
    lines = text.split("\n")
    hits = [i for i, l in enumerate(lines) if l.startswith(anchor)]
    assert len(hits) == 1, (anchor[:60], len(hits))
    assert old in lines[hits[0]], old
    lines[hits[0]] = lines[hits[0]].replace(old, new)
    return "\n".join(lines)


t = v4
t = rep(t, "# Cold call script, version 4", "# Cold call script, version 5")
t = rep(t, "| Version | v4 |", "| Version | v5 |")
t = re.sub(r"\| Originator \|.*\|\n", "| Originator | Shahbaz and Claude. Version 4 split into a live call for each of A, B and C, with objection "
           "answers for each. Shahbaz wrote the notetaker statement and the email answer. Claude wrote the dig questions and the B and C rows. |\n", t, count=1)
t = rep(t, "| Basis | Version 3 |", "| Basis | Version 4 |")
t = re.sub(r"\| Audit \|.*\|\n", "| Audit | One auditor checked the new rows against the article and the fact file on 2026-12-16, and the findings are applied. "
           "The fixed rows were not checked a second time. Shahbaz's notetaker statement and email answer depart from the article, "
           "as the notes under answers 3 and 4 say. |\n", t, count=1)

t = rep(t, "Use C only if they bring up fake candidates themselves.",
        "Use C only if they bring up fake candidates themselves. On the B or C call, switch to A if they say the problem is late feedback.")
t = rep(t, "This script takes the shot straight away.\n",
        "This script takes the shot straight away.\n\n"
        "The Live call tab has one call for each of A, B and C. Each starts at the dial and runs that proposition in full, "
        "with its own objection answers, discovery questions and recap. Pick the call before dialing.\n")

a, b = t.index("## Stage 3: objections"), t.index("## Stages 4 to 6")
t = t[:a] + stage3 + t[b:]

FRAME = ('| "Thanks, Ian. Two or three quick questions, so I get clear on how {} today. If I believe we can help, I\'ll suggest a time '
         'with an account executive. If not, that\'s fine too. Does that sound fair?" | Frame with an agreed ending, on {} | '
         '**[OCC] Part 1**, the same line as A with "feedback works" changed |')
t = relabel(t, '| "Thanks, Ian. Two or three quick questions', "| Frame with an agreed ending |", "| Frame with an agreed ending, on A |")
t = after(t, '| "Thanks, Ian. Two or three quick questions', FRAME.format("screening works", "B") + "\n" + FRAME.format("you check candidates", "C"))
t = relabel(t, '| "Can you walk me through', "| Current state |", "| Current state, on A |")
t = after(t, '| "Can you walk me through', (
    '| "Can you walk me through what\'s happening right now with applicants before the first phone screen?" | Current state, on B | **[OCC] Part 3**, step 1 |\n'
    '| "Can you walk me through what\'s happening right now when an interviewer suspects a candidate isn\'t who they say they are?" | Current state, on C | **[OCC] Part 3**, step 1 |'))
t = rep(t, 'On proposition B, the first question ends "with applicants before the first phone screen". On C, it ends "when an interviewer '
        'suspects a candidate isn\'t who they say they are".', "On the B and C calls, the frame and the first question change, as the rows marked B and C show.")
t = relabel(t, '| "You\'d watch one interview go', "| The outcome of the meeting in one line |", "| The outcome of the meeting in one line, on A |")
t = after(t, '| "You\'d watch one interview go', (
    '| "You\'d watch an AI first screen run on the questions your recruiter approves." | The outcome of the meeting in one line, on B | **[OCC] Part 5**, step 1, **[BH]** Screen |\n'
    '| "You\'d see how a fake application or a deepfake gets flagged, and what your team reviews." | The outcome of the meeting in one line, on C | **[OCC] Part 5**, step 1, **[BH]** Fraud detection |'))
TIE = ('| "You said [their first problem], so [AE] will show you how {}. You mentioned [their second point], so they\'ll cover that too." | '
       'Tie the agenda to their words, on {} | **[OCC] Part 5**, step 2 |')
t = relabel(t, '| "You said [their first problem]', "| Tie the agenda to their words |", "| Tie the agenda to their words, on A |")
t = after(t, '| "You said [their first problem]',
          TIE.format("the people your recruiters can't get to still get a first conversation", "B").replace("step 2 |", "step 2, **[BH]** Screen |")
          + "\n" + TIE.format("a fake gets flagged before the offer", "C").replace("step 2 |", "step 2, **[BH]** Fraud detection |"))
COST = ('| "Makes sense. Nobody\'s asking for a decision or a dollar. It\'s 30 minutes, and you\'d leave with a real number{}. Open to taking a look, '
        'so you at least know what it costs?" | Only if they raise cost, on {} | **[30MPC]** sell the test drive, {} |')
t = relabel(t, '| "Makes sense. Nobody\'s asking', "| Only if they raise cost |", "| Only if they raise cost, on A |")
t = after(t, '| "Makes sense. Nobody\'s asking', COST.format(" for your screening volume", "B", "**[BH]** screening priced by volume")
          + "\n" + COST.format("", "C", "**[New]** wording, no pricing fact"))
DST.write_text(t, encoding="utf-8")

# ---- flow ----
QUOTED = re.compile(r'"([^"\n]+)"')


def spoken(text):
    return [m.group(1) for raw in text.replace("\\[", "[").replace("\\]", "]").splitlines() for m in QUOTED.finditer(raw)]


def finder(lines):
    def find(key):
        hits = {s for s in lines if s == key} or {s for s in lines if s.startswith(key)}
        assert len(hits) == 1, (key, len(hits))
        return hits.pop()
    return find


old, L = finder(spoken(v4)), finder(spoken(t))
flow = json.loads((repo / "scripts/v4-shahbaz-from-v3.flow.json").read_text(encoding="utf-8"))
N = flow["nodes"]
for node in N.values():
    node["say"] = [old(e) if isinstance(e, str) else dict(e, line=old(e["line"])) for e in node.get("say", [])]
    for e in node["say"]:
        L(e if isinstance(e, str) else e["line"])  # every v4 line still exists in v5


def opt(label, goto):
    return {"label": label, "goto": goto}


def add_dig(x, title, line, extra=()):
    N[f"obj-{x}-dig"] = {"stage": "Objection", "title": title, "say": [L(line), *extra], "note": "Stop and wait. Then sell the look.",
                         "options": [opt("They answer", f"obj-{x}-look"), opt("A real no", "end-no")]}
    moved = 0
    for o in N[f"obj-{x}"]["options"]:
        if o["goto"] == f"obj-{x}-look":
            o["goto"], moved = f"obj-{x}-dig", moved + 1
    assert moved == 1, x


add_dig("budget", "No budget: dig", "Got it. When money does open up")
add_dig("interest", "Not interested: dig", "Fair. After a sales onsite")
add_dig("notetaker", "Notetaker: dig", "Got it. When the interview ends",
        [{"line": L("BrightHire's suite of tools"), "cue": "Or make your statement, in place of the question or after their answer"}])
add_dig("hiring", "Barely hiring: dig", "Got it. Are the 14 sales roles")
add_dig("legal", "Legal: dig", "Got it. Has legal already said no")

N["obj-email-unsent"] = dict(copy.deepcopy(N["obj-email"]), title="Send an email: the email has not gone out")
N["obj-email"] = {"stage": "Objection", "title": N["obj-email"]["title"], "say": [L("Already sent it to you.")],
                  "note": "Only true if the email went out before you dialed. Stop and wait.",
                  "options": [opt("They name a time, or say fine", "ask-direct"), opt("They want to read it first", "obj-email-read"),
                              opt("The email has not gone out yet", "obj-email-unsent"), opt("A real no", "end-no")]}
N["obj-email-read"] = {"stage": "Objection", "title": "Send an email: they want to read it first", "say": [L("Fair enough. Look, you")],
                       "note": "Stop and wait.",
                       "options": [opt("Yes to a look once they've read it", "ask-direct"), opt("Email only", "end-email")]}

two = lambda nid: copy.deepcopy(N[nid]["options"][:2])  # "Yes" and "What is it?"
assert len(N["p-a"]["say"]) == 4
FEEDBACK = opt("Their problem is late feedback", "p-a-switch")
N["p-b-full"] = {"stage": "Problem", "title": "B. Top of funnel (Screen)",
                 "say": [L("The reason I'm calling you is most of the heads of talent filling more than a dozen sales roles think it's ridiculous that they have to pass"),
                         *copy.deepcopy(N["p-b"]["say"])],
                 "note": "Stop and wait. After a yes, ask for the meeting.",
                 "options": [*two("p-b"), opt("It's the pile of applications, not the screens", "p-b-inbound"), FEEDBACK, opt("They bring up fake candidates", "p-c")]}
N["p-c-full"] = {"stage": "Problem", "title": "C. The fake candidate (Fraud detection)",
                 "say": [L("The reason I'm calling you is most of the heads of talent hiring over video"), *copy.deepcopy(N["p-c"]["say"])],
                 "note": "Stop and wait. After a yes, ask for the meeting.",
                 "options": [*two("p-c"), FEEDBACK, opt("Their problem is the number of applicants or the phone screens", "p-b")]}
N["p-a-switch"] = {"stage": "Problem", "title": "Switch to A: feedback from memory", "say": copy.deepcopy(N["p-a"]["say"][1:]),
                   "note": "On a switch, skip the \"reason I'm calling\" sentence. Say the scene, the solution, then the ask again.",
                   "options": two("p-b")}

LOOK = "Hey, thanks for opening up. Look, you're probably not gonna buy this thing now. But if "
MEET = "Just so no one calls you again, is it that right now is the problem, or that a call about "
FR = "Thanks, Ian. Two or three quick questions, so I get clear on how "
TI = "You said [their first problem], so [AE] will show you how "
COSTL = "Makes sense. Nobody's asking for a decision or a dollar. It's 30 minutes, and you'd leave with a real number"
BRO = "Just so I don't send you a brochure, is it "
ONLY_A = ("A notetaker captures what was said",)  # held-back lines that make sense on the A call only
VARIANTS = [  # the A line, then its B and C lines
    ("Just so no one calls you again, is it that scorecards already come back", "Just so no one calls you again, is it that your recruiters already", "Just so no one calls you again, is it that you haven't run into"),
    ("Fair. After a sales onsite", "Fair. Out of everyone who applies", "Fair. How would an interviewer"),
    (LOOK + "feedback ever", LOOK + "screening ever", LOOK + "fake candidates ever"),
    ("Got it. When the interview ends", "Got it. That covers the interviews that happen", "Got it. Does the notetaker tell you"),
    (LOOK + "the notetaker ever", LOOK + "first screens ever", LOOK + "a fake candidate ever gets"),
    ("I hear ya. If there aren't many interviews", "I hear ya. If there aren't many roles open", "I hear ya. If there aren't many candidates"),
    (MEET + "interview feedback", MEET + "phone screens", MEET + "fake candidates"),
    (FR + "feedback works", FR + "screening works", FR + "you check candidates"),
    ("Can you walk me through what's happening right now with scorecards", "Can you walk me through what's happening right now with applicants", "Can you walk me through what's happening right now when an interviewer"),
    ("You'd watch one interview go", "You'd watch an AI first screen run", "You'd see how a fake application"),
    (TI + "the scorecard", TI + "the people your recruiters", TI + "a fake gets flagged"),
    (COSTL + " for a company your size", COSTL + " for your screening volume", COSTL + ". Open"),
    (BRO + "the late scorecards", BRO + "the late scorecards", BRO + "the fake candidate checks"),
]
routes = [{"id": "a", "label": "A · Feedback from memory", "swap": {}}]
base = list(N)
for col, rid, label, prop in ((1, "b", "B · Top of funnel (Screen)", "p-b-full"), (2, "c", "C · The fake candidate", "p-c-full")):
    table = {L(row[0]): L(row[col]) for row in VARIANTS}
    swap = {"p-a": prop}
    for nid in base:
        say, changed = [], False
        for e in N[nid]["say"]:
            line = e if isinstance(e, str) else e["line"]
            if line.startswith(ONLY_A):
                changed = True
                continue
            new = table.get(line, line)
            changed |= new != line
            say.append(new if isinstance(e, str) else dict(e, line=new))
        if changed:
            N[f"{nid}-{rid}"] = dict(copy.deepcopy(N[nid]), say=say)
            swap[nid] = f"{nid}-{rid}"
    routes.append({"id": rid, "label": label, "swap": swap})
flow["routes"] = routes

# Every step on each call can be reached, and every step that is not an ending leads somewhere.
for r in routes:
    res = lambda i: r["swap"].get(i, i)
    seen, todo = set(), [res(flow["start"])] + [res(o["goto"]) for o in flow["objections"]]
    while todo:
        i = todo.pop()
        if i in seen:
            continue
        seen.add(i)
        todo += [res(o["goto"]) for o in N[i].get("options", [])]
    others = {v for q in routes if q is not r for v in q["swap"].values()} - set(r["swap"].values())
    missing = set(N) - seen - others - set(r["swap"])
    dead = [i for i in seen if not N[i].get("options") and not N[i].get("end") and N[i]["stage"] != "Done"]
    print(r["id"], "steps", len(seen), "swapped", len(r["swap"]), "unreached", sorted(missing), "dead ends", dead)

(repo / "scripts/v5-shahbaz-from-v4.flow.json").write_text(json.dumps(flow, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote v5:", len(N), "steps")
