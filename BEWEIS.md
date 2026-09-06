# KARENZ — The bounding theorem

Supplements [DESIGN.md](./DESIGN.md). Closes the gap that `CONCEPT.md` §6 left
open: so far there was a demo and six falsifiers, but no argument about **all**
runs.

Four German words are kept throughout because they carry the thesis rather than
the mechanics: **karenz** (the waiting period after which a claim arises — the
reading threshold), **reife** (ripeness — the counter of foreign steps), **kegel**
(the dependency cone), and **unreif**, which the program prints for a value that is
not yet readable. The three nouns stay German as nouns; in compounds the English
gloss is used — *cone-disjoint*, *cone-foreign*.

> **Preliminary note on naming.** What follows is a **hand proof over a step
> relation with a single case**, plus a machine cross-check over random runs. It
> is **not a mechanised proof** — no formalisation in Lean or TLA⁺, no induction
> that a machine has checked. The step rule is small enough for a hand proof to
> carry; that is an assessment, not a guarantee. The naming is fixed here in
> advance so that it does not have to be downgraded later.

---

## 1. Formal frame

A **run** is a finite sequence of steps. The `i`-th step creates exactly one
cell with `id = i` (0-based). For a cell `t` with argument list `A(t)`
(`|A(t)| ∈ {0, 2}`):

```
kegel(t)  = {id(t)} ∪ ⋃_{a ∈ A(t)} kegel(a)
karenz(t) = |kegel(t)|
reife(t)  = 0   at creation
```

**Rule R** (the only rule that changes `reife`): when `t` is created, for every
already existing cell `z`

```
reife(z) += 1     exactly when   kegel(t) ∩ kegel(z) = ∅
```

**Read gate:** `zeige z` succeeds exactly when `reife(z) ≥ karenz(z)`.

**Lemma 0.** `id(t) ∈ kegel(t) ⊆ {0, …, id(t)}`.
*Proof:* induction over `id`. A literal has `kegel = {id}`. For `t` built from
arguments `a` we have `id(a) < id(t)`, by the induction hypothesis
`kegel(a) ⊆ {0,…,id(a)}`, hence `kegel(t) ⊆ {0,…,id(t)}`. ∎

---

## 2. Exhaustion over the instruction set

The instruction set (DESIGN.md §4) has four forms; `wiederhole` is a macro and
introduces no fifth one.

| Form | creates a cell? | changes `reife`? |
|---|---|---|
| `x := <int>` | yes | only via R |
| `x := y ⊕ z` | yes | only via R |
| `zeige x` | no | no |
| `stand x` | no | no |

**Both** cell-creating forms run through the same creation and therefore through
R. `zeige` and `stand` create no cell and touch no counter.

> **There is exactly one genesis for reife and no second one.** Everything
> further follows from R alone.

This is the point at which ANANKE's exhaustion argument has its counterpart —
there "one genesis (`SEAL`), one propagation (`ADD`)", here "one genesis (R), no
propagation".

---

## 3. The theorems

### Theorem 1 — kegel work does not pay

*For cells `z`, `t` with `kegel(t) ∩ kegel(z) ≠ ∅`, the step that creates `t`
leaves `reife(z)` unchanged.*

*Proof:* immediate from R. ∎

**Corollary 1.1.** Every step that uses `z` or an ancestor of `z` as an argument
does not pay: if `a ∈ A(t)` with `kegel(a) ∩ kegel(z) ≠ ∅`, then
`kegel(t) ⊇ kegel(a)` and hence `kegel(t) ∩ kegel(z) ≠ ∅`. A value can never
ripen through work on itself — not even indirectly.

### Theorem 2 — antimonotonicity

*If `a ∈ A(t)`, then `karenz(t) ≥ karenz(a) + 1`, and `reife(t) = 0` at
creation.*

*Proof:* `kegel(t) ⊇ kegel(a) ∪ {id(t)}`. By Lemma 0,
`max kegel(a) ≤ id(a) < id(t)`, hence `id(t) ∉ kegel(a)`. Therefore
`|kegel(t)| ≥ |kegel(a)| + 1`. ∎

That is the sign reversal against PoW, quota and scheduler, as a theorem:
**every continuation of a value is more expensive than the value itself and
starts at zero.**

### Theorem 3 — chain growth

*Let `kegel(z) ∩ kegel(p₀) = ∅` and let `p_{i+1}` be built from `p_i` and `z`.
Then*

```
karenz(p_k) = karenz(p₀) + |kegel(z)| + k
```

*and `reife(p_k) = 0`, as long as no step cone-foreign to `p_k` occurs.*

*Proof:* `kegel(p₁) = {id₁} ⊍ kegel(p₀) ⊍ kegel(z)` (disjoint by hypothesis and
Lemma 0), hence `+|kegel(z)|+1`. For `i ≥ 1` we have `kegel(z) ⊆ kegel(p_i)`, so
the kegel grows per step by exactly the new id. All chain steps lie inside the
kegel of the respective next one, hence by Theorem 1 without credit. ∎

