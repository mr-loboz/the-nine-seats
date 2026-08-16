# The Nine Seats

**A pre-build review with nine fixed perspectives. Each owns exactly one failure
mode. Each can stop the build.**

This is not a code review and it is not a checklist. It runs *before* the first
line is written, and it answers a different question.

> A checklist asks **did you do the thing.**
> This asks **should this exist, and what will it cost us when it's wrong.**

It came out of reviewing five expensive failures in my own work. I expected to
find carelessness. I found the opposite, and the same shape every time:

> The work was **competent.** It was **verified.** It was **reported
> confidently.** And it was wrong from an angle **nobody had been assigned to
> stand at.**

Not one of the five was a coding error. Every one was an **empty seat.** So the
seats became fixed, named, and mandatory.

---

## The nine

| # | Seat | Owns | Stops the build over |
|---|---|---|---|
| 1 | **Prior art** | What already exists — ours, and the world's | Rebuilding what we already own, or reinventing something with a known better public answer |
| 2 | **Measurement** | Whether the claims are true | A claim on screen that no measurement supports |
| 3 | **Silent failure** | Failures that return success forever | A failure mode that would be invisible to everyone for weeks |
| 4 | **The operator** | The actual human, on a bad day, on day 40 | It only works if the user is in a good mood |
| 5 | **Behaviour** | What the system rewards and punishes | It makes honesty expensive |
| 6 | **Blast radius** | What breaks that we aren't touching | An irreversible write, or a change where an addition would do |
| 7 | **Exposure** | What leaks, and to whom | *(absolute veto)* |
| 8 | **Claims** | What we assert, promise, and license | *(absolute veto)* |
| 9 | **Legibility** | Whether anyone can actually read it | It works and nobody can tell |

Each is deliberately narrow. **A seat that cares about everything cares about
nothing** — the fastest way to kill this framework is to let one seat become
"quality," at which point it stops catching anything specific.

Seats 7 and 8 hold absolute vetoes because their failures are the only ones on
this list that cannot be rolled back. You can ship a bad feature and remove it
next week. You cannot un-leak data or un-make a claim a customer relied on.

Full descriptions, including the exact questions each seat asks:
[`docs/THE-SEATS.md`](docs/THE-SEATS.md).

---

## The five failures that created it

Each one is a seat that didn't exist yet. Full write-ups in
[`docs/CASE-STUDIES.md`](docs/CASE-STUDIES.md).

| What happened | The question nobody owned | Seat created |
|---|---|---|
| A status board published internal roadmap detail to anyone who loaded the page, before login | *What does a stranger see?* | 7 — Exposure |
| A data-fetching function returned six field names that never existed. Every report for two months silently compared against nothing | *What if this is empty and never throws?* | 3 — Silent failure |
| An automated test suite authenticated as a real teammate and wrote fabricated entries into a shared audit log a human reads | *What does this write into a record a person will act on?* | 6 — Blast radius |
| A model was extended to a new domain with every threshold carefully tuned — and the underlying premise was wrong | *What result would kill this, and would we ship that finding?* | 2 — Measurement |
| A data-entry feature "added instead of replacing." The code was correct. The unit on the label wasn't | *What does the person using this think that box means?* | 4 — The operator |

Read those five as a set and the pattern is hard to miss: **every one of them was
found by a user, or by accident, weeks after it started.** None were found by
testing, because in each case the tests asserted the thing the author was already
thinking about.

---

## The rules that make it work

The seats are the visible part. The rules are what stop it degrading into a
meeting.

### State the null first

Before anything: **what result would mean we should not build this?** Written
down, agreed out loud, *before* anyone has an opinion to defend.

If you can't name one, you aren't building a system — you're decorating an
opinion, and no amount of review will fix that.

### The most inconvenient seat speaks first

Whichever objection is most annoying to hear right now goes before anyone has
fallen in love with the plan.

It is reliably seat 5 (behaviour) or seat 8 (claims), which is exactly why they
are the two that get skipped. An objection raised after the design is finished is
an obstacle. The same objection raised first is a requirement.

### Every seat speaks in writing, even to say "no concerns"

A silent seat is indistinguishable from an empty one — and empty seats caused all
five failures above.

"No concerns" costs eight seconds and creates a record. Six weeks later, when
something breaks, the difference between *we considered that and accepted it* and
*nobody looked* is the difference between a five-minute investigation and a
three-day one.

### The verdict is one of four, never a vibe

**Proceed** · **Proceed with conditions** · **Send it back** · **Do not build.**

Each with the reasoning attached, so it isn't re-litigated in three weeks by
someone who wasn't there.

