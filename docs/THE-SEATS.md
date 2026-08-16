# The Seats

Each seat in full. What it asks, what it stops, and how it fails when it goes
wrong.

Seats are listed in their canonical order. **That is not the order they speak
in** — see [`RUNNING-A-REVIEW.md`](RUNNING-A-REVIEW.md).

---

## 1 — Prior art

**Owns:** what already exists, both inside the organisation and outside it.

**Asks:**
- Have we already built this? Under a different name, by someone who has left?
- Is there a known public answer to this problem that is better than what we'd
  produce?
- Who has tried this and failed, and do we know why?
- If we're deliberately rebuilding something, what specifically is wrong with the
  existing one?

**Stops the build over:** rebuilding what we already own, or reinventing
something with a well-known better answer.

**How it fails:** it becomes a reason never to build anything, because something
vaguely similar always exists. The seat's job is to make the comparison explicit,
not to win it. "Yes, and here is why ours is different" is a complete answer.

---

## 2 — Measurement

**Owns:** whether the claims are true, and whether the method could tell.

**Asks:**
- What is the claim, precisely? What number supports it?
- What's the sample size, and the baseline it's being compared against?
- **What result would kill this?** Would we ship that finding?
- If this is measured against itself, what stops the measurement from flattering
  it?
- Is this a real effect or the best of many attempts?

**Stops the build over:** a claim on screen that no measurement supports.

**The question that matters most** is the null: *what result would mean we should
not do this.* Asked before the work, it costs nothing. Asked after, it is
unanswerable, because by then everyone involved needs the answer to be favourable.

**How it fails:** it demands rigour proportional to the seat's interest rather
than the decision's stakes, and a two-day build acquires a two-week validation
plan.

---

## 3 — Silent failure

**Owns:** failures that return success, forever.

**Asks:**
- What if this is **empty but valid**? Not malformed — empty, and passing every
  check.
- What if the upstream source changes a field name? Do we find out, or do we get
  zeros?
- What happens when this returns nothing? Does anything anywhere raise, log, or
  visibly change?
- **Is this value ever rendered where a human will see it?** If it is only ever
  written or transmitted, it can be wrong indefinitely with no symptom.
- How long could this be broken before anyone noticed?

**Stops the build over:** a failure mode that would be invisible to everyone for
weeks.

**The sharpest single question in the framework** is the render one. A value
that is computed and stored but never displayed has no natural verification. One
case in [`CASE-STUDIES.md`](CASE-STUDIES.md) ran empty for two months for exactly
this reason, and the fix was not better error handling — it was putting the value
on a screen.

**How it fails:** it produces defensive code everywhere and a system where every
function validates its inputs three times. The correct output of this seat is
usually **one assertion in one place**, not armour.

---

## 4 — The operator

**Owns:** the actual human who will use this. On a bad day. On day 40.

**Asks:**
- What does the person using this think that label means? Not what does it mean —
  what do **they** think it means.
- Does this work when they're tired, rushed, and doing it for the fortieth time?
- What is the failure mode of a *correct* use by someone who misread it?
- Does it require them to remember something? What happens when they don't?
- Would they still use this in month three, or is it a thing they'll route around?

**Stops the build over:** it only works if the user is in a good mood.

**Day 40 is the load-bearing part.** Almost everything survives day one, when
attention is high and the thing is new. The failures show up when it has become
routine — and routine is when it will actually be used.

**How it fails:** it turns into taste. The seat is about *predictable human
behaviour under load*, not about whether the button is in the right place.

---

## 5 — Behaviour

**Owns:** what the system rewards and what it punishes.

**Asks:**
- What behaviour does this make cheaper? What does it make more expensive?
- Is there a number here that someone will optimise instead of the thing it
  stands for?
- **Does it make honesty expensive?** Does anyone have a reason to record
  something inaccurately once this exists?
- If this is visible to more than one person, does it become a competition? Is
  that what we want?
- What does someone do when their number looks bad?

**Stops the build over:** it makes honesty expensive.

**The most-skipped seat, and the one with the worst failure mode**, because
incentive damage is slow, invisible, and permanent. By the time you can see it in
the data, the data has been fiction for months.

Almost every instance is the same shape: **a summary number attached to a
person.** Once it exists, it is optimised. Once it is optimised, everything
computed from the underlying records is wrong, and there is no way to tell how
long that has been true.

