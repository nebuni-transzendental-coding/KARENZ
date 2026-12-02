# KARENZ — Concept

> **Whose voice this is.** This document is the canonical thread's own write-up of the
> task in [`process/ENTWICKLUNGSPROMPT.md`](process/ENTWICKLUNGSPROMPT.md) (English
> translation of its filters: [`FILTERS.md`](FILTERS.md)). Where it says "I", that is the
> thread — Claude Opus 5, working to Jonas Landeck's task statement — not a person. See
> the README, *How this was made*. Additions after the thread's work are dated.

A substrate in which readability is paid for exclusively with work that
contributes nothing to the value being read.

Four German words are kept throughout because they carry the thesis rather than
the mechanics: **karenz** (the waiting period after which a claim arises — the
reading threshold), **reife** (ripeness — the counter of foreign steps), **kegel**
(the dependency cone), and **unreif**, which the program prints for a value that is
not yet readable. The three nouns stay German as nouns; in compounds the English
gloss is used — *cone-disjoint*, *cone-foreign*. A fifth, **ballast**, is the same word in
English and carries a warning: it says nothing about usefulness (see 6.1).

---

## 1. North star and purpose

**What one call shows** — the five demo lines, annotated here with the program
that produces them. The *Output* column quotes verbatim; the complete output as
a transcript is in [`DESIGN.md`](DESIGN.md) §6.

| | Program | Output |
|---|---|---|
| **D1** | `naiv.krz` — `a:=6  b:=7  p:=a*b`, plus 3 steps of ballast | `42` |
| **D2** | `optimiert.krz` — the same, ballast removed | `unreif (reife 0 / karenz 3)` |
| **D3** | `mehr_muehe.krz` — the same, 100 extra steps *on `p`* | `unreif (reife 0 / karenz 104)` |
| **D4** | `duplikat.krz` — the same, recomputed under a new name | `42`, beside it `q: unreif (reife 0 / karenz 3)` — leak 6.1 |
| **D5** | `optimiert.krz --herzschlag` — program unchanged | `42` — break 6.4 |

One call, under a minute, five lines.

**Which property this makes visible:**

* D1 against D2: an optimiser that removes dead code — the most self-evident
  transformation there is — takes away the program's ability to print its own
  result. The computation is identical, the result is identical, only the
  ballast is missing. **Payment is made in steps outside the kegel of `p`.**
  Not — as the word "ballast" suggests — in *useless* work: "ballast" is
  `[EVOCATIVE]`, and D4 below shows that useful work pays too, as long as its
  kegel is disjoint. Anyone reading only this section should not walk away with
  the stronger reading that §7.2 expressly rejects.
* D2 against D3: a hundred extra steps, all of them working *on the value
  itself*, do not make it more readable but strictly less readable — the karenz
  grows, the reife does not. **Effort on the target is antimonotone.** That is
  exactly what separates KARENZ from ~~every proof-of-work, quota and scheduler
  gate~~ proof-of-work and quota, in which more work always brings the target
  closer.
  *Correction (2026-10-08): not every scheduler. A multilevel feedback queue
  pushes a process back for its own work too — X_d in §4–5 shows where it
  nevertheless parts from KARENZ.*
* D4 and D5 are the two falsifiers I ship myself (section 6).

---

## 2. Constitutive property (one sentence)

> A value becomes readable solely through computation steps whose dependency
> cone is disjoint from its own; work on the value itself never pays, it raises
> the price.

---

## 3. Premise (fixed in step 1, before any design)

**Family F3, temporal/processual register:**

> **P:** A value ripens neither through time nor through its own manufacture,
> but only through computational work that does not need it.

The four rejected families (instructions-as-resource, witnessed equality,
coincidence of two proposals, measurement/noise) are given with reasons in
`DESIGN.md`, appendix A.

---

## 4. F1 — The generation test

### 4.1 Choice of X

What a competent engineer would say on **looking at** the finished artifact
(kegel sets, disjointness tests, one counter per cell, a blocking `zeige`):

* **X_a — "Basically an interpreter with a proof-of-work gate before the output."**
* **X_b — "Basically a quota / token-bucket limit on read accesses."**
* **X_c — "Basically taint / information-flow tracking."** (because of the kegel sets)

