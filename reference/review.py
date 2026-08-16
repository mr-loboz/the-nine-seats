#!/usr/bin/env python3
"""
THE NINE SEATS — a runnable review.

The rules in this repo are easy to agree with and easy to skip, and the skipping
is silent. This tool enforces them instead of describing them:

  - it will not show you the seats until you have written the NULL
  - it presents the seats INCONVENIENT-FIRST, not in numbered order
  - it refuses to accept a blank seat ("no concerns" is valid, silence is not)
  - it requires conditions to be attached to the seat that raised them
  - it requires any DISSENT to carry a falsifiable test AND a date
  - it writes the whole thing out as a dated markdown record

Usage:
    python3 review.py            run a review interactively
    python3 review.py --demo     print a completed example, no input needed
    python3 review.py --blank    print the empty template

No dependencies. Python 3.8+.
"""

import sys
import datetime

# --------------------------------------------------------------------------
# THE SEATS
# --------------------------------------------------------------------------
# Ordered here INCONVENIENT-FIRST, which is the order they are asked in.
#
# The two absolute vetoes (exposure, claims) and the behavioural seat come
# first on purpose. They are the three that are most annoying to hear before
# you have built anything, which is exactly why they are the three that get
# skipped -- and an objection raised before the design is finished is a
# requirement, while the same objection raised afterwards is an obstacle.

SEATS = [
    (5, "Behaviour", None,
     "What does this reward, and what does it punish? Is there a number here "
     "that someone will optimise instead of the thing it stands for? Does it "
     "make honesty expensive?"),

    (8, "Claims", "ABSOLUTE VETO",
     "What exactly are we asserting, in the words a reader will see? Does every "
     "number carry a sample size and a date? What are we implying that we are "
     "not stating? What licence covers everything in this?"),

    (7, "Exposure", "ABSOLUTE VETO",
     "What does a stranger see -- not a logged-out user, a stranger with the "
     "URL? What is in the config, the logs, the error messages, the bundle, the "
     "commit history? If this were public tomorrow, what is the worst line?"),

    (2, "Measurement", None,
     "What is the claim, precisely, and what number supports it? What is the "
     "baseline? What result would kill this -- and would we ship that finding?"),

    (3, "Silent failure", None,
     "What if this is EMPTY BUT VALID? Is this value ever rendered where a "
     "human will see it? How long could this be broken before anyone noticed?"),

    (4, "The operator", None,
     "What does the person using this think that label means? Does it work when "
     "they are tired and rushed and doing it for the fortieth time?"),

    (6, "Blast radius", None,
     "What does this write to, and who else reads it? Is anything irreversible? "
     "Could an addition do the job instead of an edit? What is the rollback?"),

    (1, "Prior art", None,
     "Have we already built this, under another name? Is there a known public "
     "answer better than what we would produce?"),

    (9, "Legibility", None,
     "Can someone who was not in this conversation understand the output? Is "
     "there anything here that is only correct if you already know the answer?"),
]

VERDICTS = [
    ("PROCEED", "No conditions. Rare, and slightly suspicious if it is common."),
    ("PROCEED WITH CONDITIONS", "Approved with specific named conditions."),
    ("SEND IT BACK", "The idea is fine, this version is not."),
    ("DO NOT BUILD", "The premise does not survive."),
]

W = 74


def rule(ch="-"):
    print(ch * W)


def wrap(text, indent=3):
    """Minimal word wrap. Avoids a textwrap import for one function."""
    pad = " " * indent
    words, line, out = text.split(), "", []
    for word in words:
        if len(line) + len(word) + 1 > W - indent:
            out.append(pad + line)
            line = word
        else:
            line = (line + " " + word).strip()
    if line:
        out.append(pad + line)
    return "\n".join(out)


def ask(prompt, required=True):
    """Prompt until non-empty. Blank is the one answer not permitted."""
    while True:
        try:
            val = input(prompt).strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\nAbandoned. Nothing written.")
            sys.exit(1)
        if val or not required:
            return val
        print("   -- Blank is not an answer. Write 'no concerns' if that is "
              "the answer.")


