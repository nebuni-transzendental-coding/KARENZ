# KARENZ

**Type:** research artifact · not an application
**Status:** 6/6 falsifiers confirmed · 0 invariant violations in 2000 runs · each of 6 invariants caught when broken on purpose · open world: 5/5 predictions, holds under attribution only (`python3 karenz.py falsifiziere`, `python3 karenz.py beweise`, `python3 offene_welt.py`, 2026-12-03)
**Runs:** `python3 karenz.py demo` — no dependencies, standard library only, Python 3.12
**Not included:** Turing completeness, concurrency, time, security/access control, novelty claim

[![test](https://github.com/nebuni-transzendental-coding/KARENZ/actions/workflows/test.yml/badge.svg)](https://github.com/nebuni-transzendental-coding/KARENZ/actions/workflows/test.yml)

This repository claims nothing about maturity in the sense of product quality. The
premise is a deliberate stipulation, chosen because it forces a move no engineer
would make for expediency.

---

**A substrate in which readability is paid for exclusively with work that
contributes nothing to the value being read.**

Four German words appear below and stay German throughout, because they carry the
thesis rather than the mechanics: **karenz** (the waiting period after which a
claim arises — here the reading threshold), **reife** (ripeness — the counter of
foreign steps), **kegel** (the dependency cone), and **unreif**, which the program
prints for a value that is not yet readable. A fifth, **ballast**, is the same word
in English. The three nouns stay German as nouns; in compounds the English gloss is
used — *cone-disjoint*, *cone-foreign*. The command names and program files are German
too, and glossed where they appear (*Getting started*).

```
$ python3 karenz.py demo

D1  naiv.krz                     42
D2  optimiert.krz                unreif (reife 0 / karenz 3)
D3  mehr_muehe.krz               unreif (reife 0 / karenz 104)
D4  duplikat.krz                 42   |   q: unreif (reife 0 / karenz 3)     [leak 6.1]
D5  optimiert.krz --herzschlag   42                                          [break 6.4]
```

Five lines, one call, under a minute. Two things about it are unexpected:

* **D1 against D2.** Removing dead code — the most self-evident transformation
  there is — takes away the program's ability to print its own result. The same
  computation, the same result, only the ballast is missing.
* **D2 against D3.** A hundred extra steps, all of them working *on the value
  itself*, do not make it more readable but strictly less readable. Effort on the
  target is antimonotone. That is exactly what separates KARENZ from
  ~~every proof-of-work, quota and scheduler gate~~ proof-of-work and quota, in
  which more work always brings the target closer. *Correction (2026-10-08): a
  feedback-queue scheduler does push a process back for its own work, and gets
  D1 against D2 backwards instead; see Related work.*

D4 and D5 are not successes but the two shipped places where the claim does not
hold. The bracketed tags name the falsifier sections in [`CONCEPT.md`](CONCEPT.md):
§6.1 (duplicate attack) and §6.4 (heartbeat). They deliberately stand in the same output as the three load-bearing lines.

The constitutive property in one sentence:

> A value becomes readable solely through computation steps whose dependency cone
> is disjoint from its own; work on the value itself never pays, it raises the
> price.

---

## Why this exists

KARENZ is not a tool and solves no problem. It is one of three artifacts testing a
single methodological question — the other two, and where each of them sits, are in
*Placement* further down:

> Can a philosophical premise **generate** a mechanism that an engineer would
> never have built out of expediency — or does the name of the premise merely get
> pinned afterwards onto a mechanism that was obvious anyway?

The enemy is not reducibility (every computable system can be reduced) but
**decoration**: a mechanism that would be identical without the premise. The test
setup — three filters F1 (generation test), F2 (anti-gaming mirror), F3
(falsifiers before building) — is in
[`process/ENTWICKLUNGSPROMPT.md`](process/ENTWICKLUNGSPROMPT.md).

All that is claimed is the result of these filters: **a generative constraint
that would not have arisen from expediency.** Nothing more. The filters are stated
in English in [`FILTERS.md`](FILTERS.md).

**What came out, in one line:** of the three artifacts, KARENZ is the one where a
premise produced a mechanism that none of the comparisons examined here (Related work,
`CONCEPT.md` §4) predicts — and it
holds only where every step is attributed to its program. Without attribution it
degrades into a cost-proportional cooldown, which the demo shows in the same output.

---

## Getting started

No installation, no dependencies, Python 3.12, standard library only.
On Windows the interpreter is called `py`, not `python3`.

```bash
python3 karenz.py demo            # the five demo lines above
python3 karenz.py falsifiziere    # "falsify!" - the six falsifiers T1-T6
python3 karenz.py beweise         # "prove!" - checks the invariants of the hand proof
                                  #   in BEWEIS.md on 2000 random programs; not a proof
python3 karenz.py lauf programme/naiv.krz   # "run" one program
python3 offene_welt.py            # "open world" - F4: heartbeat and second program,
                                  #   with and without attribution (OPEN_WORLD.md)
```

German names in the code and the files, and what they mean:

| Name | Meaning |
|---|---|
| `demo`, `falsifiziere`, `beweise`, `lauf` | commands: demo, *falsify*, *prove* (a cross-check, see below), *run* |
| `zeige <name>` | instruction *show*: prints the value if it is readable, otherwise `unreif` — not a step |
| `stand <name>` | instruction *state*: prints reife, karenz and the size of the kegel — not a step |
| `wiederhole <n>: <instr>` | instruction *repeat*: n copies of the instruction, purely syntactic |
| `--herzschlag`, `--zweitprogramm`, `--interning`, `--karenz=const:K`, `--zeige-ist-schritt` | switches: *heartbeat*, *second program*, interning, fixed karenz, *show-is-a-step* |
| `programme/*.krz` | example *programs*: `naiv` (naive), `optimiert` (optimised), `mehr_muehe` (more effort), `duplikat` (duplicate), `lesen_lesen` (read, read), `zweit` (second tenant) |
| `pruefe_doku.py` | *check docs*: verifies that every quoted output in the documents matches a fresh run |
| `offene_welt.py` | *open world*: runs the predictions in `OPEN_WORLD.md`; imports `karenz.py` and changes nothing in it |

The switches (`--herzschlag`, `--interning`, `--karenz=const:K`,
`--zweitprogramm=FILE`, `--zeige-ist-schritt`) are not conveniences. Each one
deliberately violates a guarantee of the host contract from `DESIGN.md` §5 — they
are the attacks, not the controls.

---

## What has been run

All numbers below come from runs on **2026-12-03** (first recorded 2026-10-08, unchanged; the last row first recorded 2026-12-02) on Python 3.12.8, against the
state of the repository described here.

| Command | Result |
|---|---|
| `python3 karenz.py demo` | 5 demo lines, character for character identical with the transcript in `DESIGN.md` §6 |
| `python3 karenz.py falsifiziere` | **6 of 6** expectations confirmed (T1–T6) |
| `python3 karenz.py beweise` | 2000 random programs of 15 instructions, 6860 readings of which 2582 succeeded, **0 invariant violations** (I0–I5); negative control: 200 runs under a substrate that violates I2, **200 of 200** caught; sensitivity: each invariant broken on purpose in recorded runs, caught **I0 199/199 · I1 200/200 · I2 200/200 · I3 200/200 · I4 197/197 · I5 198/198** |
| `python3 offene_welt.py` | **5 of 5** predictions confirmed (V1, V2, V4); with attribution, heartbeat K = 0…5 and a second program change no output of D1–D4, and attribution changes none of 2000 closed runs; without attribution a cost-proportional cooldown predicts **every reading** from K = 5 on (6860 of 6860) (`OPEN_WORLD.md`) |

The random run is reproducible via a fixed seed.

**What this is not:** `beweise` is a machine cross-check of the bounding theorem
in [`BEWEIS.md`](BEWEIS.md), not a proof. The proof itself is carried out by hand
and is not mechanised. Nor is the theorem deep: it stays close to the reading rule
itself, and some of the invariants the checker tests re-implement that rule. What it adds is
that the bound is tight and that D4 follows from it.

**Why the negative control is the point:** a green suite that cannot turn red
proves nothing. That is why `beweise` additionally runs 200 runs under a
deliberately violated invariant and reports failure if the checker does *not* see
it in all 200 cases. This lesson is borrowed — see below.

**And why it was not enough (2026-10-08):** that control broke one invariant of five,
the shallowest, and the checker took its kegels from the substrate it was checking. A
checker blind to I1 printed the same green lines. Now every kegel is recomputed from
the argument trace (I0), and each invariant is broken on purpose and has to be named;
a checker with I1 removed now fails. Details in [`BEWEIS.md`](BEWEIS.md) §4.

---

## What KARENZ does not claim

In full in [`CONCEPT.md`](CONCEPT.md) §7. The load-bearing points:

1. **Not:** "a program cannot suffice unto itself." It can. Ballast that is
   foreign to it suffices.
2. **Not:** "only useless work pays." D4 shows the opposite. All that is claimed
   is: work **inside the kegel** does not pay. Nor is the price a fixed overhead:
   N independent values of karenz k in one program pay for each other, and all N
   become readable after (N+1)·k steps, so the share of ballast falls as 1/N. What
   stays silent is a program that works on one kegel only. *(Added 2026-12-03, after
   a model review measured it; follows from the reading rule and generalises D4.)*
3. **Not:** a statement about time, concurrency or distribution. KARENZ has no
   clock and no nondeterminism.
4. **Not:** computational power. v0 has no data-dependent loops and no
   conditionals; it is not Turing-complete.
5. **Not:** security, cryptography or access control.
6. **Not:** novelty in the sense of "nothing like this has ever existed".

Together with that, the load-bearing context assumption that T3 and T4 expose:
the antagonism between efficiency and readability holds ~~**only in a closed
single-program world**~~ **only where every step is attributed to its program.**
If the host adds any unattributed source of steps — idle
loop, GC thread, telemetry tick — or if a second user program runs in the same
world, everything ripens for free and the thesis becomes invisible, without a
single substrate rule being violated or a single character in the program being
changed.

*Correction (2026-12-02):* "a closed single-program world" named the condition and its
only implementation as one thing. The condition is attribution: if a step ripens only
cells of its own program and host steps ripen nothing, heartbeat and second program
change no output, and in the closed world attribution changes nothing at all. Without
it, KARENZ is not merely invisible but something else — a cooldown proportional to the
cost of making a value, which predicts every reading once the environment ticks about
as fast as the karenz. The part no comparison generates is exactly the part an
unattributed world washes out. Attribution has two halves: the host attributes every
step to its program, and the ripening rule gains one condition — same program. It is
standard technique and not forced by the premise, so it narrows the claim instead of
extending it. See [`OPEN_WORLD.md`](OPEN_WORLD.md).

---

## Why two threads — and why this one

The folder [`process/`](process/) contains a second, **contradicting** result.
That is not an oversight but the setup. Its documents are in German and are kept
unchanged as evidence; quotations from them are translated here.

[`process/ENTWICKLUNGSPROMPT.md`](process/ENTWICKLUNGSPROMPT.md) is *one* task
statement. It was worked on by two models that were deliberately kept isolated
from each other — neither saw the other's work until both were finished. The task
expressly permits both outcomes: "a clean negative result (*no family passes all
three, here is why*) is a full result."

The two arrived at opposite results:

| Thread | Result |
|---|---|
| GLM 5.1 (Zhipu AI) | **Negative result** — no family of premises passes all three filters |
| Claude Opus 5 (Anthropic) — this one | **One survivor** — F1 and F2 hold, F3 breaks at two named places |

Afterwards the two threads reviewed each other. Both reviews are included
unchanged, including the critical one about this thread:
[`process/thread-b-vergleich/`](process/thread-b-vergleich/).

**Why the Opus thread became canonical** — two checkable reasons, not a matter of
taste:

1. **STEP 5 of the task is fulfilled.** The task demands an artifact that an
   outsider *runs*. Here there are a concept, a design, a formal proof and
   runnable, verified code. (GLM's cross-review noted the shortfall "no runnable
   artifact" at a time when `karenz.py` did not yet exist — it has since been
   remedied, and the review stands uncorrected where it named the gap.)
2. **The counterpart cannot refute its own thesis.** GLM's `index.html` runs 1000
   random traces against Σ and Φ, but both run over the *same* JavaScript
   implementation; the source says so itself in a comment ("Σ and Φ use THE SAME
   implementation"). GLM presents this as intentional — the point being that there
   is nothing to distinguish. As **evidence** the run nevertheless does not carry:
   by construction it cannot turn red. It is against exactly this failure mode
   that `beweise` here sets its negative control.

**Why GLM stays in the repository anyway:** a negative result produced by an
independent worker on the same task is one piece of evidence — a single sample, and
the cross-review calls GLM's rejection premature — that the filters sift anything at all — that they are not built so that every candidate
gets through. The documented chain of selection is part of the evidence, not
waste.

---

## Placement: PhiloScript → ANANKE → KARENZ

Three artifacts of the same investigation, each in its own place:

| | Where the premise sits |
|---|---|
| [**PhiloScript**](https://github.com/nebuni-transzendental-coding/PhiloScript) | in the **grammar** — what can be said. The methodological precursor. |
| [**ANANKE**](https://github.com/nebuni-transzendental-coding/ANANKE) | in the **substrate** — what can be carried out. The substrate case study. |
| **KARENZ** (this repository) | in the **substrate** — what becomes readable, and by what. |

What KARENZ takes over from ANANKE is not a technique but a lesson from a
failure: ANANKE's `peer === self` break was wrong while the test suite was fully
green, because the suite checked only the instruction set and never the wiring.
Two things follow from that here — the falsifiers attack the **embedding**, not
just programs (T3, T4, T5), and `beweise` carries a **negative control** that
*must* fire for the green main run to establish anything at all. KARENZ cites ANANKE
in [`BEWEIS.md`](BEWEIS.md) §2 and §4 and in [`FILTERS.md`](FILTERS.md).

---

## Related work

- **Proof-of-work and time-lock puzzles** spend computation *on* the target and
  get closer with every step — the comparison KARENZ is built against (X_a in
  `CONCEPT.md` §4).
- **Multilevel feedback queues with aging** (CTSS, Corbató et al., 1962) are the
  closest relative: a process is pushed back for its own work and moved forward
  while others run. They account per process, so a program's ballast counts
  against it; KARENZ accounts per value, and the same ballast pays. A scheduler
  gets D3 right and D1/D2 backwards, proof-of-work the reverse (X_d in
  `CONCEPT.md` §4–5, added 2026-10-08).
- **Read-copy-update and quiescent-state-based reclamation** release an object once
  the other threads have passed a quiescent state — foreign progress frees it, as
  foreign steps ripen a value here. But the grace period does not grow with the work
  spent making the object, and readers are never blocked, so it predicts neither D3 nor
  D1 against D2. *(Added 2026-12-03, raised in a model review as a closer relative than
  GC promotion.)*
- **Taint and information-flow tracking** propagate dependency sets as KARENZ does
  with kegels, but only to forbid flows, never to credit them (X_c).
- **Esoteric programming languages** — see Daniel Temkin, *Forty-Four Esolangs*
  (MIT Press, 2025) — are where a reader may place this first. The task statement
  draws the line itself: a move that does not follow from the premise is "mere
  quirkiness — a quirky esolang" ([`FILTERS.md`](FILTERS.md), F1). Whether KARENZ
  stays on the right side of that line is what F1–F3 are there to decide.
- **Mutation testing** (DeMillo, Lipton and Sayward, "Hints on Test Data Selection",
  *IEEE Computer* 11(4), 1978) is the closest established name for what `beweise` does in its sensitivity run:
  break each invariant on purpose and require the checker to catch it. Strictly it is fault
  injection into recorded runs rather than mutation of code, but the logic is the same: a
  check that is never shown to fail on a planted fault establishes nothing. The negative control is borrowed from ANANKE's failure
  (*Placement*), but the idea itself is older than all three artifacts. *(Added
  2026-11-05.)*

---

## How this was made

The task statement in [`process/`](process/) is Jonas Landeck's. Two AI models worked
it in isolation: Claude Opus 5 and later 5.5 (Anthropic) produced the canonical thread — premise,
design, hand proof and code — and GLM 5.1 (Zhipu AI) the counter-thread kept in
`process/`. The cross-reviews were written by the models. Every commit carries a
`Co-Authored-By` line naming the Claude model involved. The decisions are Jonas
Landeck's: which thread to keep and why, which claims to correct, and what to
publish. The status line at the top is a measured run, with its command and date.

`OPEN_WORLD.md` and `offene_welt.py` came later (2026-12-02) and from elsewhere: a critique
of the three artifacts by another model (Grok, xAI) demanded an open world. The fourth
filter, its predictions and the script were written by Claude Opus 5.5 with KARENZ's
weak spots already known, which the document says. The filter is a draft and not part
of the task statement in `process/`.

---

## Refute this

Six falsifiers ship with the code, and the demo prints the two places where the
claim does not hold. If you find another — a program, a host behaviour or a
configuration under which a
value becomes readable without cone-foreign work, or a reduction that predicts D1,
D2 and D3 together — please open an issue.

---

## Documents

| | |
|---|---|
| [FILTERS.md](FILTERS.md) | The three filters F1–F3 in English — the criteria all three artifacts are measured by |
| [OPEN_WORLD.md](OPEN_WORLD.md) | A fourth filter, F4 (draft), and what it does to KARENZ: holds under attribution, a cooldown without it |
| [CONCEPT.md](CONCEPT.md) | North star, constitutive property, F1/F2/F3, honesty boundary, glossary |
| [DESIGN.md](DESIGN.md) | State model, step rule, instruction set, host contract, rejected families of premises |
| [BEWEIS.md](BEWEIS.md) | The bounding theorem — theorems 1–5, corollary, machine cross-check, reach |
| [karenz.py](karenz.py) | Reference implementation, demo, falsification suite, negative control |
| [offene_welt.py](offene_welt.py) | The open-world run: predictions V1, V2, V4 and the comparison with the cooldown |
| [programme/](programme/) | The `.krz` sources of the demo |
| [process/](process/) | The shared task statement, the counter-thread and the two cross-reviews (German, unchanged) |

---

## License

MIT — see [LICENSE](LICENSE). Jonas Landeck, 2026.

---

*karenz — the waiting period after which a claim arises.*