"Proceed with conditions" is the most common and the most useful — it lets a good
idea move while the specific objection stays attached to it as a named condition
rather than evaporating into good intentions.

### Phase it, and name what you are NOT building

Every approved project ships in numbered phases: a named deliverable, how it will
be verified, and an explicit statement of what is out of scope.

That last line does the most work in the entire framework. **Scope creep is not
a discipline problem, it is a documentation gap** — things creep in because
nothing ever said they were out.

### When the decision-maker overrules the framework, the dissent stays in the record

Not to score points. So that if it goes wrong six weeks later, the investigation
starts from a **known accepted risk** instead of from zero.

A dissent is recorded with a **falsifiable test** attached: the specific
observation, with a date, that would prove the objection right.

> "I disagree with this" is noise.
> "I disagree, and if we see fewer than two of X by March 14th, that's the first
> variable to change" is an experiment with a scheduled read-out.

The second one is useful whether it turns out right or wrong. The first one is
only useful if you win.

---

## Two times it paid for itself before any code existed

**The silent-failure seat predicted a bug that appeared exactly as described.**
Reviewing a planned data-entry feature, it flagged the "empty but valid" case —
an input that passes validation while containing nothing. Weeks later, testing
found precisely that: an empty string coercing to `0` and storing a real price of
zero, with no error raised anywhere in the stack.

**The behavioural seat vetoed a feature that would have worked perfectly.** The
proposal included a single composite score summarising each user's performance.
The objection: one number summarising a person turns a shared record into a
leaderboard, and the moment a number is visible people optimise the number
instead of the behaviour it stands for — which means they stop recording things
honestly, and every statistic downstream becomes fiction.

The feature shipped without the score. **The veto held against a working
feature**, which is the only test of whether a veto is real.

---

## Run a review

```bash
python3 reference/review.py
```

No dependencies. Python 3.8+.

An interactive walkthrough that enforces the rules rather than just describing
them. It:

- makes you write the **null** before it will show you the seats,
- presents the seats with the **inconvenient ones first**,
- refuses to let a seat stay blank — "no concerns" is a valid answer and silence
  is not,
- collects any **dissent** and requires a falsifiable test with a date attached,
- and writes the whole thing out as a dated markdown record.

Run it with `--demo` to see a completed review without typing anything, or
`--blank` to print the empty template.

A paper template is in [`TEMPLATE.md`](TEMPLATE.md) if you'd rather fill it in
by hand. The tool exists because the rules are easy to agree with and easy to
skip, and the skipping is silent.

---

## When to use this — and when not to

**Worth it when** the thing is hard to reverse, touches something you don't own,
makes a claim to someone outside the team, changes what people are rewarded for,
or costs more than a day to build.

**Not worth it when** the change is additive, reversible in one command, and
visible immediately if wrong. Running a nine-seat review on a copy change is how
you teach everyone that the framework is theatre — and then it isn't available
when you need it.

The framework has one real failure mode of its own: **it becomes a ritual.**
The tell is a review where every seat says "no concerns" and the verdict is
always Proceed. That is not a well-designed project passing cleanly, it is a
review nobody is actually doing. When it happens, the fix is to cut the seats to
the three that have ever stopped anything in your context and rebuild from there.

---

## What transfers

Nothing here is specific to any domain. The failure modes it catches are the
ordinary failure modes of building anything that people use:

- Data that is missing but doesn't announce itself
- A metric that gets optimised instead of the outcome it stands for
- A process that only works when the person running it is having a good day
- A change that quietly breaks something nobody was looking at
- A claim that nobody checked before it went in front of a customer
- A leak of something you never decided to publish

The domain changes. **The empty seats don't.**

---

## Repo map

| Path | Contents |
|---|---|
| [`docs/THE-SEATS.md`](docs/THE-SEATS.md) | Each seat in full — what it asks, what it stops, how it fails |
| [`docs/CASE-STUDIES.md`](docs/CASE-STUDIES.md) | The five failures, and the two saves, in detail |
| [`docs/RUNNING-A-REVIEW.md`](docs/RUNNING-A-REVIEW.md) | The practical mechanics — solo, small team, timeboxing |
| [`TEMPLATE.md`](TEMPLATE.md) | Blank review record |
| [`reference/review.py`](reference/review.py) | Runnable interactive review |

---

## About this work

The framework, the case studies, and the tooling are mine. All examples are
drawn from my own projects and are **de-identified** — no client names, no
teammates, no product names, no proprietary detail. Where an example describes
someone else's mistake, that someone else is me.

**License:** MIT — see [`LICENSE`](LICENSE). Take it, rename the seats to match
your own failures, and delete the ones that have never caught anything.