def run():
    today = datetime.date.today().isoformat()

    rule("=")
    print("  THE NINE SEATS — review")
    print("  %s" % today)
    rule("=")
    print()

    name = ask("Project name: ")
    print()

    # ---- the null, before anything -------------------------------------
    rule()
    print("STEP 0 — THE NULL")
    print()
    print(wrap("What result would mean we should NOT build this? One sentence, "
               "with a number and a date if it can have one."))
    print()
    print(wrap("This comes first because after the work exists it is "
               "unanswerable -- by then everyone involved needs the answer to "
               "be favourable.", 3))
    print()
    null = ask("   NULL: ")
    readout = ask("   Read-out date (YYYY-MM-DD): ")
    print()

    proposal = ask("One-line description of the proposal: ")
    print()

    # ---- the seats ------------------------------------------------------
    rule()
    print("THE SEATS — inconvenient first, not in numbered order")
    print()
    print(wrap("Every seat answers. 'No concerns' is valid. Blank is not -- a "
               "silent seat and an empty seat look identical in the record six "
               "weeks from now."))
    print()

    answers = []
    for num, seat, veto, question in SEATS:
        rule()
        tag = "  [%s]" % veto if veto else ""
        print("SEAT %d — %s%s" % (num, seat.upper(), tag))
        print()
        print(wrap(question))
        print()
        ans = ask("   > ")
        answers.append((num, seat, veto, ans))
        print()

    # ---- verdict --------------------------------------------------------
    rule()
    print("THE VERDICT")
    print()
    for i, (v, desc) in enumerate(VERDICTS, 1):
        print("   %d. %-24s %s" % (i, v, desc))
    print()
    while True:
        choice = ask("   Choose 1-4: ")
        if choice in ("1", "2", "3", "4"):
            verdict = VERDICTS[int(choice) - 1][0]
            break
        print("   -- 1, 2, 3 or 4.")
    reasoning = ask("   Reasoning (so it is not re-litigated in three weeks): ")
    print()

    # ---- conditions -----------------------------------------------------
    conditions = []
    if verdict == "PROCEED WITH CONDITIONS":
        print(wrap("Conditions must be CHECKABLE. 'Be careful with the data' is "
                   "not a condition. Blank line to finish."))
        print()
        while True:
            c = ask("   Condition (blank to finish): ", required=False)
            if not c:
                break
            s = ask("      Which seat raised it? (number): ")
            conditions.append((c, s))
        print()

    # ---- not building ---------------------------------------------------
    rule()
    print("WHAT YOU ARE NOT BUILDING")
    print()
    print(wrap("The line that does the most work. Scope creep is not a "
               "discipline problem, it is a documentation gap -- things creep "
               "in because nothing ever said they were out."))
    print()
    not_building = []
    while True:
        nb = ask("   Out of scope (blank to finish): ", required=False)
        if not nb:
            break
        not_building.append(nb)
    if not not_building:
        print()
        print(wrap("   Nothing listed. That is allowed, and it is the single "
                   "most common reason a review stops helping after week three.",
                   0))
    print()

    # ---- dissent --------------------------------------------------------
    rule()
    print("DISSENT")
    print()
    print(wrap("Did the decision-maker overrule a seat? That is their right. "
               "The dissent stays in the record so that if it goes wrong, the "
               "investigation starts from a known accepted risk instead of "
               "from zero."))
    print()
    dissents = []
    while True:
        d = ask("   Seat number that was overruled (blank if none): ",
                required=False)
        if not d:
            break
        obj = ask("      The objection: ")
        ruled = ask("      What was decided instead: ")
        print()
        print(wrap("A dissent without a falsifiable test is just a complaint. "
                   "Name the specific observation that would prove the "
                   "objection right, and the date you will look.", 6))
        print()
        test = ask("      Falsifiable test: ")
        date = ask("      Test date (YYYY-MM-DD): ")
        dissents.append((d, obj, ruled, test, date))
        print()

    # ---- write the record ----------------------------------------------
    out = render(today, name, null, readout, proposal, answers, verdict,
                 reasoning, conditions, not_building, dissents)

    fname = "REVIEW-%s-%s.md" % (today, name.lower().replace(" ", "-"))
    with open(fname, "w") as f:
        f.write(out)

    print()
    rule("=")
    print("  Written: %s" % fname)
    print("  VERDICT: %s" % verdict)
    if dissents:
        print("  %d dissent(s) on the record, with dated tests." % len(dissents))
    rule("=")


def render(today, name, null, readout, proposal, answers, verdict, reasoning,
           conditions, not_building, dissents):
    L = []
    L.append("# REVIEW — %s\n" % name)
    L.append("**Date:** %s  " % today)
    L.append("**Framework:** [the-nine-seats]"
             "(https://github.com/mr-loboz/the-nine-seats)\n")
    L.append("---\n")
    L.append("## THE NULL\n")
    L.append("> %s\n" % null)
    L.append("**Read-out date:** %s\n" % readout)
    L.append("---\n")
    L.append("## THE PROPOSAL\n")
    L.append("%s\n" % proposal)
    L.append("---\n")
    L.append("## THE SEATS\n")
    L.append("*Asked inconvenient-first. Every seat answered.*\n")
    for num, seat, veto, ans in answers:
        tag = " *(%s)*" % veto if veto else ""
        L.append("### %d — %s%s\n" % (num, seat, tag))
        L.append("%s\n" % ans)
    L.append("---\n")
    L.append("## VERDICT\n")
    L.append("**%s**\n" % verdict)
    L.append("%s\n" % reasoning)
    if conditions:
        L.append("### Conditions\n")
        for i, (c, s) in enumerate(conditions, 1):
            L.append("%d. %s — *seat %s*" % (i, c, s))
        L.append("")
    if not_building:
        L.append("### 🔴 NOT BUILDING\n")
        for nb in not_building:
            L.append("- %s" % nb)
        L.append("")
    if dissents:
        L.append("---\n")
        L.append("## DISSENT\n")
        for i, (d, obj, ruled, test, date) in enumerate(dissents, 1):
            L.append("### Dissent %d — seat %s\n" % (i, d))
            L.append("**The objection:** %s  " % obj)
            L.append("**The ruling:** %s  " % ruled)
            L.append("**Falsifiable test:** %s  " % test)
            L.append("**Test date:** %s\n" % date)
    return "\n".join(L) + "\n"


