"""Assemble scripts/v6-lean-30mpc.md from the three parts and derive its flow from version 5's."""
import json
import pathlib
import re
import sys

R = pathlib.Path("/home/user/hopelesswinter/scripts")
L = pathlib.Path("/tmp/claude-0/s/734672076725/scratchpad/lean")
AUDIT_ROW = (L / "audit_row.txt").read_text().strip() if (L / "audit_row.txt").exists() else "Not yet checked."
AUDIT_NOTE = (L / "audit_note.txt").read_text().strip() if (L / "audit_note.txt").exists() else ""

md = "\n\n".join((L / f"v6_part{i}.md").read_text().strip() for i in (1, 2, 3)) + "\n"


def wc(s):
    return len(s.split())


def line(prefix):
    hits = {m for m in re.findall(r'"([^"\n]+)"', md) if m.startswith(prefix)}
    assert len(hits) == 1, (prefix, hits)
    return hits.pop()


CTA = "And I'm wondering if you might be open to learning more when I'm not completely calling you out of the blue?"
A_P = line("The reason I'm calling you is most of the heads of talent filling more than a dozen sales roles think it's ridiculous that they have to chase")
A_S = line("We help other talent teams stop chasing")
B_P = line("The reason I'm calling you is most of the heads of talent filling more than a dozen sales roles think it's ridiculous that they have to pass")
B_S = line("We help other talent teams give more")
I_S = line("We help other talent teams get through")
C_P = line("The reason I'm calling you is most of the heads of talent filling more than a dozen sales roles over video")
C_S = line("We help other talent teams catch")
O2 = [line("Ian, I just finished reading"), line("I'm gonna be honest, this is a cold call"), line("Can I get 30 seconds")]
VM = [line("Ian, I'm calling about the 14"), line("Most of the heads of talent filling"), line("We help talent teams stop"), line("No need to call me back")]

prop_a = wc(A_P) + wc(A_S) + wc(CTA)
o2 = sum(wc(x) for x in O2)
name = wc("Appreciate it. It's Shahbaz from BrightHire.")
vm = sum(wc(x) for x in VM)
email = re.search(r"> Subject: (.+?)\n>\n(.+?)> BrightHire", md, flags=re.S)
subj = wc(email.group(1))
body = wc(re.sub(r"^>\s?", "", email.group(2) + "> BrightHire", flags=re.M))
stats = {
    "PROP_A_NAME": str(prop_a + name), "O_TWO_WORDS": str(o2), "PROP_A_SECS": str(round(prop_a / 150 * 60)), "PROP_A": str(prop_a),
    "TALK_SECS": str(round((o2 + name + prop_a) / 150 * 60)),
    "VM_WORDS": str(vm), "VM_SECS": str(round(vm / 150 * 60)),
    "EM_BODY": str(body), "EM_ALL": str(body + subj),
}
print("opener 2:", o2, "| prop A:", prop_a, "| B:", wc(B_P) + wc(B_S) + wc(CTA), "| C:", wc(C_P) + wc(C_S) + wc(CTA), stats)

# ---------- flow ----------
v5 = json.loads((R / "v5-shahbaz-from-v4.flow.json").read_text())
V = v5["nodes"]
LOOK = [("Yes to a look", "ask-direct"), ("A real no", "end-no")]
YES1 = [("Yes, or \"what is it?\"", "ask-direct")]
YES = YES1 + [("They start describing how it works today", "s4")]


def node(stage, title, say, options, note=None):
    n = {"stage": stage, "title": title, "say": say}
    if note:
        n["note"] = note
    n["options"] = [{"label": a, "goto": b} for a, b in options]
    return n


def held(text, cue):
    return {"line": line(text), "cue": cue}


def answer(a, b):
    return [("They answer", b), ("A real no", "end-no")]


TOAST = held("Toast gets scorecards", "Only if they ask who uses it, or how fast")
B_HELD = [held("It asks the questions", "Only if they ask what it asks, or who controls it"),
          held("Included Health.", "Only if they ask who uses it")]
