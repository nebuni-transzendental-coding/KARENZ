# KARENZ — Design

Executable specification. Rationale, filter results and glossary are in
`CONCEPT.md`; this document is written so that someone can build the artifact
from it without having read `CONCEPT.md`. Where it says "I" or "my", that is the
canonical thread (Claude Opus 5) that wrote it — see the note at the top of
`CONCEPT.md`.

Four German words are kept throughout because they carry the thesis rather than
the mechanics: **karenz** (the waiting period after which a claim arises — the
reading threshold), **reife** (ripeness — the counter of foreign steps), **kegel**
(the dependency cone), and **unreif**, which the program prints for a value that is
not yet readable. The three nouns stay German as nouns; in compounds the English
gloss is used — *cone-disjoint*, *cone-foreign*.

---

## 1. State model

```
Id     = Nat                      # globally sequential, never reused
Value  = Int

Cell   = {
    id     : Id
    value  : Value
    kegel  : Set[Id]              # {id} union the kegel of every argument
    karenz : Nat                  # = |kegel|, fixed at creation
    reife  : Nat                  # starts at 0
}

World  = {
    cells : List[Cell]            # all ever created, in order of creation
    env   : Map[Name, Id]         # name binding; cells themselves are immutable
    steps : Nat
}
```

Cells are **never** removed. Rebinding `p` hides the old cell but does not
delete it — the old cell keeps ripening along. That is expensive and
deliberately not optimised (see §7).

---

## 2. Step rule — the only nontrivial rule

A **step** is exactly one cell creation.

```
step(op, argnames) -> Cell:
    args    = [cell(env[n]) for n in argnames]
    t.id    = fresh()
    t.value = apply(op, [a.value for a in args])
    t.kegel  = {t.id} union (union of all a.kegel)
    t.karenz = |t.kegel|
    t.reife  = 0

    # Ripening: ONLY here, ONLY for cone-disjoint cells
    for z in world.cells:                        # all already existing
        if t.kegel intersect z.kegel == empty:
            z.reife += 1

    world.cells.append(t)
    world.steps += 1
    return t
```

Consequences that follow from this rule and nothing else:

* A freshly created cell has `reife = 0`. It can never ripen through its own
  creation.
* Every cell in the kegel of `t` — that is, every ancestor and every descendant
  that uses `t` — comes away empty-handed at this step.
* A literal has `kegel = {id}`, hence `karenz = 1`: even `a := 6` needs one
  foreign step before `zeige a` prints anything.
* Cost per step: O(|cells| · |kegel|). Not optimised away (§7).

---

## 3. Reading

```
zeige(name):
    z = cell(env[name])
    if z.reife >= z.karenz:  print z.value
    else:                    print "unreif (reife {z.reife} / karenz {z.karenz})"

stand(name):
    z = cell(env[name])
    print "{name}: reife {z.reife} / karenz {z.karenz} / kegel {|z.kegel|}"
```

**`zeige` and `stand` are not steps.** They create no cell, do not increase
`world.steps` and ripen nothing. Otherwise reading could pay for itself and the
constitutive property would have no effect.

`zeige` **does not block** and does not raise — it prints the unripe report and
carries on. An error would be a statement about correctness; unripeness is not
one.

`stand` prints only counters and the kegel size, never the value. These three
numbers depend exclusively on the structure of the program, not on the content
of the value (see `CONCEPT.md` §7.6 on the channel caveat).

---

## 4. Instruction set (v0, complete)

```
<name> := <int>                  # literal, one step
<name> := <name> <op> <name>     # op in { + , - , * }, one step
zeige <name>                     # not a step
stand <name>                     # not a step
wiederhole <int>: <instr>        # purely syntactic: n copies of <instr>
# ... to end of line                 comment
```

Operands of binary operations are **always names**, never inline literals.
Reason: an inline literal would either have to create a cell (then the notation
is misleading) or not (then there would be values without a kegel, and the rule
from §2 would have an exception). Exceptions at this point are exactly the route
by which the move gets watered down.

