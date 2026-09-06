# KARENZ

**Type:** research artifact · not an application
**Status:** 6/6 falsifiers confirmed · 0 invariant violations in 2000 runs · negative control 200/200 caught (`python3 karenz.py falsifiziere`, `python3 karenz.py beweise`, 2026-09-05)
**Runs:** `python3 karenz.py demo` — no dependencies, standard library only, Python 3.12
**Not included:** Turing completeness, concurrency, time, security/access control, novelty claim

[![test](https://github.com/nebuni-transzendental-coding/KARENZ/actions/workflows/test.yml/badge.svg)](https://github.com/nebuni-transzendental-coding/KARENZ/actions/workflows/test.yml)

This repository claims nothing about `reife` in the sense of product quality. The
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
used — *cone-disjoint*, *cone-foreign*.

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
  target is antimonotone. That is exactly what separates KARENZ from every
  proof-of-work, quota and scheduler gate, in which more work always brings the
  target closer.

D4 and D5 are not successes but the two shipped places where the claim does not
hold. They deliberately stand in the same output as the three load-bearing lines.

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
that would not have arisen from expediency.** Nothing more.

---

## Getting started

No installation, no dependencies, Python 3.12, standard library only.
On Windows the interpreter is called `py`, not `python3`.

```bash
python3 karenz.py demo            # the five demo lines above
python3 karenz.py falsifiziere    # the six falsifiers T1–T6
python3 karenz.py beweise         # 2000 random programs + negative control
python3 karenz.py lauf programme/naiv.krz
```

The switches (`--herzschlag`, `--interning`, `--karenz=const:K`,
`--zweitprogramm=FILE`, `--zeige-ist-schritt`) are not conveniences. Each one
deliberately violates a guarantee of the host contract from `DESIGN.md` §5 — they
are the attacks, not the controls.

---

## Maturity

All numbers below come from runs on **2026-09-05** on Python 3.12.8, against the
state of the repository described here.

| Command | Result |
|---|---|
| `python3 karenz.py demo` | 5 demo lines, character for character identical with the transcript in `DESIGN.md` §6 |
| `python3 karenz.py falsifiziere` | **6 of 6** expectations confirmed (T1–T6) |
| `python3 karenz.py beweise` | 2000 random programs of 15 instructions, 6860 readings of which 2582 succeeded, **0 invariant violations**; negative control: 200 runs under a deliberately violated invariant, **200 of 200** caught by the checker |

The random run is reproducible via a fixed seed.

**What this is not:** `beweise` is a machine cross-check of the bounding theorem
in [`BEWEIS.md`](BEWEIS.md), not a proof. The proof itself is carried out by hand
and is not mechanised.

**Why the negative control is the point:** a green suite that cannot turn red
proves nothing. That is why `beweise` additionally runs 200 runs under a
deliberately violated invariant and reports failure if the checker does *not* see
it in all 200 cases. This lesson is borrowed — see below.

---

## What KARENZ does not claim

In full in [`CONCEPT.md`](CONCEPT.md) §7. The load-bearing points:

1. **Not:** "a program cannot suffice unto itself." It can. Ballast that is
   foreign to it suffices.
2. **Not:** "only useless work pays." D4 shows the opposite. All that is claimed
   is: work **inside the kegel** does not pay.
3. **Not:** a statement about time, concurrency or distribution. KARENZ has no
   clock and no nondeterminism.
4. **Not:** computational power. v0 has no data-dependent loops and no
   conditionals; it is not Turing-complete.
5. **Not:** security, cryptography or access control.
6. **Not:** novelty in the sense of "nothing like this has ever existed".

Together with that, the load-bearing context assumption that T3 and T4 expose:
the antagonism between efficiency and readability holds **only in a closed
single-program world**. If the host adds any unattributed source of steps — idle
loop, GC thread, telemetry tick — or if a second user program runs in the same
world, everything ripens for free and the thesis becomes invisible, without a
single substrate rule being violated or a single character in the program being
changed.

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
| GLM 5.1 | **Negative result** — no family of premises passes all three filters |
| Opus (this one) | **One survivor** — F1 and F2 hold, F3 breaks at two named places |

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
independent worker on the same task is the only available evidence that the
filters sift anything at all — that they are not built so that every candidate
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
*must* fire for the green main run to establish anything at all. The two places
where KARENZ cites ANANKE are in [`BEWEIS.md`](BEWEIS.md) §2 and §4.

---

## Documents

| | |
|---|---|
| [CONCEPT.md](CONCEPT.md) | North star, constitutive property, F1/F2/F3, honesty boundary, glossary |
| [DESIGN.md](DESIGN.md) | State model, step rule, instruction set, host contract, rejected families of premises |
| [BEWEIS.md](BEWEIS.md) | The bounding theorem — theorems 1–5, corollary, machine cross-check, reach |
| [karenz.py](karenz.py) | Reference implementation, demo, falsification suite, negative control |
| [programme/](programme/) | The `.krz` sources of the demo |
| [process/](process/) | The shared task statement, the counter-thread and the two cross-reviews (German, unchanged) |

---

## License

MIT — see [LICENSE](LICENSE). Jonas Landeck, 2026.

---

*karenz — the waiting period after which a claim arises.*
