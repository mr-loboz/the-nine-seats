# Running a Review

The practical mechanics. This is the part that determines whether the framework
survives contact with a normal week.

---

## Before you start: is this worth a review?

**Run one when the thing is:**
- hard to reverse, or
- touching something you don't own, or
- making a claim to someone outside the team, or
- changing what people are rewarded for, or
- more than about a day of work.

**Don't run one when** the change is additive, reversible in one command, and
visibly wrong immediately if it's wrong.

This gate matters more than any seat. **Running a nine-seat review on a copy
change teaches everyone that the framework is theatre**, and then it isn't
available when something actually needs it.

---

## The sequence

### 0. Write the null — before anything else

> **What result would mean we should not build this?**

One sentence. Written down. Agreed before anyone has an opinion to defend.

If you cannot name one, stop. You are not building a system, you are decorating
an opinion, and the review will simply ratify it.

The null is also the thing you check against later, which is why it needs a
**number and a date** if it can have one:

- ❌ "If this doesn't help users, we'll reconsider."
- ✅ "If fewer than 3 of the 20 pilot users open it twice in the first month, the
  premise is wrong and we remove it. Read-out March 14."

### 1. Order the seats — inconvenient first

Do **not** go 1 through 9.

Before you start, ask: **which objection is the most annoying to hear right
now?** That seat goes first. It is reliably seat 5 (behaviour) or seat 8
(claims).

The reason is not fairness. An objection raised **before** the design is
finished is a requirement. The same objection raised **after** is an obstacle,
and it will lose — not because it's wrong, but because by then there is a design
to defend and a sunk cost to protect.

### 2. Every seat speaks, in writing

Including — especially — the ones with nothing to say. **"No concerns" is a
valid answer. Silence is not.**

A silent seat and an empty seat look identical in the record, and empty seats
caused all five failures in [`CASE-STUDIES.md`](CASE-STUDIES.md).

"No concerns" costs eight seconds. Six weeks later it is the difference between
*we considered that and accepted it* and *nobody looked*, which is the difference
between a five-minute investigation and a three-day one.

### 3. Verdict — one of four

| Verdict | Means |
|---|---|
| **Proceed** | No conditions. Rare, and slightly suspicious if it's common. |
| **Proceed with conditions** | Approved, with specific named conditions attached. The most common and most useful outcome. |
| **Send it back** | The idea is fine, this version isn't. Name what has to change. |
| **Do not build** | The premise doesn't survive. Say why, so it isn't proposed again in six weeks. |

Never a vibe, never a score. Each with reasoning attached.

**Conditions must be checkable.** "Be careful with the data" is not a condition.
"No value is written to the shared log by any automated process; tests use a
dedicated account" is.

### 4. Phase it, and name what you are NOT building

Numbered phases. Each with a named deliverable and how it will be verified.

Then, explicitly: **what is out of scope.**

That last line does the most work in the framework. Scope creep is not a
discipline problem, it is a documentation gap — things creep in because nothing
ever said they were out, and adding them feels like helpfulness rather than
change.

### 5. Record dissent with a falsifiable test

When the decision-maker overrules a seat — which is their right, and should
happen — the dissent goes in the record with a **specific observation and a
date** that would prove the objection right.

> "I disagree with this" is noise.
>
> "I disagree. If we see fewer than two screening calls by October 14, that's the
> first variable to change, before anything else." is an experiment with a
> scheduled read-out.

The second is useful whether it turns out right or wrong. The first is only
useful if you win.

**This is not for scoring points.** It is so that if it goes wrong six weeks
later, the investigation starts from a known accepted risk instead of from zero.

---

## Timeboxing

| Scope | Time | Shape |
|---|---|---|
| Small change with one risky edge | **15 min** | Null + the 3 seats that plausibly apply + verdict |
| Normal feature | **45 min** | Null + all 9, one or two lines each + verdict + phases |
| Something hard to reverse | **90 min+** | Full record, phased, dissents documented |

Nine seats at 45 minutes is **five minutes each**, and most will be one line.
The seats that matter announce themselves quickly. If a seat is taking twenty
minutes, that is the finding — write it down and keep going rather than trying to
resolve it in the room.

---

## Running it solo

Most of my reviews are solo. It works, with one adjustment.

**Write each seat's answer before reading the next seat's question.** The failure
mode of a solo review is answering all nine from a single mental stance —
producing nine restatements of what you already thought, which is exactly the
condition that caused the original five failures.

The mechanical fix: write the seat's name, write its question **verbatim** from
[`THE-SEATS.md`](THE-SEATS.md), then answer it. The verbatim step feels
bureaucratic and is the part that works — reading the question in someone else's
words is the closest a solo reviewer gets to a second person.

`reference/review.py` exists for this reason. It shows one seat at a time and
will not let you skip one.

**Solo reviews should be more conservative on seats 7 and 8**, because there is
no one to catch you. If exposure or claims produces even a flicker of unease
alone, treat it as a stop and get a second person before proceeding.

---

## Running it with a team

**Assign seats to people, and rotate.** Fixed assignment produces the person who
always objects to everything, who then gets discounted.

**The person who proposed the thing does not hold a veto seat.** They can hold
seats 1, 2, 3, 4, 6 or 9. Not 7 or 8.

**No seat may be answered by consensus.** One named person owns each seat and
writes its answer. A seat answered by the room is a seat nobody owns, which is
the exact failure the framework exists to prevent.

**Let the inconvenient seat finish before anyone responds.** It goes first
specifically so it can be heard without a defence already forming, and that only
works if nobody interrupts it.

---

## The framework's own failure mode

**It becomes a ritual.**

The tell is a review where every seat says "no concerns" and the verdict is
always Proceed. That is not a well-designed project passing cleanly. That is a
review nobody is doing.

Three symptoms, in order of severity:

1. Seats are answered in canonical order. (Nobody asked which one was
   inconvenient.)
2. Answers are generic — "no security concerns" rather than a specific thing that
   was checked.
3. No review in the last ten has changed anything.

The fix is **not** more discipline. It is to cut the seats down to the three that
have actually stopped something in your context, run those properly, and rebuild
from there.

**A borrowed seat with no scar behind it will be answered with "no concerns"
every time.** See the last section of [`THE-SEATS.md`](THE-SEATS.md) for how to
derive your own from your own failures.

---

## Keeping the record

Reviews are worth writing down and worth keeping somewhere searchable.

The value is not the individual review. It is that after ten of them you can ask
**which seat has ever stopped anything** — which tells you which seats are real
in your context and which you inherited from someone else's failures.

That question is also the only honest way to decide when to delete one.