**How it fails:** it objects to all measurement of people, which makes it easy to
overrule and then stops being consulted. The distinction it must hold is between
measuring **what happened** and scoring **who someone is.**

---

## 6 — Blast radius

**Owns:** what breaks that we aren't touching.

**Asks:**
- What does this write to? Who else reads that?
- Is anything here irreversible? Could an addition do the job instead of an edit?
- What has to be true elsewhere for this to be safe?
- If this runs twice, or runs at the wrong time, what happens?
- **What does this write into a record a human will later read and act on?**
- What is the rollback, specifically, and has anyone performed it?

**Stops the build over:** an irreversible write, or a change where an addition
would do.

**The default it enforces:** *additive over destructive.* Add a new field rather
than change an existing one. Write a new row rather than update one. Ship the new
path alongside the old. It costs a little clutter and it converts a class of
catastrophic mistakes into a class of untidy ones.

**How it fails:** everything becomes append-only and nothing is ever cleaned up.
The seat should be loudest on writes that leave the system and quietest on
internal state.

---

## 7 — Exposure *(absolute veto)*

**Owns:** what leaks, and to whom.

**Asks:**
- **What does a stranger see?** Not a logged-out user — a stranger with the URL.
- What's in the config, the environment, the logs, the error messages, the
  bundle, the commit history?
- Is anything here derived from data we're licensed to *view* rather than
  *redistribute*?
- Whose name, whose data, whose internal detail is in this, and did they agree?
- If this were public tomorrow, what is the worst line in it?

**Stops the build over:** anything. **This seat has an absolute veto.**

**Why absolute:** exposure is one of only two failures on this list that cannot
be rolled back. A shipped bad feature can be removed next week. Leaked data has
been copied, indexed, and cached, and no subsequent action retrieves it.

**How it fails:** it treats all exposure as equal and blocks ordinary work over
theoretical risk. The seat needs to distinguish *irreversible* from *embarrassing*
and spend its veto only on the first.

---

## 8 — Claims *(absolute veto)*

**Owns:** what we assert, promise, imply, and license.

**Asks:**
- What are we claiming, in the exact words a reader will see?
- Is every number attributable to a measurement, with its sample size and date?
- What are we implying that we aren't stating? What would a reasonable person
  conclude?
- What licence covers every asset, dependency, dataset, and font in this?
- Who is accountable if this claim is wrong — and does the person making it have
  a role that makes it more binding than it looks?

**Stops the build over:** anything. **This seat has an absolute veto.**

**Why absolute:** a claim someone relied on cannot be unmade. Corrections reach a
fraction of the people the original reached, and the reliance already happened.

**The most useful habit this seat installs:** attaching a **sample size and a
date** to every published number, permanently. It makes overclaiming visibly
awkward, which is more effective than a policy about it.

**How it fails:** it hedges everything into meaninglessness. A claim with all the
qualifiers is not more honest than a specific claim with its sample size — it is
just harder to check.

---

## 9 — Legibility

**Owns:** whether anyone can actually read it.

**Asks:**
- Can someone who wasn't in this conversation understand the output?
- Is the most important thing the most prominent thing?
- What does this look like at the smallest size it will be seen at? On the worst
  screen?
- **Is there anything here that is only correct if you already know the answer?**
- Six months from now, will the person maintaining this understand why?

**Stops the build over:** it works and nobody can tell.

**Underrated because its failures don't look like failures.** A correct system
that nobody can read produces no errors, no alerts, and no complaints — it
produces quiet non-adoption, and the post-mortem records it as "users didn't want
it."

**How it fails:** it becomes a style argument. The test is not whether it looks
good, it is whether a specific named person who wasn't in the room can act on it.

---

## Choosing your own nine

These nine are mine. They exist because these are the failures **I** actually
had, and the framework works because each seat is anchored to a real incident
someone can describe.

If you adopt this, the honest version is:

1. Write down the last five things that went wrong and cost real time.
2. For each, name the **question nobody owned.**
3. Those are your seats. There may be four of them, or eleven.
4. Delete any seat that has never stopped anything after a year.

**A borrowed seat with no scar behind it will be answered with "no concerns"
every time** — and a seat that always says "no concerns" is training everyone
that the review is theatre.
