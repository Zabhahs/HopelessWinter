import pathlib

p = pathlib.Path(__file__).parent / "v5_stage3.md"
t = p.read_text()


def rep(old, new):
    global t
    assert t.count(old) == 1, (old[:50], t.count(old))
    t = t.replace(old, new)


rep("Jump here from anywhere in the call. Each answer makes the three Miyagi moves",
    "Jump here from anywhere in the call. Each answer but Shahbaz's answer 4 makes the three Miyagi moves")
rep("""Version 5 adds a dig question to answers 1, 2, 3, 5 and 6. Ask it after they answer the either/or and before the look. The article says that at this point "you still don't have enough information to handle the objection", and it gives no words for a second question, so each dig question is written fresh. Answers 4, 7, 8 and 9 have none, because there Ian is leaving, asking a question, or has heard no pitch.""",
    """Version 5 adds a dig question to answers 1, 2, 3, 5 and 6. Ask it after they answer the either/or and before the look. The dig question is this script's own fourth move. The article goes from their answer straight to the test drive, so each dig question is written fresh and tagged **[New]**. Answers 7, 8 and 9 have none, because there Ian is leaving, asking a question, or has heard no pitch. Answer 4 has none because Shahbaz's answer takes the place of the moves.""")
rep("| Incentivize conversation, on B | **[30MPC]** adapted the same way, the two reasons are **[New]** |",
    "| Incentivize conversation, on B | **[30MPC]** adapted the same way, the two reasons are **[New]**. Trigger from the request. |")
rep("| Incentivize conversation, on C | **[30MPC]** adapted the same way, the two reasons are **[New]** |",
    "| Incentivize conversation, on C | **[30MPC]** adapted the same way, the two reasons are **[New]**. Trigger from the request. |")
rep('how many get a phone screen?" | Dig, on B | **[New]** |', 'how many get a phone screen?" | Dig, on B | **[New]**, trigger from the request |')
rep("But if first screens ever come up for review,", "But if first screens ever turn into a bottleneck,")
rep("But if candidate checks ever come up for review,", "But if a fake candidate ever gets through,")
rep("| Only if they ask what's different |", "| Only if they ask what's different, on A |")
rep("The fact file does not say that notetakers lack an ATS integration. Find out which notetaker Ian's team uses before leaning on that half of the line.",
    'The article also warns that "vague telemarketer buzzwords" such as "all-in-one platform" "trigger every telemarketer alarm". '
    "The fact file does not say that notetakers lack an ATS integration. Against Metaview it credits BrightHire only with deeper Workday, "
    "SmartRecruiters and iCIMS support, and Ian is on Greenhouse. Leave out the ATS half if Ian names Metaview, and find out which notetaker "
    "the team uses before leaning on it at all.")
rep("""Send the follow-up email before dialing, so that "already sent it" is true. If it has not gone out, use the three rows below, which are version 3's answer.""",
    """Shahbaz's answer skips the Agree and Incentivize moves and asks for time before Ian has shown interest. The article says "Validate their interest before you ask for a meeting (meetings feel heavy)", so the answer departs from it.

An email has to go out before the dial, or "already sent it" is not true. The follow-up email in this script opens "I left a voicemail", so the pre-call email needs that sentence taken out and a link to [AE]'s calendar added. If no email has gone out, use the rows below, which are version 3's answer.""")
rep("""| Incentivize conversation, with a substitute incentive | **[New]**. The incentive here is a useful email. "No one calls you again" makes no sense beside a promise to write. |""",
    """| Incentivize conversation, with a substitute incentive, on A and B | **[New]**. The incentive here is a useful email. "No one calls you again" makes no sense beside a promise to write. |
| "Just so I don't send you a brochure, is it the fake candidate checks you'd want to read about, or more the interview side, the scorecards and feedback?" | Incentivize conversation, with a substitute incentive, on C | **[New]**, the same shape as the row above |""")
p.write_text(t)
print("stage 3 patched")