C_HELD = [held("A person reviews every flag.", "Only if they ask how it works"),
          held("Gartner projects", "Only if they ask how common it is")]
SWITCH = "They named the problem. Say the solution, then the ask."
WAIT = None
AGREE = {
    "interest": line("I hear ya. I called out of the blue"),
    "notetaker": line("Makes sense. If the notes"),
}
INT = {"": "scorecards already come back the next day", "-b": "your recruiters already get to everyone", "-c": "you haven't caught a fake candidate yet"}
NOTE = {"": "the notetaker fills in the scorecard", "-b": "the notetaker covers phone screens too", "-c": "the notetaker covers interviews well enough"}
INT_LOOK = {"": "feedback ever turns into a priority", "-b": "screening ever turns into a priority", "-c": "fake candidates ever turn into a priority"}
NOTE_LOOK = {"": "the notetaker ever comes up for review", "-b": "first screens ever turn into a bottleneck", "-c": "a fake candidate ever gets through"}
JS = "Just so no one calls you again, is it that "
TD = "Hey, thanks for opening up. Look, you're probably not gonna buy this thing now. But if "

N = {}
for k in ("dial", "o1", "o1-yes", "o2", "o2-yes", "o1-ask", "obj-budget-look", "obj-no30", "s5-slots",
          "end-booked", "end-email", "end-voicemail", "end-no", "end-open"):
    N[k] = V[k]

N["voicemail"] = node("Dial", "Voicemail", VM, [("Voicemail left", "end-voicemail")],
                      f"About {stats['VM_SECS']} seconds. It asks for nothing.")
N["dial"]["note"] = "Before dialing: [AE]'s name, two slots, Ian's email."
N["gatekeeper"] = node("Dial", "Gatekeeper", [line("Hi, I'm calling for Ian"),
                       held("No, it's a first call", "Only if they ask whether Ian is expecting the call")],
                       [("Puts you through", "pick-opener"), ("They're not available", "voicemail")])
N["o1"]["note"] = "Wait. Either answer is fine."
N["o1-ask"]["title"] = "They told you what they heard"
N["end-booked"]["note"] = "If discovery ran, send the short note tomorrow. Copy their words first."
N["end-email"]["note"] = "Send it within the hour, on the problem they picked."
N["end-voicemail"]["note"] = "Send the follow-up email now. It is in the Call script tab."
N["end-no"]["note"] = "Take them off the list. The script promised no more calls."
N["end-no"]["say"] = [line("Understood. I'll take you off our list.")]
N["end-open"]["note"] = "Send the follow-up email without its voicemail sentence. No call back."
N["pick-opener"] = dict(V["pick-opener"], note="Opener 2 by default. Opener 1 on a second attempt.")
MOST = "Say \"the reason\" once. Carry on from \"most\" in the next step."
N["o1-no"] = dict(V["o1-no"], note=MOST)
N["o1-bridge"] = dict(V["o1-bridge"], note=MOST)
N["o1-yes"]["note"] = "You don't need to pitch. Let them finish."
N["o1-ask"]["note"] = "No problem, no solution. Stop and wait."
N["o2"]["note"] = "Three steps, no name yet. Stop and wait."

N["p-a"] = node("Problem", "A. Feedback from memory (the default)", [A_P, A_S, CTA, TOAST],
                YES + [("Their problem is applicants or phone screens", "p-b"), ("They bring up fake candidates", "p-c")],
                "Three sentences. Stop and wait.")
N["p-b-full"] = node("Problem", "B. Top of funnel (Screen)", [B_P, B_S, CTA] + B_HELD,
                     YES + [("It's the pile of applications, not the screens", "p-b-inbound"),
                            ("Their problem is late feedback", "p-a-switch")],
                     "Three sentences. Stop and wait.")
N["p-c-full"] = node("Problem", "C. The fake candidate (Fraud detection)", [C_P, C_S, CTA] + C_HELD,
                     YES + [("Their problem is late feedback", "p-a-switch"),
                            ("Their problem is applicants or phone screens", "p-b")],
                     "Three sentences. Stop and wait.")
