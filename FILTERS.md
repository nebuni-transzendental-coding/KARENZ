# The three filters F1–F3

An English translation of the filter section of the task statement
[`process/ENTWICKLUNGSPROMPT.md`](process/ENTWICKLUNGSPROMPT.md), written by Jonas
Landeck and given unchanged to both threads (see [`process/`](process/)). The German
original is authoritative; this translation was made on 2026-10-08 so that the
criteria the three artifacts are measured by can be read without German. Emphasis in
capitals follows the original.

---

## Preliminary note on the standard

REDUCIBILITY IS NOT A CRITERION FOR EXCLUSION. Every computable system can be reduced to
functions and flags — that follows from Church–Turing and applies to linear logic,
ownership types and the λ-calculus just as much. A filter that classifies Girard as
decoration measures the wrong thing.

The enemy is not reducibility but DECORATION: a mechanism that would be identical
without the premise, with the name pinned on afterwards.

## F1 — The generation test (primary, decisive)

**Choice of X (not negotiable):** X is the category an engineer would name on LOOKING AT
the finished artifact — "ah, basically an X". Not the coarsest category you can
justify ("a computing system"), and not one that already contains your own move. The
granularity is bound to what is recognisable, not to your discretion. Name 2–3 such X.

**The thought experiment, per X:**

> A competent engineer is given ONLY the description X — nothing else of your design.
> Do they build this artifact, or something recognisably different?
>
> - They build it → FAILED. X generates the artifact; the premise was superfluous, it
>   only named afterwards.
> - They build something else → name the CONCRETE move that X does not produce.

"They build it" means: they build a BEHAVIOURALLY EQUIVALENT thing. Cosmetic differences do
not count — other names, other syntax, Greek letters on the operations rescue nothing.

**The derivation chain (the actual checkpoint):** the move that X does not produce must
be shown to be FORCED:

```
premise (from step 1)  →  forces this move  →  move is missing in X
```

Both arrows must hold. Check the first one critically yourself: does the premise really
force the move, or have you paired two things afterwards that happen to fit? A move
without an origin in the premise is mere quirkiness — a quirky esolang, not a
premise-generated substrate. The move must moreover be PERVERSE in engineering terms:
not motivated by expediency, rather a hindrance. If you cannot name such a move but only
"X is more general than mine", the test has failed.

**Why forwards rather than backwards:** every artifact can be subsumed under a category
afterwards — capturing always works. Generating does not. Only the forward direction
carries information.

## F2 — The anti-gaming mirror (cross-check on F1)

F1 can be gamed by choosing X too coarse. F2 catches exactly that.

Question: does any reduction X predict the SURPRISING behaviour — the reason the artifact
is shown at all — or only a superclass property?

- Only a superclass → let through.
- A finer X captures the surprise → **your X in F1 was chosen too coarse.** Repeat F1
  with this recognisably closer X. If F1 then fails, the result is "failed" — not
  "warning".

An example of the blur at the boundary: "affine types" predicts that values cannot be
used twice, and so would wrongly knock out Rust's ownership if it decided alone. That is
why F2 never decides alone — it sends you back into F1 with a better X.

## F3 — Falsifiers BEFORE building

Name the concrete observation that would refute your claim — INCLUDING CONFIGURATION AND
EMBEDDING ATTACKS, not only programs.

A lesson paid for dearly: a claim can be false while the test suite is completely green,
if the suite checks only the instruction set and never how the machine is wired. The
break there came not through a violation of a rule but through a wiring that no test
case produced. So always ask: which assumption about the CONTEXT carries my thesis — and
what happens if it is violated?

---

The rest of the task statement — a process in five steps (premise survey, stress test,
falsification sketch, commitment, and only then code), the anti-overclaim rule and the
provision that a clean negative result is a full result — is in the German original.
The "lesson paid for dearly" in F3 is ANANKE's `peer === self` break.
