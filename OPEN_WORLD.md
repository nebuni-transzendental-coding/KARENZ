# Open world — a fourth filter, and what it does to KARENZ

**Status:** 5/5 predictions confirmed, written before the script existed (`python3 offene_welt.py`, 2026-12-02)
**Result in one line:** KARENZ holds in an open world if every step is attributed to its
program; without attribution it degrades into a cost-proportional cooldown.
**Applied since:** to ANANKE, the first artifact it was not written against — see *Since then* at the end

---

## Where this comes from

On 2026-12-02 a critique of the three artifacts by another model (Grok, xAI) demanded
that an artifact "not only work in a deliberately closed single-program / trusted-host
world". Its yardstick — "if the reduction is complete, the artifact has failed" — is
the one the task statement rejects in its first sentence (`FILTERS.md`), and is not
taken over. The demand for an open world is.

The filter below was written by Claude Opus 5.5 in the same session, **with KARENZ in
view**: T3 and T4 were known when it was formulated. It is not part of Jonas Landeck's
task statement in `process/`, which stays unchanged. Whether F4 sifts — whether it can
fail an artifact — this case does not show. That needs an artifact it was not written
against (ANANKE, PhiloScript).

---

## F4 — Open world (draft)

F3 asks which assumption about the CONTEXT carries the thesis. F4 violates that
assumption on purpose — and asks what is left of F1 afterwards.

**Open.** Choose at least one opening that fits the artifact's embedding:

- an unattributed source of steps (scheduler, GC, timer, network),
- a second, independent program in the same world,
- a host that keeps its contract only in part.

Write down per opening what you expect BEFORE the run — as in F3.

**Three outcomes.**

**(a) The SURPRISING behaviour survives without addition.** Passed.

**(b) It survives only with an added mechanism M.** Two checks:

1. *Is M inert in the closed world?* Every run without an opening must print the same
   under M, character for character. Then M only restores the condition under which the
   premise works — containment. It may be a standard technique (isolation, attribution),
   but it must be named as a host contract, and the claim narrows to "holds under M".
   If M changes even one closed run, M is a redesign: F1–F3 again, on artifact + M.
2. *Does M contradict the premise?* An M that violates the premise to rescue the
   behaviour is a patch: failed.

**(c) It breaks, and no admissible M rescues it.** Not a failure of the report but a
result — then F1/F2 on what is LEFT in the open world: which partial property survives,
and does a finer X predict exactly that? The closed world must then be stated as the
CONDITION of the generative part, not as a simplification.

**If F1 has already failed** (*added 2026-12-02, after applying F4 to ANANKE*): apply
F4 to the claim the artifact still makes — for ANANKE, the binding claim.

**What F4 does not demand:** that the artifact pass in the open world. It forbids only
passing the closed world off as a simplification when it is in truth the condition.

---

## Predictions, written before the run

Derived from `karenz.py` and `programme/`, not measured. Heartbeat K: K host steps
before every instruction (H2 broken). The order — predictions first, then the script —
is stated here, not proven by a commit; both were committed together.

**M (attribution):** a step ripens only cells of the same program; host steps ripen
nothing.

- **V1 — heartbeat without M.** For K = 0…5: D1 always readable, D2 from K ≥ 3, D3 for
  none of these K (karenz 104, reife = K). *Refuted if* D3 becomes readable at some
  K < 104, or D2 at K < 3.
- **V2 — duplicate without M.** q readable from K ≥ 2 (reife 2K, karenz 3): "of two
  identical values exactly one is readable" ends at K = 2. *Refuted if* q is readable at
  K = 1 or not at K = 2.
- **V3 — F2 on what is left (argument).** ~~Aging per value (X_d) predicts what is
  left.~~ See the correction below.
- **V4 — with M.** (i) In the closed world M is inert: demo identical, 0 invariant
  violations on the `beweise` main run. (ii) Under heartbeat K = 0…5 and under a second
  program, D1–D4 are identical with the closed world. *Refuted by* any deviation.
  (ii) holds by construction of M; it carries weight only together with (i).
- **V5 — premise check for M (argument).** The constitutive property says *solely
  through* cone-disjoint steps — a necessary condition, not a sufficient one. M excludes
  foreign steps but lets no in-cone step pay: it does not violate the premise. Nor does
  the premise force M; M comes from expediency. Expected verdict: outcome (b).

---

## Run

`python3 offene_welt.py`, 2026-12-02, Python 3.12.8. `karenz.py` is untouched; the script
imports it.

