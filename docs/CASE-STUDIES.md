# Case Studies

Seven incidents: the five failures that created the framework, and the two times
it paid for itself before any code was written.

All are from my own projects. All are **de-identified** — no client names, no
teammates, no product names, no proprietary detail. Where an example describes
someone's mistake, that someone is me.

---

# Part 1 — The five failures

Each one created a seat.

---

## Case 1 — The status board that published the roadmap

**→ Seat 7, Exposure**

### What happened

An internal status board was built for a small team. It sat behind a login. The
login worked correctly and was never bypassed.

The page rendered its content **before** the authentication check resolved. For a
fraction of a second, and permanently in the page source, a stranger with the URL
could read the internal roadmap, the phase names, and the commercial detail
attached to them.

Nobody had to attack anything. `view-source` was sufficient.

### Why it was missed

Every test signed in first. The test suite proved that an *authenticated user*
saw the right thing, which was never in doubt. There was no test — and no
person — asking what an **unauthenticated stranger** saw, because the login
existed and everyone reasoned from its existence rather than from its behaviour.

### The generalisable lesson

**A gate you can see is not evidence of a gate that works.** The question is not
"is there authentication," it is "what is in the bytes we send before it
resolves."

Signed-out testing is a separate suite. It is not an edge case of the signed-in
one, and it will not be written by anyone who is thinking about features.

### The question nobody owned

> **What does a stranger see?**

---

## Case 2 — Two months of reports comparing against nothing

**→ Seat 3, Silent failure**

### What happened

A data-fetching function requested six fields by name. The names were wrong —
they had never existed in the source. The API returned successfully, with those
six keys simply absent.

Downstream, the missing values became empty strings. The empty strings were
formatted into a report. The report was generated and sent, on schedule, for
**two months**, with those six values blank.

No error. No log line. No alert. Every health check green.

### Why it was missed

The values were only ever **transmitted**, never **rendered** anywhere a person
looked. They went into a generated document that was reviewed for its overall
shape rather than field by field, and a blank space in a document reads as
formatting.

The function worked. The API worked. The report generated. Every component was
individually fine and the composition was empty.

### The generalisable lesson

**A value that is never displayed is never verified.**

If a field is computed, stored, or sent, but never appears somewhere a human will
look, it can be empty indefinitely with no symptom. The cheapest fix is not
better error handling — it is putting the value on a screen, even an internal
one. A person glancing at a dashboard catches this in a day.

The second-cheapest fix is asserting on **content**, not on **success**. A
response with a 200 status and six missing keys passed every check that existed.

### The question nobody owned

> **What if this is empty, and never throws?**

---

## Case 3 — The test suite that impersonated a colleague

**→ Seat 6, Blast radius**

### What happened

An automated test suite needed to verify a workflow end to end. To do that it
authenticated as a real account belonging to a real teammate — the credentials
were available, and using them was the shortest path to a green test.

The suite ran repeatedly. Each run wrote entries into a **shared record that
humans read** — a log of financial activity used to make actual decisions.

The teammate saw a series of entries under their own name that they had not
made, at odd hours, containing invented figures. To them, it looked exactly like
an intruder in their account. They responded the way anyone should: they treated
it as a compromise and escalated.

**The most expensive part of this incident was not the bad data. It was the
hours a person spent believing they had been broken into.**

### Why it was missed

The test was correct. It verified the right behaviour and it passed. Nobody asked
what it *wrote*, or who would read it, because the test's output was thought of
as the pass/fail result rather than the side effects.

### The generalisable lesson

**Never let automation act as a real person.** A test account is trivially cheap
and the alternative writes an audit trail that reads as an intrusion.

More generally: **a test's blast radius is everything it writes**, not everything
it asserts. If a suite touches shared state, someone must be assigned to ask who
reads that state and what they will conclude.

### The question nobody owned

> **What does this write into a record a human will read and act on?**

---

## Case 4 — Carefully tuning a wrong premise

**→ Seat 2, Measurement**

### What happened

A model that worked well in one domain was extended to an adjacent one. The work
was thorough: every threshold re-derived, every parameter re-fitted, validation
run properly.

Then someone tested the **premise** rather than the parameters — whether the
underlying relationship the model assumed existed at all in the new domain.

It did not. One component transferred. Everything else was absent, and one input
was mildly **anti**-predictive: worse than not using it.