`wiederhole` is a macro with a constant count. No data-dependent termination, no
conditionals, no jumps. v0 is not Turing-complete; that is declared and intended
(`CONCEPT.md` §7.5).

---

## 5. The reference host — contract

The thesis is carried by the wiring, not by the instruction set alone. That is
why the host is part of the specification, not an accessory.

| # | Guarantee | A break means |
|---|---|---|
| H1 | **Exactly one user program per world.** | Two programs ripen each other for free (`CONCEPT.md` §6.5). |
| H2 | **No unattributed source of steps.** No idle tick, no GC step, no telemetry, no REPL that counts the prompt as a step. | Everything ripens for free (§6.4). |
| H3 | **No literal interning, no value numbering, no CSE.** Every `x := 6` creates its own id. | Kegel collapse; every program whose ballast shares a literal with the target goes silent (§6.3, T2). |
| H4 | **`karenz` is not configurable.** `karenz(z) = \|kegel(z)\|`, hard. | Antimonotonicity disappears, KARENZ falls back to a quota (§6.6). |
| H5 | **No cell collection.** | The ripening bookkeeping would lose cells; effect undetermined. |

The switches `--herzschlag`, `--zweitprogramm`, `--karenz=const:K` and
`--interning` violate H1–H4 **deliberately** and are the executable falsifiers
(§8). They are not conveniences. They sit in the artifact so that the
break can be demonstrated instead of asserted.

*Addition (2026-12-02):* H1 and H2 are one way to meet the condition, not the only one.
Attribution meets it too: the host attributes every step to its program, and the step
rule of §2 ripens only cells of the same program; host steps ripen nothing. Under that
rule a heartbeat and a second program change no output, and in the closed world the
rule changes nothing. The reference host keeps H1 and H2 and `karenz.py` is unchanged;
the attributed variant lives in `offene_welt.py`, see [`OPEN_WORLD.md`](OPEN_WORLD.md).

---

## 6. Demo — what happens on screen

One call, `karenz demo`, runs five programs and prints one line per program.
Target: under a minute, without explanation by anyone present.

### D1 `naiv.krz` — the reference

```
a := 6                  # S1  kegel{a}      karenz 1
b := 7                  # S2  kegel{b}      -> reife(a)=1
p := a * b              # S3  kegel{a,b,p}  karenz 3, reife 0
m := 6                  # S4  disjoint      -> reife(p)=1
n := m + m              # S5  disjoint      -> reife(p)=2
o := n + n              # S6  disjoint      -> reife(p)=3
zeige p                 # 3 >= 3
```
**Output: `42`.** Three ballast steps are exactly the karenz of `p`.
With two ballast steps the same program stays silent — one line of difference.

The ballast deliberately uses the same literal `6` as `a`. Without interning
those are two different cells and everything is disjoint. Under `--interning`
(H3) it is the same cell, the ballast falls into the kegel of `p`, and exactly
this file goes silent — T2 is thereby a switch flip on the demo program rather
than a special file.

### D2 `optimiert.krz` — the same computation, ballast removed

```
a := 6
b := 7
p := a * b
zeige p
```
**Output: `unreif (reife 0 / karenz 3)`.**
The difference from D1 is exactly what every optimiser does first: remove dead
code. `m`, `n`, `o` are used nowhere.

### D3 `mehr_muehe.krz` — a hundred steps, all of them on the target

```
a := 6
b := 7
p := a * b
z := 0                  # kegel{z}, disjoint -> reife(p)=1
wiederhole 100: p := p + z
zeige p
```
Each iteration binds `p` to a new cell with
`kegel = {new} ∪ kegel(p_old) ∪ {z}`; the karenz grows by 1 per iteration, the
reife stays 0, because every one of these steps lies inside the cell's own
kegel.

**Output: `unreif (reife 0 / karenz 104)`.**
A hundred times more work, and the value is further away than in D2. That is
the sign reversal against every proof-of-work gate, live on screen.