N["p-a-switch"] = node("Problem", "Switch to A: late feedback", [A_S, CTA, TOAST], YES1, SWITCH)
N["p-b"] = node("Problem", "Switch to B: too few phone screens", [B_S, CTA] + B_HELD,
                YES1 + [("It's the pile of applications, not the screens", "p-b-inbound")], SWITCH)
N["p-b-inbound"] = node("Problem", "Switch to B: too many applications",
                        [I_S, CTA, held("It flags spam", "Only if they ask about spam or AI-written resumes")], YES1, SWITCH)
N["p-c"] = node("Problem", "Switch to C: fake candidates", [C_S, CTA] + C_HELD, YES1, SWITCH)

N["obj-budget"] = node("Objection", "\"We have no budget.\"",
                       [line("I hear ya. Nowadays"), line(JS + "you're out of budget")], answer(0, "obj-budget-look"), WAIT)
for sfx in ("", "-b", "-c"):
    N["obj-interest" + sfx] = node("Objection", "\"Not interested.\"", [AGREE["interest"], line(JS + INT[sfx])],
                                   answer(0, "obj-interest-look"), WAIT)
    N["obj-interest-look" + sfx] = node("Objection", "Not interested: sell the look", [line(TD + INT_LOOK[sfx])], LOOK)
    N["obj-notetaker" + sfx] = node("Objection", "\"We already have a notetaker.\"", [AGREE["notetaker"], line(JS + NOTE[sfx])],
                                    answer(0, "obj-notetaker-look"), WAIT)
    say = [line(TD + NOTE_LOOK[sfx])]
    if not sfx:
        say.append(held("A notetaker captures", "Only if they ask what's different"))
    N["obj-notetaker-look" + sfx] = node("Objection", "Notetaker: sell the look", say, LOOK)
for sfx, key in (("", "the late scorecards"), ("-c", "the fake candidate checks")):
    N["obj-email" + sfx] = node("Objection", "\"Just send me an email.\"",
                                [line("Sure, happy to."), line("Just so I don't send you a brochure, is it " + key)],
                                answer(0, "obj-email-look"), WAIT)
N["obj-email-look"] = node("Objection", "Send an email: sell the look", [line("Got it, thanks. Look")],
                           [("Yes to a look once they've read it", "ask-direct"), ("Email only", "end-email")])
N["obj-hiring"] = node("Objection", "\"We're barely hiring right now.\"",
                       [line("I hear ya. If there aren't many interviews"), line(JS + "those 14 roles are on hold")],
                       answer(0, "obj-hiring-look"), WAIT)
N["obj-hiring-look"] = node("Objection", "Barely hiring: sell the look", [line(TD + "hiring ever picks back up")], LOOK)
N["obj-legal"] = node("Objection", "\"AI in hiring makes legal nervous.\"",
                      [line("They should be."), line(JS + "legal's already said no")], answer(0, "obj-legal-look"), WAIT)
N["obj-legal-look"] = node("Objection", "Legal: sell the look", [
    line("Thanks, that helps. Look, I'm not gonna settle"),
    held("Candidates are told", "Only if they ask about the recording"),
    held("Nothing is auto-rejected", "Only if they ask whether the AI decides, or about bias"),
    held("Your data never trains", "Only if they ask where the data goes")], LOOK, "No facts unless they ask.")
N["obj-meeting"] = node("Objection", "\"I'm walking into a meeting.\"",
                        [line("Go, I won't make you late."), line(JS + "right now is the problem")],
                        [("They answer", "obj-meeting-look"), ("They hang up", "end-open"), ("A real no", "end-no")],
                        "Do not offer a call back.")
N["obj-meeting-look"] = node("Objection", "In a meeting: sell the look", [line("Thanks for being straight.")],
                             LOOK + [("They hang up", "end-open")], "On a yes, offer both slots in one breath.")