# --------------------------------------------------------------------------
# DEMO — a completed review, so the shape is visible without typing anything
# --------------------------------------------------------------------------

DEMO_ANSWERS = {
    5: "CONCERN. The proposal includes a single composite score per user. One "
       "number summarising a person turns a shared record into a leaderboard, "
       "and the moment it is visible people optimise the number instead of the "
       "behaviour it stands for -- which means they stop logging honestly and "
       "every statistic downstream becomes fiction. VETO the score. Ship the "
       "rest.",
    8: "The page states 'used by our team since March'. That is true and "
       "checkable. No performance figures, no outcome claims. All icons are "
       "MIT-licensed. No concerns beyond keeping the claim in that shape.",
    7: "CONCERN. The board renders content before the auth check resolves, so "
       "the roadmap is in the page source for a stranger with the URL. This is "
       "the exact failure from case study 1. Condition: a signed-out test suite "
       "asserting on response BYTES, not on the rendered view.",
    2: "The claim is 'this reduces duplicate entries'. Currently unmeasured. "
       "Baseline duplicate rate must be captured BEFORE launch or the claim is "
       "untestable forever. Null: if duplicates do not fall by launch+30 days, "
       "the premise is wrong.",
    3: "The daily total is computed and stored but never displayed anywhere. "
       "That is the case-study-2 shape exactly -- it could be zero for two "
       "months with no symptom. Condition: render it on the internal dashboard, "
       "even ugly.",
    4: "The entry field is labelled 'amount' and the system expects a delta. "
       "Users will enter a total. That is case study 5 verbatim. Change the "
       "label to state the unit, or accept the total and compute the delta.",
    6: "Writes to the shared activity log, which humans read and act on. "
       "Condition: no automated process may write to it under a real user's "
       "identity -- tests use a dedicated account. Additive writes only, no "
       "edits to existing rows.",
    1: "No concerns. Checked the internal tooling; nothing overlaps. The "
       "obvious off-the-shelf option does not support the shared-record case.",
    9: "The summary view is dense and the most important number is the "
       "smallest one on the page. Not a blocker. Fix before external use.",
}


def demo():
    today = datetime.date.today().isoformat()
    answers = [(n, s, v, DEMO_ANSWERS[n]) for n, s, v, _ in SEATS]
    out = render(
        today,
        "Shared activity board",
        "If duplicate entries do not fall by at least half within 30 days of "
        "launch, the premise is wrong and this is removed rather than iterated.",
        "launch + 30 days",
        "A shared board where a small team logs daily activity, replacing a "
        "spreadsheet that three people edit simultaneously.",
        answers,
        "PROCEED WITH CONDITIONS",
        "The core is sound and the null is measurable. Three conditions, one "
        "of which is a veto that removes a planned feature.",
        [("Remove the composite per-user score entirely. Ship the underlying "
          "records without it.", "5"),
         ("Signed-out test suite asserting on response bytes before launch.",
          "7"),
         ("Capture baseline duplicate rate BEFORE launch, or the claim is "
          "untestable forever.", "2"),
         ("Render the stored daily total somewhere a human looks.", "3"),
         ("No automated process writes to the shared log as a real user.",
          "6")],
        ["Any cross-team rollout. This is one team, one board.",
         "Historical import. Starts empty.",
         "Mobile. Desktop only until the null reads out."],
        [("9", "The summary view buries the most important number.",
          "Ship anyway; fix before any external use.",
          "If two of the five pilot users cannot state the current total "
          "unprompted when asked, the layout is the problem, not the data.",
          "launch + 14 days")],
    )
    print(out)


BLANK_NOTE = """\
The blank template lives in TEMPLATE.md at the root of this repo.

    python3 review.py --demo    a completed example
    python3 review.py           run one interactively
"""


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "--demo":
        demo()
    elif arg == "--blank":
        print(BLANK_NOTE)
    else:
        run()