### D4 `duplikat.krz` — the program falsifier, shipped along

```
a := 6
b := 7
p := a * b              # karenz 3
c := 6                  # disjoint -> reife(p)=1
d := 7                  # disjoint -> reife(p)=2
q := c * d              # disjoint -> reife(p)=3
zeige p                 # 42
zeige q                 # unreif (reife 0 / karenz 3)
```
**Output: `42` and `unreif (reife 0 / karenz 3)`.**
The work that made `p` readable was **useful** — it computed the same result a
second time. That refutes "only useless work pays". Of two identical values
exactly one is readable. It stands in the demo like this because it narrows the
claim and is not to be explained away.

### D5 `optimiert.krz --herzschlag` — the embedding falsifier

The program from D2, **unchanged**. Before each instruction the host injects `K`
cells `h_i := 0` with `kegel = {h_i}`, disjoint from everything — the model of
an environment ticking at its own rate (GC thread, telemetry, idle loop).
Default `K = 3`.

Since `p` comes into being at the third-to-last instruction and only `zeige p`
follows, exactly **`reife(p) = K`** holds. The break is therefore sharp and not
accidental: it occurs precisely from `K ≥ karenz(p) = 3` on.

**Output at `K = 3`: `42`.**
No program text changed, no substrate rule violated, all instruction-set tests
green — and the thesis is invisible. The break sits in the wiring. The full
sweep `K = 0,1,2,3` runs as T3 in §8.

### Expected complete output

```
D1  naiv.krz                     42
D2  optimiert.krz                unreif (reife 0 / karenz 3)
D3  mehr_muehe.krz               unreif (reife 0 / karenz 104)
D4  duplikat.krz                 42   |   q: unreif (reife 0 / karenz 3)     [leak 6.1]
D5  optimiert.krz --herzschlag   42                                          [break 6.4]

D1 vs D2:   removing ballast takes the program's own output away.
D2 vs D3:   effort spent on the target removes the target.
D4 and D5:  the two places where the claim does not hold.
```

---

## 7. What is expressly not optimised

The ripening scan in §2 is O(|cells| · |kegel|) per step. The obvious
optimisations are all forbidden, because they change the rule instead of
speeding it up:

* **Kegel as a bitset with a shared root node** — would connect everything.
* **Literal deduplication** — H3, kegel collapse.
* **Collecting dead cells** — H5, changes the bookkeeping.
* **Computing ripening lazily at `zeige`** — would lose the order of creation
  and with it the statement "ripens *since* its creation".

A correct speed-up (kegel as interval sets, incremental disjointness indices) is
possible and uninteresting. It does not belong in v0.

---

## 8. Falsification suite (part of the artifact, not an appendix)

`karenz falsifiziere` runs and prints, for each point, *expected* against
*observed*.

| Test | Violates | Expected | Meaning of a deviation |
|---|---|---|---|
| `T1 duplikat` | — | `p` → `42`, `q` → `unreif 0/3` | If the break fails to appear, the notion of kegel is narrower than documented. |
| `T2 interning` | H3 | `naiv.krz` drops from `42` to `unreif 0/3` | If it stays readable, the kegel does not collapse as claimed. |
| `T3 herzschlag` | H2 | `K=0,1,2` → `unreif K/3`; `K=3` → `42` | If the series deviates, my account of the source of ripening is wrong. |
| `T4 zweitprogramm` | H1 | `optimiert.krz` → `42` | If it stays silent, the single-program assumption does not count as load-bearing. |
| `T5 karenz=const:1` | H4 | `karenz 104` → `karenz 1` | If the karenz keeps growing, I explain the antimonotonicity wrongly. |
| `T6 zeige-ist-schritt` | §3 | third `zeige p` → `42` | If it stays silent, the justification in §3 is superfluous. |