N["obj-price"] = node("Objection", "\"How much is it?\"", [
    line("Fair question."), line("Look, you're probably not gonna buy this thing now. But [AE]"),
    held("Most customers are set up", "Only if they ask about setup or extra fees")], LOOK, "Answer it, then go straight to the look.")
N["obj-no30"]["options"] = [{"label": a, "goto": b} for a, b in answer(0, "obj-no30-look")]
N["obj-no30"]["note"] = "They've heard no pitch yet. Don't mention scorecards."
N["obj-no30-look"] = node("Objection", "A \"no\" to the 30 seconds: sell the look",
                          [line("Hey, thanks for opening up. Look, you're probably not gonna buy this thing now. Open to taking a look, so")],
                          [("Yes to a look, or \"what is it?\"", "no30-yes"), ("A real no", "end-no")])
WHAT = {"line": line("It's hiring software"), "cue": "First, if they asked what it is"}
ZOOM = held("Zoom bought us", "Only if they ask who BrightHire is, or about Zoom")
ASK = line("Appreciate that. The easiest way")
ASK_OPTS = [("They pick a slot", "s6"), ("Neither slot works", "s6-no-slot"), ("They hesitate", "s5-hesitate")]
N["ask-direct"] = node("Ask", "Ask for the meeting: two slots", [WHAT, ASK, ZOOM], ASK_OPTS)
for sfx, sol in (("", A_S), ("-b", B_S), ("-c", C_S)):
    N["no30-yes" + sfx] = node("Ask", "Yes after a \"no\" to the 30 seconds", [line("Appreciate it. It's Shahbaz"), sol, ASK],
                               ASK_OPTS, "Name, what you do, then the ask.")

for sfx, key in (("", "with scorecards"), ("-b", "with applicants"), ("-c", "when an interviewer")):
    N["s4" + sfx] = node("Discovery", "Discovery: two questions",
                         [line("Can you walk me through what's happening right now " + key), line("How's that impacting")],
                         [("They've answered", "s5"), ("They'd rather just book it", "ask-direct")],
                         "Skip question 1 if they've already answered it. Write their words down.")
N["s5"] = node("Ask", "Recap in their words", [line("So right now you're dealing with")], [("\"Yes, that's right\"", "s5-ask")],
               "Slots come from the box. If they correct you, say it again.")
SHOW = {"": "You'd watch one interview", "-b": "You'd watch an AI first screen", "-c": "You'd see how a fake"}
for sfx in SHOW:
    N["s5-ask" + sfx] = node("Ask", "What the meeting shows, then the ask",
                             [line("Based on what you've told me"), line(SHOW[sfx]), line("Given what we've covered")],
                             [("Yes", "s5-slots"), ("They hesitate", "s5-hesitate")])
N["s6"] = node("Lock", "Send the invite now", [line("I'm sending the invite now."), line("It should be in your inbox."), line("Thanks, Ian. [AE]")],
               [("Invite accepted, call ended", "end-booked")], "Send the invite before you say the second line.")
N["s6-no-slot"] = node("Lock", "Neither slot works", [line("No problem. What does work")],
                       [("They name a time", "s6"), ("They'll get back to you", "end-open")])
N["s5-hesitate"] = node("Ask", "They hesitate", [line("I get it. Just so no one calls you again")], [
    ("They aren't convinced it will work", "s5-h-work"), ("Now isn't the time", "s5-h-time"), ("A real no", "end-no")])
N["s5-h-work"] = node("Ask", "Hesitation: will it work?", [line("That's fair, and I can't prove it")],
                      [("Yes to a look", "s5-slots"), ("A real no", "end-no")])
N["s5-h-time"] = node("Ask", "Hesitation: now isn't the time", [line("Understood. Look")],
                      [("Yes to a look", "s5-slots"), ("A real no", "end-no")])

ORDER = ["dial", "gatekeeper", "voicemail", "pick-opener", "o1", "o1-no", "o1-yes", "o1-ask", "o1-bridge",
         "o2", "o2-yes", "p-a", "p-b-full", "p-c-full", "p-a-switch", "p-b", "p-b-inbound", "p-c"]