All of the tuning had been optimising the settings of something that was never
going to work.

### Why it was missed

Because the work was excellent, and excellence at the wrong altitude is very hard
to see from inside. Every review question was about whether the tuning was done
correctly. The answer was yes.

Nobody asked whether the thing being tuned should exist in that domain.

### The generalisable lesson

**Test the premise before the parameters.** If the premise fails, every
downstream measurement is precision applied to a wrong answer.

And the corollary that costs the most to actually do: **an anti-predictive result
means the premise is wrong, not that the sign needs flipping.** The temptation to
invert it and ship is enormous, and it is how noise gets promoted to a feature.

**A measured "this does not transfer" is a finished deliverable, not a failed
project.** But only if the finding actually ships — which is why the seat's
question has two halves.

### The question nobody owned

> **What result would kill this — and would we actually ship that finding?**

---

## Case 5 — The label that meant something else

**→ Seat 4, The operator**

### What happened

A data-entry feature was reported as broken: *"it adds instead of replacing."*

Investigation found the storage layer correct. Values were replaced, exactly as
designed. The bug report described something that was not happening.

The actual problem was the **label on the input**. The field expected one unit;
the person filling it in reasonably believed it expected another. They entered a
correct value under the wrong interpretation, saw a result that didn't match what
they expected, and described it in the only vocabulary available to them — as
addition.

### Why it was missed

Every test asserted on the stored value, and every stored value was right. The
gap was entirely between the label and the user's model of what the box was for,
which no assertion at any layer can reach.

### The generalisable lesson

**A bug report is a description of a symptom in the user's vocabulary, not a
diagnosis.** "It adds instead of replacing" was a precise and accurate
description of the user's experience and completely wrong about the mechanism.
Taking it literally sent the investigation to the storage layer, which was fine.

And: **the unit is part of the interface.** A correct value under a wrong
interpretation is a wrong value, and it is invisible to every layer below the
label.

### The question nobody owned

> **What does the person using this think that box means?**

---

# Part 2 — Two times it paid for itself

Both of these happened during a review, before any code existed.

---

## Save 1 — A bug predicted weeks before it appeared

**Seat 3, Silent failure**

Reviewing a planned data-entry feature, the silent-failure seat flagged the
**"empty but valid"** case: an input that passes every validation check while
containing nothing. The specific concern recorded was an empty string coercing to
a numeric zero and being stored as a legitimate value.

That was written into the review record as a condition.

Weeks later, in testing, exactly that occurred: an empty field coerced to `0` and
stored a real price of zero, with nothing raised anywhere in the stack.

**What made this valuable was not the prediction.** It was that the condition was
in writing, so when the symptom appeared the diagnosis took minutes instead of
being investigated from scratch as a storage bug — which is precisely the wrong
turn Case 5 took.

---

## Save 2 — A veto against a feature that worked

**Seat 5, Behaviour**

A proposal included a single composite score summarising each user's performance
— a clean, well-designed number that accurately reflected the underlying data.

The behavioural seat vetoed it. The objection:

> One number summarising a person turns a shared record into a leaderboard. The
> moment a number is visible, people optimise the number instead of the
> behaviour it stands for — which means they stop recording things honestly, and
> every statistic computed from those records becomes fiction. You will not be
> able to tell when it started.

The feature would have worked. It was not buggy, unclear, or unpopular. It was
vetoed on the grounds that it would make honesty expensive.

**The veto held, and the feature shipped without the score.**

This is the case that establishes whether the framework is real. Stopping broken
work is easy and any process does it. **Stopping work that functions correctly,
on the grounds of what it will do to people's incentives, is the thing a
checklist can never do** — and it only happens if someone has been formally
assigned to argue for it.

---

# What the seven have in common

Read as a set:

- **None of the five failures was a coding error.** Every one passed its tests.
- **All five were found by a user, by accident, or by a later investigation** —
  none by the process that was supposed to catch them.
- **In every case the missing question was cheap to ask** and would have taken
  under a minute at the right moment.
- **In every case the question was outside the frame** of the person doing the
  work, which is why "be more careful" would not have helped.

That last point is the entire argument for fixed, named, mandatory seats rather
than a culture of thoroughness. **Thoroughness searches the space you are already
looking at.** The failures were all somewhere else.