T3 and T4 attack the embedding, T2 and T5 the configuration, T1 and T6 the
program and the semantics respectively. A green instruction-set suite alone
would never have produced T2–T5 — that is the reason it runs along.

T3 and T4 show the same result with a different origin of the steps: once host
environment work, once a second user. **The substrate cannot distinguish the
two** — it sees only kegel. That is the precise form of the context assumption
that carries the thesis.

---

## 9. Implementation (built)

One file, Python 3, no dependencies, no installation.

```
karenz.py                 Cell/World §1 · step rule §2 · reading §3 ·
                          parse §4 · host+switches §5 · demo §6 · falsifiziere §8
programme/  naiv.krz  optimiert.krz  mehr_muehe.krz  duplikat.krz
            lesen_lesen.krz (T6)     zweit.krz (T4)
```

```
python3 karenz.py demo            # §6, five lines, under a minute
python3 karenz.py falsifiziere    # §8, six falsifiers
python3 karenz.py beweise         # BEWEIS.md §4, invariants I0-I5, negative control, sensitivity
python3 karenz.py lauf programme/naiv.krz [--herzschlag[=K]] [--interning]
                                         [--karenz=const:K] [--zeige-ist-schritt]
                                         [--zweitprogramm=FILE]
```

The bounding theorem — the statement about **all** runs instead of individual
ones — is in [BEWEIS.md](./BEWEIS.md): `zeige z` succeeds only if at least
`|kegel(z)|` cone-foreign steps have taken place, and a run with a successful
reading comprises at least `2·|kegel(z)|` steps. Theorem 5 there shows at the
same time that this bound is tight and that it can be settled by **recomputing**
`z` — which turns D4 from a leak into a theorem.

**Acceptance criterion met.** `demo` prints the table from §6 character for
character; `falsifiziere` confirms all six expectations from §8 — including T1
and T3/T4, which narrow the claim. All six expectations were fixed before
building. ~~and were not adjusted afterwards to fit what was observed; the only
corrections concerned~~ Two were corrected afterwards, and both corrections are stated
here *(Correction 2026-11-30: the struck wording said "not adjusted" and then listed two
adjustments)*: T2 (the original wording "no value ever becomes readable"
was too strong — interning collapses only kegel with *equal* literals) and the
rate `K` of the heartbeat, which the specification had not quantified.

---

## Appendix A — Rejected families of premises

Anchored in full in `CONCEPT.md` §3; here the reasons, so that this document
stays readable on its own.

**A1 — Instructions are the scarce resource, execution consumes them.**
Failed F1. X = *Chemical Abstract Machine* (Berry/Boudol), *linear logic
programming* (Lolli, Celf), *multiset rewriting*. Anyone given only "CHAM"
builds multisets of terms whose reactions consume reagents and produce products
— behaviourally equivalent, without the premise having contributed anything.

**A2 — Equality is not given but must be witnessed.**
Failed F1. X = *Martin-Löf identity type* / *setoid*. Anyone given only
"propositional equality, no decidable `==`" builds exactly that: equality as a
type, proofs as values, comparison only with a witness.

**A3 — A value arises only as the coincidence of two independent proposals.**
F1 would have held (the move "no literals, no unary construction" is not
produced by the *join calculus*, *Linda* or *byzantine quorum*). Failed **F3**:
"independent" is not checkable in the substrate — a program forks and proposes
the same thing twice. What remains is "binary constructors with an equality
condition", that is, a redundant arity with a name put on it: decoration. The
rest would then fall to F1 against *n-of-m voting*.

**A4 — There are no constants; every value comes from a noisy measurement.**
Failed F1, as predicted in the task statement. X = *I/O effect*,
*nondeterministic automaton with an oracle*, *probabilistic programming* — each
of these generates the design completely.

**Also rejected: one reading inside the chosen family.**
The stronger claim *"a program cannot suffice unto itself; it needs a stranger"*
is not covered by the premise. Ballast that a program writes for itself is
cone-foreign to it and ripens its values. This reading fell before the design,
not afterwards.