ORDER += [k for k in N if k.startswith("obj-")]
ORDER += ["ask-direct", "no30-yes", "no30-yes-b", "no30-yes-c", "s5-hesitate", "s5-h-work", "s5-h-time", "s4", "s4-b", "s4-c",
          "s5", "s5-ask", "s5-ask-b", "s5-ask-c", "s5-slots", "s6", "s6-no-slot", "end-booked", "end-email", "end-voicemail", "end-no", "end-open"]
assert sorted(ORDER) == sorted(N), set(ORDER) ^ set(N)
flow = {
    "stages": v5["stages"], "start": "dial", "objections": v5["objections"],
    "nodes": {k: N[k] for k in ORDER},
    "routes": [
        {"id": "a", "label": "A · Feedback from memory", "swap": {}},
        {"id": "b", "label": "B · Top of funnel (Screen)", "swap": {
            "p-a": "p-b-full", "obj-interest": "obj-interest-b", "obj-interest-look": "obj-interest-look-b",
            "obj-notetaker": "obj-notetaker-b", "obj-notetaker-look": "obj-notetaker-look-b",
            "s4": "s4-b", "s5-ask": "s5-ask-b", "no30-yes": "no30-yes-b"}},
        {"id": "c", "label": "C · The fake candidate", "swap": {
            "p-a": "p-c-full", "obj-interest": "obj-interest-c", "obj-interest-look": "obj-interest-look-c",
            "obj-notetaker": "obj-notetaker-c", "obj-notetaker-look": "obj-notetaker-look-c",
            "obj-email": "obj-email-c", "s4": "s4-c", "s5-ask": "s5-ask-c", "no30-yes": "no30-yes-c"}},
    ],
}

# ---------- checks ----------
bad = 0
for r in flow["routes"]:
    sw = r["swap"]
    seen, todo = set(), [flow["start"]] + [o["goto"] for o in flow["objections"]]
    while todo:
        k = sw.get(todo.pop(), None) or None
        if k is None:
            continue
    seen, todo = set(), [sw.get(x, x) for x in [flow["start"]] + [o["goto"] for o in flow["objections"]]]
    while todo:
        k = todo.pop()
        if k in seen:
            continue
        seen.add(k)
        n = flow["nodes"][k]
        if not n.get("end") and not n.get("options"):
            print("DEAD END", k)
            bad += 1
        todo += [sw.get(o["goto"], o["goto"]) for o in n.get("options", [])]
    print(r["id"], len(seen), "steps; not reached:", sorted(set(flow["nodes"]) - seen))
for k, n in flow["nodes"].items():
    if len(n.get("options", [])) > 4:
        print("MORE THAN 4 OPTIONS", k, len(n["options"]))
    if n.get("note") and wc(n["note"]) > 12:
        print("LONG NOTE", k, wc(n["note"]))
used = set()
for n in flow["nodes"].values():
    for e in n["say"]:
        used.add(e if isinstance(e, str) else e["line"])
rows = re.findall(r'^\| "([^"\n]+)" \|', md, flags=re.M)
print("script rows not in any step:", [x[:60] for x in rows if x not in used])
print("steps:", len(flow["nodes"]), "v5:", len(V))
stats["LIVE_V5"], stats["LIVE_V6"] = str(len(V)), str(len(flow["nodes"]))

md = md.replace("AUDIT_ROW", AUDIT_ROW).replace(" AUDIT_NOTE", (" " + AUDIT_NOTE) if AUDIT_NOTE else "")
for k in sorted(stats, key=len, reverse=True):
    md = md.replace(k, stats[k])
left = re.findall(r"\b[A-Z]{2,}_[A-Z_0-9]+\b", md)
assert not left, left
if bad:
    sys.exit(1)
(R / "v6-lean-30mpc.md").write_text(md)
(R / "v6-lean-30mpc.flow.json").write_text(json.dumps(flow, indent=2, ensure_ascii=False) + "\n")
print("written")
