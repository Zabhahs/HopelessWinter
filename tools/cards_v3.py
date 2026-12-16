"""Rewrite the framework and objection decks in site/cards.json.

Framework cards are written here from the article's wording.
Objection cards are pulled from scripts/v3-30mpc-audit.md so the wording cannot drift.
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
CARDS = ROOT / "site" / "cards.json"
SCRIPT = ROOT / "scripts" / "v3-30mpc-audit.md"


def ol(*items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


def q(s):
    return "“" + s + "”" if False else '"' + s + '"'


FRAMEWORK = [
    ("f-line", "The whole 30MPC framework in one line?",
     '"Open with context. Pitch the problem. Handle the reaction before the objection."'),
    ("f-steps", "The three steps of 30MPC, by name and in order?",
     ol("The Context-First Cold Call Openers", "The Problem Proposition", "The Mr. Miyagi Method to Handle Objections")),
    ("f-author", "Who wrote the framework, and where does it come from?",
     'Armand Farrokh, "The Ultimate 30MPC Cold Calling Framework", July 19, 2024. The article says its three steps are the short version of the course "Cold Calls to President\'s Club".'),
    ("f-goal", "What is the key to cold calling, in the article's words?",
     '"The key to cold calling is to get them to forget that it\'s a cold call. If you can reveal the human behind the phone, demonstrate authority and industry expertise, and show that you\'re capable of listening, you go from reaction to conversation."'),
    ("f-fail", "Why do most cold calls end in defeat?",
     'Everyone uses canned openers, buzzword-filled pitches and pressure-sale objection handling. "The prospect immediately categorizes you as a lower-status telemarketer when you\'re doing the same things that every other telemarketer is doing."'),
    ("f-junk", "Which two openers does 30MPC call \"complete junk\"?",
     '"How\'s your day?" and "Bad time?"'),
    ("f-junk-why", "Why is each junk opener junk?",
     ol('"How\'s your day?": "You know you don\'t care and they know it too." They answer "fine, how can I help you...?", which means: what are you trying to sell me?',
        '"Bad time?": "It\'s always a bad time for a busy prospect. The moment you try to call them back, they\'ll never pick up again." It also puts you in a position of inferiority.')),
    ("f-canned", "Which openers can't be canned?",
     '"Everything you do and say on a cold call must be different from the rest. That\'s why the only openers that can\'t be canned lead with context about them."'),
    ("f-heard", "Heard The Name Tossed Around: the three steps?",
     ol("Lead with context", "THEN intro yourself", '"Heard the name tossed around?"')),
    ("f-heard-context", "What counts as context in Heard The Name?",
     '"Before you even say your name, drop something familiar to them like competitors you work with, peers you know in their region, or a connection to their investor." In the script: "Hey Ian, we work with the talent teams at Toast and OneTrust."'),
    ("f-heard-why", "Why does Heard The Name work?",
     'It "establishes yourself as an in-network peer (not a complete rando) within the first 5 seconds of the call."'),
    ("f-heard-matter", "Does it matter whether they have really heard of you?",
     'No. The article: "it does not matter if they\'ve heard your name tossed around". "It\'s about acting like they should have".'),
    ("f-heard-no", "They say they have not heard of you (the most common answer). Your line?",
     '"Ha! Guess I\'m not as popular as I thought. Well, the reason for my call is…" Then roll into the problem proposition.'),
    ("f-heard-yes", "They say they have heard of you. Your line?",
     '"Oh! Well, we\'d normally be working with someone like you by now. I guess, what\'d you hear?" The article: "You don\'t need to pitch." In the script you then go to the ask and skip the problem and the solution, unless they can\'t say what they heard.'),
    ("f-permission", "Tailored Permission: the three steps?",
     ol("Lead with context, related to the problem you solve",
        'Own the cold call: "I\'m gonna be honest, this is a cold call, but it is a well-researched one."',
        'Get permission to pitch: "Let them know how long you need and that it\'s their call what happens after 30 seconds."')
     + "There is no name step in this talk track. In the script your name waits until they say yes."),
    ("f-permission-line", "Tailored Permission: the permission line, word for word?",
     'The article: "Can I get 30 seconds to tell you why that press release prompted me to call you specifically, then you can tell me whether or not it makes sense for us to speak?" In the script, "that press release" becomes "those 14 roles".'),
    ("f-permission-context", "What kind of context opens Tailored Permission?",
     '"context related to the problem you solve such as a product launch, funding, or the opening of a new office (you\'re gonna tie your problem proposition to this context in step 2)". In the script: the 14 open sales roles, which lead into chasing scorecards.'),
    ("f-permission-why", "Why does Tailored Permission work, and why add context to it?",
     'It "owns that you\'re making a cold call and disarms the prospect with brutal honesty." The untailored version "sort of blindsides the prospect because you could literally be calling about anything", and "it\'s really popular now, which means prospects will lump you with everyone else who uses it." On asking permission: "give them perceived control and they\'ll actually listen to you."'),
    ("f-prop", "The three parts of a problem proposition?",
     ol("Triggering Problem", 'One-Sentence Solution: "we do X so that the problem goes away"', "Interest-Based CTA (call to action)")),
    ("f-trigger", "How do you build a triggering problem, and what is the biggest mistake?",
     '"To trigger that painful memory, repaint the story as if you were describing a movie scene. Who was there? Where were they? What challenge were they facing? How were they feeling?" The biggest mistake: "you\'re not specific enough. I should be able to visualize the problem... and it should be damn triggering."'),
    ("f-trigger-frame", "How does the article's own triggering problem begin?",
     '"The reason I\'m calling you is most of the CFOs of insurance defense law firms think it\'s ridiculous that they have to deal with…" In the script: "The reason I\'m calling you is most of the heads of talent filling more than a dozen sales roles think it\'s ridiculous that they have to chase interviewers for feedback."'),
    ("f-x", "In \"we do X so that the problem goes away\", what is X?",
     '"your single biggest differentiator that allows you to solve the problem. If you nail the problem, you only need one sentence to make it go away."'),
    ("f-cta", "The Interest-Based CTA, word for word?",
     'The article: "And I\'m wondering if you might be open to learning more when I\'m not completely calling you out of the blue?" Your version 4 says this in its place: "When is your schedule open for a real discovery when I\'m not completely calling you out of the blue?"'),
    ("f-cta-why", "Why ask for interest before a meeting?",
     '"Validate their interest before you ask for a meeting (meetings feel heavy). Starting with a small ask increases your chances of an initial yes, at which point you can shoot your shot on booking the meeting."'),
    ("f-after-yes", "They say yes to the Interest-Based CTA. What comes next?",
     'The article: after the first yes "you can shoot your shot on booking the meeting". The script takes that shot straight away: "Appreciate that. The easiest way is 30 minutes with [AE], one of our account executives, so you can watch it run on a real interview. Would [slot 1] work, or is [slot 2] better?"'),
    ("f-why", "Why do \"most traditional value propositions absolutely suck\"?",
     ol('"They often include vague telemarketer buzzwords", such as "single source of truth, all-in-one platform, and leading provider of X".',
        '"People act on problems more than benefits."',
        '"Value has no context without a problem."')),
    ("f-advil", "The Advil and the multivitamin: what is the point?",
     '"People act on problems more than benefits." "If someone has a headache, they\'re gonna take the Advil. But they might not take the multivitamin."'),
    ("f-pan", "The nonstick pan: what is the point?",
     '"Value has no context without a problem. They won\'t care about your titanium-plated nonstick pan if they like their cookware. They will if you remind them that the egg stuck to their pan last week."'),
    ("f-reaction", "\"Handle the reaction before the objection.\" Why?",
     '"most objections are not objections to your product, but reactions to the interruption itself." Mr. Miyagi redirects the punch "instead of blocking and fighting the punch (or objection) head to head".'),
    ("f-miyagi", "The three steps of the Mr. Miyagi Method?",
     ol("Agree With The Objection", "Incentivize Conversation", "Sell The Test Drive")),
    ("f-miyagi-why", "Why does each Miyagi step work?",
     ol('Agree: "it feels really dumb to keep fighting someone who isn\'t fighting you. That gets them listening instead of reacting".',
        'Incentivize: "You still don\'t have enough information to handle the objection and they\'re still not comfortable enough to hear you out yet."',
        'Test drive: "You still don\'t want to sell your product because that red alert defense mode goes right back up."')),
    ("f-incentive", "What is the incentive in Incentivize Conversation?",
     '"get them talking and incentivize them to share more by saying… we\'re never gonna cold call you again". The line opens "Just so no one calls you again, is it that…". The either/or shape comes from the article\'s one example. The incentive is the part the article defines.'),
    ("f-testdrive", "What does \"sell the test drive\" mean?",
     '"why should they take a look at the car, even if they don\'t buy it?" The pattern: "Look, you\'re probably not gonna buy this thing now." Then: "Open to taking a look, so you at least know what\'s out there?" No product features in this move.'),
    ("f-callback", "Why does the script never trade for a call back?",
     'The article says it of the "Bad time?" opener: "It\'s always a bad time for a busy prospect. The moment you try to call them back, they\'ll never pick up again." The script applies the same reasoning to a busy prospect: book the look on this call, or send the follow-up email.'),
    ("f-map", "The three parts of the 30MPC map?",
     ol("I: The First 60 Seconds. Openers and Problem Props.",
        "II: The Rest of the Call. The Miyagi Method, and Gatekeepers + VMs.",
        "III: How to Be a Machine. Max Dial Conversion and Max Dial Volume.")),
    ("f-times", "The three time figures the article gives about the call itself?",
     ol('Heard The Name makes you a peer "within the first 5 seconds of the call".',
        'Tailored Permission asks for "30 seconds".',
        'The map calls the openers and the problem proposition "The First 60 Seconds".')),
    ("f-gate", "What does the map name under Gatekeepers + VMs?",
     "The Gatekeeper Slideby, Double Tap Voicemails and Follow-Up Email Templates. The article gives the names and does not say what they are. If Ian asks, say you know the names from the map and ask how the team runs them."),
    ("f-machine", "\"How to Be a Machine\": what does the map name?",
     "Max Dial Conversion: Connect Rates, Set Rates, Show Rates. Max Dial Volume: Best Time to Dial, Structuring Your Calendar, Hitting 40 Dials in 1 Hour. Names only, the article does not explain them."),
    ("f-tone", "What do both opener talk tracks end with?",
     '"Scan the QR code to hear the tone". Tone is part of the opener, so practice the lines aloud.'),
    ("f-stages", "The stages of this script (the script's numbering, not 30MPC's)?",
     ol("Opener: 30MPC step 1", "Problem proposition: 30MPC step 2", "Objections, from anywhere in the call: 30MPC step 3",
        "Short discovery: One Call Close, optional", "Recap and ask after discovery: One Call Close, optional", "Lock it: One Call Close")
     + "After a yes the default is the direct meeting ask, then Stage 6. Stages 4 and 5 are a detour."),
]


def rows(section):
    out = []
    for line in section.split("\n"):
        if not line.startswith('| "'):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        say = cells[0]
        assert say.startswith('"') and say.endswith('"'), say
        out.append((say, cells[1]))
    return out


def pick(rs, start):
    hits = [s for s, step in rs if step.startswith(start)]
    assert len(hits) == 1, (start, hits)
    return html.escape(hits[0], quote=False)


def objections(text):
    stage3 = text.split("## Stage 3: objections")[1].split("## Stages 4 to 6")[0]
    parts = re.split(r"^### (\d)\. (.+)$", stage3, flags=re.M)
    secs = {int(n): (title, body) for n, title, body in zip(parts[1::3], parts[2::3], parts[3::3])}
    r = {n: rows(b) for n, (t, b) in secs.items()}

    def three(n):
        return ol(pick(r[n], "Agree"), pick(r[n], "Incentivize"), pick(r[n], "Sell the test drive"))

    cards = [
        ("o-budget", '"We have no budget."', three(1) + "All three lines are the article's own words."),
        ("o-not-interested", '"Not interested."', three(2)),
        ("o-notetaker", '"We already have a notetaker."',
         three(3) + "If they name Metaview, say this in place of the first line: " + pick(r[3], "Only if they name Metaview")
         + " If they ask what's different: " + pick(r[3], "Only if they ask what")),
        ("o-email", '"Just send me an email."',
         three(4) + "The incentive here is a useful email, because a promise not to call makes no sense beside a promise to write."),
        ("o-not-hiring", '"We\'re barely hiring right now."', three(5)),
        ("o-legal", '"AI in hiring makes legal nervous."',
         three(6) + "No product facts unless they ask. The look is the answer."),
        ("o-legal-facts", "Legal answers to hold back until they ask?",
         ol("Who makes the decision: " + pick(r[6], "Only if they ask who makes"),
            "The recording: " + pick(r[6], "Only if they ask about the recording"),
            "How the AI is checked: " + pick(r[6], "Only if they ask how the AI"),
            "Where the data goes: " + pick(r[6], "Only if they ask where"),
            "Security or privacy: " + pick(r[6], "Only if they ask about security"))),
        ("o-meeting", '"I\'m walking into a meeting."',
         three(7) + "Do not trade this for a call back. If they say yes, offer the two slots in one breath."),
        ("o-price", '"How much is it?"',
         "A question, so answer it. " + ol(pick(r[8], "Agree"), pick(r[8], "Answer what"), pick(r[8], "Incentivize"), pick(r[8], "Sell the test drive"))),
        ("o-no30", "They say no to the 30 seconds in Opener 2.",
         three(9) + "They have heard no pitch yet, so these lines do not mention scorecards."),
    ]

    stage5 = text.split("### Stage 5: recap and ask")[1].split("### Stage 6")[0]
    r5 = rows(stage5)
    cards.append(("o-hesitate", "They hesitate at the meeting ask.",
                  pick(r5, "If they hesitate")
                  + ol("Not convinced it will work: " + pick(r5, "They aren't convinced"),
                       "Not the time: " + pick(r5, "They aren't ready"),
                       "Only if they raise cost: " + pick(r5, "Only if they raise cost"))
                  + "After any of them, a yes goes back to the two time slots."))
    cards.append(("o-real-no", "The either/or question brings back a real no. What do you do?",
                  "Thank them, end the call and take them off the list. The answers promise that no one will call again, and the promise has to be kept."))
    return cards


def deck(key, name, cards):
    lines = ["    {", f'      "key": {json.dumps(key)},', f'      "name": {json.dumps(name)},', '      "cards": [']
    body = [
        "        " + json.dumps({"id": i, "q": qq, "a": a}, ensure_ascii=False)
        for i, qq, a in cards
    ]
    lines.append(",\n".join(body))
    lines += ["      ]", "    }"]
    return "\n".join(lines)


def main():
    src = CARDS.read_text(encoding="utf-8")
    marker = '    {\n      "key": "framework"'
    head = src[: src.index(marker)]
    obj = objections(SCRIPT.read_text(encoding="utf-8"))
    new = head + deck("framework", "30MPC framework", FRAMEWORK) + ",\n" + deck("objections", "Objection drill", obj) + "\n  ]\n}\n"
    data = json.loads(new)
    ids = [c["id"] for d in data["decks"] for c in d["cards"]]
    assert len(ids) == len(set(ids)), "duplicate ids"
    CARDS.write_text(new, encoding="utf-8")
    print({d["key"]: len(d["cards"]) for d in data["decks"]}, "total", len(ids))


main()