**Check against D3:** `karenz(p₀)=3`, `|kegel(z)|=1`, `k=100` → **104**. The
measured output `unreif (reife 0 / karenz 104)` is therefore not a finding but a
theorem.

### Theorem 4 — the bounding theorem

*If `zeige z` succeeds at a point where the world contains `n` cells, then the
run contains at least `karenz(z) = |kegel(z)|` steps `t` with
`id(z) < id(t) < n` and `kegel(t) ∩ kegel(z) = ∅`.*

*Proof:* the gate demands `reife(z) ≥ karenz(z)`. `reife(z)` starts at 0 and, by
§2, grows exclusively via R, by 1 at a time, and only at a step whose kegel is
disjoint from that of `z` and which occurs after `z`. Hence at least `karenz(z)`
such steps exist. ∎

### Corollary 4.1 — cost bound

*A run in which `zeige z` succeeds comprises, at that point, at least
`2·|kegel(z)|` steps.*

*Proof:* the `|kegel(z)|` ids in `kegel(z)` belong to pairwise distinct cells,
each created by exactly one step, all with id `≤ id(z)`. The `karenz(z)` foreign
steps from Theorem 4 have id `> id(z)` and are therefore distinct from those. ∎

> **In words:** observing a value costs at least as much work outside its kegel
> as its manufacture cost inside. That is the formal form of the constitutive
> property from `CONCEPT.md` §2.

### Theorem 5 — the bound is syntactic, not semantic

*For every cell `z` there is a run in which the `karenz(z)` foreign steps create
a cell `q` with `value(q) = value(z)`.*

*Proof:* repeat the creation of every cell in `kegel(z)` under fresh ids. That
is exactly `|kegel(z)|` steps; their kegel consists exclusively of new ids, is
therefore disjoint from `kegel(z)` and all of them pay. The last cell created,
`q`, has the same value as `z`. ∎

**Corollary 5.1 — tightness.** The lower bound from Theorem 4 is attained:
`|kegel(z)|` foreign steps suffice. Among the minimisers is the recomputation of
`z` — **the bound can therefore be settled precisely by computing `z` a second
time.**

With that, D4/T1 is not a leak but a tight theorem. And it is the reason why the
constitutive property is formulated over **kegel** and not over **usefulness**:
"cone-foreign" does not imply "useless".

---

## 4. Machine cross-check

`python3 karenz.py beweise` checks five invariants on random runs. The counters
are **recomputed independently** in the process (`_foreign_count`), not read off
from the incremental values.

| Invariant | checks | Theorem |
|---|---|---|
| I1 | `reife(z)` = number of cone-foreign steps after `z` | 1, 2 |
| I2 | `karenz(z) = \|kegel(z)\|` | frame |
| I3 | every argument has a strictly smaller kegel | 2 |
| I4 | read gate = (independently recounted foreign work ≥ karenz) | 4 |
| I5 | successful read ⇒ ≥ `2·karenz` steps | 4.1 |

Measured (seed `20260809`):

```
Main run    : 2000 random programs of 15 instructions
              6860 readings of which 2582 succeeded
              invariant violations: 0
Control run : 200 runs under --karenz=const:1 (violates I2 deliberately)
              caught by the checker: 200
```

**The negative control is the point.** A green suite that cannot turn red proves
nothing — that is the lesson from ANANKE's `peer === self` break, where 7/7 were
green and the main claim was wrong all the same. That is why `beweise` runs an
additional 200 runs under a deliberately violated invariant and reports failure
if the checker does **not** see it in all 200 cases.

---

## 5. Reach — what the theorem does not deliver

**It holds for the instruction set, over all runs.** That is more than the six
falsifiers deliver, which check individual runs only.

**It does not hold for the embedding — and in a way that has to be read
precisely.** T3 (heartbeat) and T4 (second program) **do not refute Theorem 4**.
The theorem stays true: the `karenz(z)` cone-foreign steps do take place. What
changes is **who pays for them** — the host or a second tenant instead of the
reading program. Theorem 4 says nothing about the origin of the foreign steps,
and cannot, because the substrate cannot distinguish them.

> The theorem secures the **existence** of the payment. It does not secure its
> **attribution**. That is precisely why the host contract H1–H5 is part of the
> specification and not an accessory.

Further not delivered:

- **No mechanisation.** See the preliminary note.
- **No statement about v1.** Conditionals, loops with data-dependent
  termination, or recursion are not covered; Lemma 0 hangs on the monotonicity
  of the ids, which a richer language could break.
- **No statement about concurrency.** A run is a sequence, not a partial order.
- **The cross-check checks invariants, not theorems.** It can refute the
  theorems, not establish them. It has not done so in 2000 runs.