A fourth candidate, generational GC promotion ("an object ripens by *others*
allocating"), is conceptually close and is treated along with the rest in 4.3.

* **X_d — "Basically a multilevel feedback queue with aging."** *(added 2026-10-08,
  after an external review named it; the thread had not considered it)* A
  scheduler in which a process that uses the processor is moved down and a waiting
  process is moved up while others run — feedback queues go back to CTSS (Corbató
  et al., 1962), aging is the standard remedy against starvation.

### 4.2 The thought experiment, per X

| X | What the engineer builds | Do they build this artifact? |
|---|---|---|
| **X_a** PoW gate | Compute N hashes before the output, then release. The work is **dedicated** to the target (the nonce commits to the block). | **No.** For them, work on the target is precisely what releases. In KARENZ it is the one thing that does *not* release. Sign reversed. |
| **X_b** Quota | Global counter; after k steps (or t seconds) reading is allowed. | **No.** A global counter knows no "relative to which value". D2 and D3 would be indistinguishable to them: both have taken steps. |
| **X_c** IFC/taint | Propagate labels/cones, **forbid** illegal flows. | **No.** IFC uses cones as a criterion for prohibition and **never credits**. No IFC system we know of rewards a value for something unrelated having been computed elsewhere. |
| GC promotion | Object is promoted after surviving collections. | **No.** Promotion is invisible to the program and never blocks a read. |
| **X_d** MLFQ + aging | Per-process priority: one's own processor time lowers it, waiting while others run raises it. | **No — but this is the closest X.** It has both signs: one's own work costs, foreign progress credits. What it lacks is the referent. It accounts **per process**, so the ballast of `naiv.krz` is the program's own time and pushes it back; KARENZ accounts **per value**, and the same ballast is cone-foreign to `p` and pays. The dependency cone deciding what counts as one's own work is the move X_d does not produce. |

### 4.3 The derivation chain

```
P: "ripens only through work that does not need it"
 |
 |-- (i) "does not need it" is relative to IT
 |        -> reife is a quantity PER VALUE, not a global one.
 |
 |-- (ii) "does not need" must be decidable inside the substrate
 |        -> dependency cone + disjointness test is the only approximation
 |           available inside the substrate.
 |
 |-- (iii) manufacturing work is by definition NOT foreign
 |        -> it can never ripen. Bind the threshold to the cost of
 |           manufacture, and one's own work acts antimonotonically.
 v
MOVE: a reife counter per value, fed exclusively by cone-disjoint steps,
      with an antimonotone effect of one's own work.
 |
 v
MISSING IN X_a/X_b/X_c: all three keep global counters that are MONOTONE in work.
MISSING IN X_d:        its counter is antimonotone in one's own work, but it is kept
                       per process; nothing decides "own" by dependency.
```

**Self-criticism of the first arrow.** (i) and (ii) are forced: without
value-relativity "does not need it" has no referent, and without kegel
disjointness there is no other test for it inside the substrate. (iii) is
**partly** forced: that one's own work *does not credit* follows directly from
P; that it *raises* the price follows only from the additional choice
`karenz(v) = |kegel(v)|`. That choice is the only one without a free constant,
but it is a choice. I mark it as such instead of slipping it into the premise.

**What else the premise leaves open.** What is forced is the *qualitative form*
of the move — per value, foreign-credited, not self-crediting. Three degrees of
freedom remain, and all three are choices, not consequences:

* **Cone depth.** "does not need it" is read here as the *transitive* cone. The
  *direct* reference would be equally premise-conformant and would yield a
  different substrate — D3's growing `karenz 104` hangs on the transitive
  choice.
* **Credit granularity.** `reife += 1` per foreign step. A weighting by kegel
  size or by computational cost would be equally admissible.
* **Threshold formula.** `karenz = |kegel|`, see (iii) above.

~~Roughly estimated, four fifths of the mechanism are forced and one fifth is
chosen.~~ *Correction (2026-10-08): a proportion with nothing counted behind it.
What can be said is the list itself — the move is forced, the three degrees of
freedom above are chosen.* The F1 move — the combination *per value · credited cone-disjointly ·
one's own work does not pay* — lies entirely in the forced part; the three
degrees of freedom concern its calibration, not its identity.

**Perversity of the move.** It cannot be motivated in engineering terms: it
demands a set intersection for every living cell at every step, it breaks
programs through optimisation, it makes common-subexpression elimination lethal
(section 6.3), and it ensures that nobody can reach their own result by effort.
No purpose demands that.

---

## 5. F2 — Anti-gaming mirror

**Question:** does a reduction predict the *surprising* behaviour — D2 against
D3, that is, "optimising makes it silent **and** more effort on the target makes
it more silent"?

* "Quota" (X_b) predicts only "at some point it blocks" — a superclass.
* **"Proof of work" (X_a) is the dangerous case and was finer than my first X.**
  PoW predicts "uselessly burnt work is the currency" — that is half the
  surprise. **F1 was therefore repeated with X_a.**
* Result of the repetition: PoW explains D1/D2 but predicts the **opposite** for
  D3. In the PoW systems compared here additional work on the target brings the target
  closer; in KARENZ it moves it away. This sign reversal is generated by none of
  the reductions.
* An X that did predict the reversal would have to read "PoW in which the nonce
  counts only if it has nothing to do with the block" — that already contains my
  move and is inadmissible as an X under the rules.

* **X_d (MLFQ with aging), added 2026-10-08,** is the mirror image of X_a. It
  predicts D3 — more work on one's own account pushes one back — and predicts the
  **opposite** for D1 against D2: removing the ballast cuts the program's own
  consumption and would bring it *closer*. PoW gets D1/D2 right and D3 wrong; MLFQ
  gets D3 right and D1/D2 wrong. Neither predicts both. An X that did would read
  "credit only work outside the value's dependencies and charge work inside them",
  which is the move itself.

**Sieve result: passed, after one repetition of F1 with the finer X_a** — and,
on 2026-10-08, a second repetition with X_d, with the same result.

---

## 6. F3 — Falsifiers

Each point is a concrete observation that would refute the claim. Attacks 6.4
and 6.5 attack the **embedding**, not the program.

### 6.1 Duplicate attack (program) — *expected break, shipped along*
If one computes the same result under fresh names, the kegel is disjoint, the
original ripens, and the work was **useful**. That falsifies the strong reading
"only useless work pays". It does **not** falsify the constitutive property from
section 2, which speaks only of kegel. Consequence: the claim stands in the
narrow form; the leak runs along as demo D4. A side finding I do not want to
define away: of two identical values exactly one is readable.

### 6.2 Absence of the break in 6.1
If D4 does **not** break, my notion of kegel is narrower than described (for
instance because literals get interned) — then the description in `DESIGN.md` is
wrong.

### 6.3 Kegel collapse (program) — *confirmed as T2*
If equal literals are merged into one cell (value numbering, CSE, string
interning of the host language), the ballast falls into the kegel of the target
and the program goes silent. Measured: `naiv.krz` prints `42` and, under
`--interning`, `unreif (reife 0 / karenz 3)` — **solely because its ballast
happens to use the same literal `6` as a factor of the result**. A coincidence
of values in unrelated code decides readability.
Observation that would refute: the same program stays readable under
`--interning`. Then the kegel does not collapse as described.

### 6.4 Heartbeat (embedding) — *confirmed as T3*
If the host adds any unattributed source of steps — idle loop, GC thread,
telemetry tick, a REPL that counts the prompt as a step — everything ripens for
free, D2 prints 42, and **every instruction-set test stays green**. Measured
over the environment rate `K` (ticks per instruction): `K=0,1,2` yields
`unreif (reife K / karenz 3)`, `K=3` yields `42`. The break occurs exactly from
`K ≥ karenz(p)` on. Observation that would refute: the reference host takes even
one step that is not charged to a user cell. Runs as `--herzschlag[=K]`.

### 6.5 Multi-program world (embedding) — *confirmed as T4*
Two independent user programs in the same world ripen each other for nothing.
The antagonism between efficiency and readability therefore holds only in a
**closed single-program world**. That is the load-bearing context assumption.
Observation that would refute: the claim is asserted without this restriction.

Measured, T4 delivers the same result as T3 (`42`) — with the difference that
here the steps come from a second user program instead of from the host. **The
substrate cannot tell the two apart; it sees only kegel.** That is the sharpest
form of the restriction: it is not the origin of the foreign work that carries
the thesis, but solely its absence.

*Addition (2026-12-02):* the restriction can be met by attribution instead of by one
single program — if the host attributes every step and a step ripens only cells of its
own program, T3 and T4 change no output, and in the closed world nothing changes at
all. Then the substrate does tell the two apart, by one condition the premise does not
produce. Without attribution, what is left is a cooldown proportional to the cost of
making a value. Run and verdict in [`OPEN_WORLD.md`](OPEN_WORLD.md).

### 6.6 Karenz configuration (embedding) — *confirmed as T5*
If `karenz` is configurable (`--karenz=const:1`, `--karenz=0`), the
antimonotonicity disappears and with it the difference from X_b. Measured: D3
reports `karenz 104` in reference operation and `karenz 1` under
`--karenz=const:1`; one's own effort then no longer raises the price.
Observation that would refute: D3 shows the reversal under `--karenz=const:1`
too — then I explain the effect wrongly.

### 6.7 Reading as a step (semantics) — *confirmed as T6*
If `zeige` were a step, a program could read itself ripe by merely repeating the
read. Measured under `--zeige-ist-schritt`: three times `zeige p` yields
`unreif 1/3`, `unreif 2/3`, `42`. In reference operation it stays `unreif 0/3`
three times. That is the reason for the stipulation in `DESIGN.md` §3, and it is
the place where the constitutive property would be lost most cheaply.

---

## 7. Honesty boundary — what is **not** claimed

1. **Not:** "a program cannot suffice unto itself." It can. Ballast that is
   foreign to it suffices. This stronger reading was never carried by the
   premise and was rejected in step 2.
2. **Not:** "only useless work pays." 6.1 shows the opposite. All that is
   claimed is: work **inside the kegel** does not pay.
3. **Not:** a statement about time, concurrency or distribution. KARENZ has no
   clock and no nondeterminism.
4. **Not:** linearity or affinity. Values are freely copyable and readable
   arbitrarily often; nothing is consumed by reading. The scarcity sits
   elsewhere.
5. **Not:** computational power. v0 has no loops with data-dependent
   termination and no conditionals; it is not Turing-complete. The claim
   concerns the accounting of readability, not expressive power.
6. **Not:** security, cryptography or access control. The counter query `stand`
   exposes kegel sizes; it does not depend on the content of the value, but it
   is a channel.
7. **Not:** novelty in the sense of "nothing like this has ever existed". All
   that is claimed is the result of F1/F2: a constraint that would not have
   arisen from expediency.

---

## 8. Mechanics as a sketch

Complete semantics in `DESIGN.md`. The core:

```
Cell  = { id, value, kegel: Set[Id], karenz: Nat, reife: Nat }

create(t, args):
    t.kegel  = {t.id} union kegel(a) for all a in args
    t.karenz = |t.kegel|
    t.reife  = 0
    for every other living cell z:
        if kegel(t) intersect kegel(z) == empty:  z.reife += 1

zeige(z):
    if z.reife >= z.karenz:  print z.value
    else:                    "unreif (reife R / karenz K)"     # not a step
```

`zeige` is itself not a step and ripens nothing — otherwise reading could pay
for itself.

---

## 9. Glossary

| Term | Status | Definition or warning |
|---|---|---|
| **Cell** | `[BINDING]` | Immutable tuple `(id, value, kegel, karenz, reife)`. |
| **kegel** `kegel(z)` — the dependency cone | `[BINDING]` | `{z.id} ∪ ⋃ kegel(arg)`, transitive, purely syntactic. |
| **Foreign step** (w.r.t. z) | `[BINDING]` | A step creating cell `t` with `kegel(t) ∩ kegel(z) = ∅`. |
| **reife** `reife(z)` — ripeness | `[BINDING]` | Number of foreign steps since the creation of `z`. A counter, nothing more. |
| **karenz** `karenz(z)` — the waiting period after which a claim arises | `[BINDING]` | Threshold, `= \|kegel(z)\|`. |
| **Readable** | `[BINDING]` | `reife(z) ≥ karenz(z)`. |
| **World** | `[BINDING]` | Set of cells plus step counter. Closed: no source of steps outside it. |
| **Step** | `[BINDING]` | One cell creation. `zeige` and `stand` are not steps. |
| "foreignness", "the foreign" | `[EVOCATIVE]` | Shorthand for kegel disjointness. **Never probative.** No reference to alterity of any kind. |
| "ripening", "coming of age" | `[EVOCATIVE]` | Prose for "counter reaches threshold". **Never probative.** |
| "ballast", "waste" | `[EVOCATIVE]` | Prose for steps with a disjoint kegel. Says nothing about usefulness — see 6.1. |
| "observation" | `[EVOCATIVE]` | Prose for `zeige`. |
| "recognition" | `[EVOCATIVE]` | Does **not** occur in KARENZ; named here only so that it does not migrate in later. |

The line at which weight would slip in without argument is "foreignness". Inside
the substrate it is exactly one set intersection on integer ids.