| | Result |
|---|---|
| V1 | confirmed. D1 always readable, D2 from K = 3, D3 never at K = 0…5. |
| V2 | confirmed. q readable from K = 2; at K = 1 `reife 2 / karenz 3`. |
| V4 (i) | confirmed. Demo identical; 2000 random programs: 0 differing outputs, 0 invariant violations. Negative control: the same comparison under K = 1 sees a difference in 1716 of 2000 programs — it can fire. |
| V4 (ii) | confirmed. Under M, D1–D4 at K = 0…5 and with a second program are identical with the closed world; 2000 random programs with K ∈ 1…5 plus a random second program: 0 deviations. |

**What these confirmations are worth.** V1 and V2 were derived from the code; that they
hold shows the code was read correctly, nothing more. V4 (ii) holds by construction. The
one run with weight is V4 (i): M is inert in the closed world, so it is containment, not
redesign.

### Correction to V3 (after the run, 2026-12-02)

V3 named the wrong X. `CONCEPT.md` §5 already records that an aging in which the kegel
decides what counts as one's own work *contains the move* and is inadmissible as an X.
That was on record when V3 was written, and was missed.

An admissible X for what is left: in the open world without M, environment steps are
always cone-disjoint. Crediting then no longer depends on the kegel — only the threshold
does. What remains is

- **X_e — "a cooldown proportional to the cost of making the value."** A value becomes
  readable once as much environment time has passed since it was made as its making
  cost; program work does not count.

X_e does not contain the move — it knows no cone-foreign credit. That an engineer would
count a value's cost as |kegel| is a judgement (here: yes, as the size of its
derivation), not a measurement.

Measured *after* the run, not predicted: KARENZ in the open world without M against X_e
(a world in which only host steps ripen), 2000 random programs of 15 instructions.

| K | programs with identical output | readings identical |
|---|---|---|
| 0 | 294 / 2000 | 3221 / 6860 |
| 1 | 1766 / 2000 | 6611 / 6860 |
| 2 | 1954 / 2000 | 6814 / 6860 |
| 3 | 1992 / 2000 | 6852 / 6860 |
| 5, 8, 13, 21 | 2000 / 2000 | 6860 / 6860 |

*Changed 2026-12-03:* the last column gave percentages; it now gives the counts they came
from — same seed, same run (`python3 offene_welt.py`). No number without its denominator.

Limit: the random programs have small kegels. How fast X_e takes over depends on K
relative to the typical karenz; programs with large kegels need a larger K. The
direction does not change.

---

## Verdict

**Outcome (b), with (c) at its edge.**

- **Without M** (open world, untrusted host): F1 fails. Once the environment ticks about
  as fast as the karenz, X_e predicts every output. The part no X generates —
  cone-foreign credit — is exactly the part the opening washes out. What survives (work
  on the value raises its price) is the part a scheduler predicts too.
- **With M** (attribution per program): KARENZ holds in the open world unchanged. M is
  inert in the closed world, does not violate the premise, and is not forced by it. M is
  standard technique with two halves: a host guarantee — *every step is attributed to
  its program* — and one condition in the ripening rule (`DESIGN.md` §2) — *a step
  ripens only cells of its own program; host steps ripen nothing.* Together they can
  replace H1 and H2 (`DESIGN.md` §5). The second half means the substrate no longer sees
  only kegel: `CONCEPT.md` §6.5 says it cannot tell a second program from the host, and
  under M it can — at the price of a condition the premise does not produce.

**For the claim:** the closed world is not a simplification but the condition of the
generative part. It can, however, be produced by attribution instead of being presupposed
as *one single* world. Before this, the README stated the condition and its only
implementation as one thing.

A host that does not keep attribution cannot be defended against from inside a program.
There KARENZ is a cooldown, and D5 keeps showing it.

---

## Since then (2026-12-02)

F4 was applied to ANANKE, which it was not written against
([ANANKE/OPEN_WORLD.md](https://github.com/nebuni-transzendental-coding/ANANKE/blob/master/OPEN_WORLD.md)).
There it passed unchanged: more contexts, a lossy transport and forging tenants break
nothing, and the open world shows only who the Other is — whoever connected the name
first. Two artifacts, two different outcomes: F4 does not pass everything and does not
fail everything. Two samples, one of them the one it was written against. The run also
found a gap in the wording, now closed above: what to test when F1 has already failed.
