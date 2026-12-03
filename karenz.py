#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KARENZ v0 -- reference implementation of DESIGN.md.

Constitutive property:
    A value becomes readable solely through computation steps whose dependency
    cone is disjoint from its own; work on the value itself never pays, it
    raises the price.

Three terms stay German because they carry the thesis, not the mechanics:
    karenz   the waiting period after which a claim arises; the threshold, = |kegel|
    reife    ripeness; the counter of foreign steps
    kegel    the dependency cone

Calls:
    python3 karenz.py demo
    python3 karenz.py falsifiziere
    python3 karenz.py beweise
    python3 karenz.py lauf programme/naiv.krz [SWITCH ...]

Switches (each deliberately violates one guarantee of the host contract,
DESIGN.md paragraph 5 -- they are falsifiers, not conveniences):
    --herzschlag[=K]        H2: K environment steps per instruction (default 3)
    --zweitprogramm=FILE    H1: second tenant of the same world, 3 steps per instruction
    --interning             H3: equal literals share one cell
    --karenz=const:K        H4: fixed karenz threshold instead of |kegel|
    --zeige-ist-schritt     breaks paragraph 3: reading creates a fresh cell
"""

import sys
import os
import random

OPS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
}


# --------------------------------------------------------------------------
# Paragraph 1 -- state model
# --------------------------------------------------------------------------

class Cell(object):
    __slots__ = ("id", "value", "kegel", "karenz", "reife", "args")

    def __init__(self, cid, value, kegel, karenz, args=()):
        self.id = cid
        self.value = value
        self.kegel = kegel          # frozenset[Id]; always contains its own id
        self.karenz = karenz
        self.reife = 0
        self.args = args            # only for the recount in beweise()


class World(object):
    """Closed world.

    Cells are never removed (H5). The list index is the id; ids are never
    reused. Rebinding a name hides the old cell but does not delete it -- the
    old cell keeps ripening along.
    """

    def __init__(self, karenz_const=None, interning=False, zeige_ist_schritt=False):
        self.cells = []
        self.env = {}               # (room, name) -> Id
        self.steps = 0
        self.karenz_const = karenz_const            # set   => H4 broken
        self.interning = interning                  # True  => H3 broken
        self.zeige_ist_schritt = zeige_ist_schritt  # True  => paragraph 3 broken
        self._interned = {}
        self.log = []               # per 'zeige': (cid, reife, karenz, cells_at_read, success)

    # ---- Paragraph 2 -- the only nontrivial rule -------------------------
    def _create(self, value, argids):
        tid = len(self.cells)
        kegel = {tid}
        for a in argids:
            kegel |= self.cells[a].kegel
        kegel = frozenset(kegel)

        if self.karenz_const is None:
            karenz = len(kegel)
        else:
            karenz = self.karenz_const

        t = Cell(tid, value, kegel, karenz, tuple(argids))

        # Ripening: ONLY here, ONLY for cone-disjoint cells.
        for z in self.cells:
            if not (kegel & z.kegel):
                z.reife += 1

        self.cells.append(t)
        self.steps += 1
        return tid

    # ---- Instructions that are steps ------------------------------------
    def literal(self, value):
        if self.interning and value in self._interned:
            return self._interned[value]       # H3 break: NO step
        tid = self._create(value, ())
        if self.interning:
            self._interned[value] = tid
        return tid

    def binop(self, op, xid, yid):
        value = OPS[op](self.cells[xid].value, self.cells[yid].value)
        return self._create(value, (xid, yid))

    def tick(self):
        """Environment step of the host. Charged to no user cell -> H2 break."""
        return self._create(0, ())

    # ---- Paragraph 3 -- reading is not a step ---------------------------
    def zeige(self, room, name):
        if self.zeige_ist_schritt:
            self._create(0, ())                # break: reading pays for itself
        cid = self.env[(room, name)]
        z = self.cells[cid]
        success = z.reife >= z.karenz
        self.log.append((cid, z.reife, z.karenz, len(self.cells), success))
        if success:
            return str(z.value)
        return "unreif (reife %d / karenz %d)" % (z.reife, z.karenz)

    def stand(self, room, name):
        z = self.cells[self.env[(room, name)]]
        return "%s: reife %d / karenz %d / kegel %d" % (
            name, z.reife, z.karenz, len(z.kegel))


# --------------------------------------------------------------------------
# Paragraph 4 -- instruction set
# --------------------------------------------------------------------------

def parse_one(line, no):
    t = line.split()
    if len(t) == 2 and t[0] in ("zeige", "stand"):
        return (t[0], t[1])
    if len(t) == 3 and t[1] == ":=":
        return ("lit", t[0], int(t[2]))
    if len(t) == 5 and t[1] == ":=" and t[3] in OPS:
        return ("bin", t[0], t[2], t[3], t[4])
    raise SyntaxError("line %d: %r" % (no, line))


def parse(source):
    """'wiederhole N: <instr>' is a purely syntactic macro."""
    instrs = []
    for no, raw in enumerate(source.splitlines(), 1):
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        if line.startswith("wiederhole "):
            head, rest = line.split(":", 1)
            n = int(head.split(None, 1)[1])
            if n < 0:
                # Added 2026-12-03: a negative count used to parse as nothing.
                raise SyntaxError("line %d: wiederhole needs a count of 0 or more" % no)
            instrs.extend([parse_one(rest.strip(), no)] * n)
        else:
            instrs.append(parse_one(line, no))
    return instrs


def load(path):
    with open(path, "r", encoding="utf-8") as f:
        return parse(f.read())


def execute(world, ins, room="1"):
    """Executes one instruction; returns output text or None."""
    kind = ins[0]
    if kind == "lit":
        world.env[(room, ins[1])] = world.literal(ins[2])
        return None
    if kind == "bin":
        _, target, x, op, y = ins
        xid = world.env[(room, x)]
        yid = world.env[(room, y)]
        world.env[(room, target)] = world.binop(op, xid, yid)
        return None
    if kind == "zeige":
        return world.zeige(room, ins[1])
    if kind == "stand":
        return world.stand(room, ins[1])
    raise SyntaxError(repr(ins))


# --------------------------------------------------------------------------
# Paragraph 5 -- the reference host
# --------------------------------------------------------------------------

def lauf(world, instrs, herzschlag=0, foreign=None, rate=3):
    """H1..H5 hold as long as herzschlag == 0 and foreign is None."""
    outputs = []
    foreign_iter = iter(foreign) if foreign is not None else None
    for ins in instrs:
        for _ in range(herzschlag):
            world.tick()
        if foreign_iter is not None:
            for _ in range(rate):
                nxt = next(foreign_iter, None)
                if nxt is None:
                    break
                execute(world, nxt, room="2")
        a = execute(world, ins, room="1")
        if a is not None:
            outputs.append(a)
    return outputs


def start(path, herzschlag=0, zweit=None, interning=False,
          karenz_const=None, zeige_ist_schritt=False):
    world = World(karenz_const=karenz_const, interning=interning,
                  zeige_ist_schritt=zeige_ist_schritt)
    foreign = load(zweit) if zweit else None
    return lauf(world, load(path), herzschlag=herzschlag, foreign=foreign), world


# --------------------------------------------------------------------------
# Paragraph 6 -- demo
# --------------------------------------------------------------------------

HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda name: os.path.join(HERE, "programme", name)


def demo():
    d1 = start(P("naiv.krz"))[0]
    d2 = start(P("optimiert.krz"))[0]
    d3 = start(P("mehr_muehe.krz"))[0]
    d4 = start(P("duplikat.krz"))[0]
    d5 = start(P("optimiert.krz"), herzschlag=3)[0]

    print("D1  naiv.krz                     %s" % d1[0])
    print("D2  optimiert.krz                %s" % d2[0])
    print("D3  mehr_muehe.krz               %s" % d3[0])
    print("D4  duplikat.krz                 %s   |   q: %s     [leak 6.1]" % (d4[0], d4[1]))
    print("D5  optimiert.krz --herzschlag   %s%s[break 6.4]"
          % (d5[0], " " * max(1, 44 - len(d5[0]))))
    print("")
    print("D1 vs D2:   removing ballast takes the program's own output away.")
    print("D2 vs D3:   effort spent on the target removes the target.")
    print("D4 and D5:  the two places where the claim does not hold.")


# --------------------------------------------------------------------------
# Paragraph 8 -- falsification suite
# --------------------------------------------------------------------------

def _check(no, name, breaks, expected, observed, reading):
    ok = (expected == observed)
    print("%s %-18s violates %-14s %s" % (no, name, breaks, "OK" if ok else "DEVIATION"))
    print("      expected : %s" % expected)
    print("      observed : %s" % observed)
    print("      %s" % reading)
    print("")
    return ok


def falsifiziere():
    results = []

    # T1 -- duplicate. Expected break of the strong reading, shipped along.
    d4 = start(P("duplikat.krz"))[0]
    results.append(_check(
        "T1", "duplikat", "--",
        ["42", "unreif (reife 0 / karenz 3)"], d4,
        "p is readable, paid for by a recomputation of THE SAME result. "
        "'cone-foreign' is not 'useless'. Of two identical values exactly one is readable."))

    # T2 -- interning. naiv.krz uses the same literal 6 for its ballast as a does.
    without = start(P("naiv.krz"))[0][0]
    interned = start(P("naiv.krz"), interning=True)[0][0]
    results.append(_check(
        "T2", "interning", "H3",
        ["42", "unreif (reife 0 / karenz 3)"], [without, interned],
        "Literal deduplication drops the ballast into the kegel of p. "
        "A value coincidence in unrelated code makes the program go silent."))

    # T3 -- heartbeat. reife(p) == K exactly; karenz of p is 3.
    sweep = [start(P("optimiert.krz"), herzschlag=k)[0][0] for k in range(4)]
    results.append(_check(
        "T3", "herzschlag", "H2",
        ["unreif (reife 0 / karenz 3)", "unreif (reife 1 / karenz 3)",
         "unreif (reife 2 / karenz 3)", "42"], sweep,
        "K=0..3 environment steps per instruction. From K >= karenz(p) on, the thesis "
        "is invisible without a substrate rule being violated or a single character in "
        "the program being changed."))

    # T4 -- second tenant. Same effect as T3, only with genuine user work.
    second = start(P("optimiert.krz"), zweit=P("zweit.krz"))[0][0]
    results.append(_check(
        "T4", "zweitprogramm", "H1",
        "42", second,
        "The substrate does not distinguish environment steps from the steps of a "
        "second tenant. The antagonism between efficiency and readability holds only "
        "in a closed single-program world."))

    # T5 -- fixed karenz. The antimonotonicity disappears.
    free = start(P("mehr_muehe.krz"))[0][0]
    fixed = start(P("mehr_muehe.krz"), karenz_const=1)[0][0]
    results.append(_check(
        "T5", "karenz=const:1", "H4",
        ["unreif (reife 0 / karenz 104)", "unreif (reife 0 / karenz 1)"], [free, fixed],
        "Without the binding karenz = |kegel| the price no longer grows with one's own "
        "effort. The sign reversal against proof-of-work is then gone."))

    # T6 -- reading as a step.
    normal = start(P("lesen_lesen.krz"))[0]
    broken = start(P("lesen_lesen.krz"), zeige_ist_schritt=True)[0]
    results.append(_check(
        "T6", "zeige-ist-schritt", "Par. 3",
        [["unreif (reife 0 / karenz 3)"] * 3,
         ["unreif (reife 1 / karenz 3)", "unreif (reife 2 / karenz 3)", "42"]],
        [normal, broken],
        "If reading were a step, a program could read itself ripe by merely repeating "
        "the read. That is why 'zeige' is not a step."))

    print("%d of %d expectations confirmed." % (sum(results), len(results)))
    print("T1 narrows the claim, T2..T6 show what it hangs on.")
    return all(results)


# --------------------------------------------------------------------------
# BEWEIS.md -- machine cross-check of the bounding theorem
# --------------------------------------------------------------------------

def _kegel_recount(world):
    """Independent recount of every kegel from the argument trace alone
    (BEWEIS.md par. 1). Does NOT read the stored kegel sets -- otherwise a wrong
    kegel would pass every invariant that is counted against it."""
    k = []
    for c in world.cells:
        s = {c.id}
        for a in c.args:
            s |= k[a]
        k.append(frozenset(s))
    return k


def _foreign_count(k, cid, upto):
    """Independent recount: steps after z (exclusive up to 'upto') that are
    cone-foreign to z, on the recounted kegels. Does NOT use the incremental
    counters."""
    kz = k[cid]
    n = 0
    for kt in k[cid + 1:upto]:
        if not (kt & kz):
            n += 1
    return n


def check_invariants(world):
    """Returns the list of violated invariants (empty = everything holds)."""
    v = []
    n = len(world.cells)
    k = _kegel_recount(world)

    for z in world.cells:
        # I0 -- frame: the stored kegel is the one the argument trace determines.
        if z.kegel != k[z.id]:
            v.append(("I0", z.id, len(z.kegel), len(k[z.id])))
        # I1 -- theorems 1+2: reife(z) counts exactly the cone-foreign steps after z.
        foreign = _foreign_count(k, z.id, n)
        if z.reife != foreign:
            v.append(("I1", z.id, z.reife, foreign))
        # I2 -- karenz(z) = |kegel(z)|
        if z.karenz != len(z.kegel):
            v.append(("I2", z.id, z.karenz, len(z.kegel)))
        # I3 -- theorem 2: every argument has a strictly smaller kegel
        for a in z.args:
            if not (len(world.cells[a].kegel) < len(z.kegel)):
                v.append(("I3", z.id, a, len(world.cells[a].kegel), len(z.kegel)))

    for (cid, reife, karenz, n_at_read, success) in world.log:
        foreign = _foreign_count(k, cid, n_at_read)
        # I4 -- theorem 4: the read gate hangs on the independently recounted foreign work
        if success != (foreign >= karenz):
            v.append(("I4", cid, success, foreign, karenz))
        # I5 -- corollary: a successful read presupposes >= 2*karenz steps
        if success and n_at_read < 2 * karenz:
            v.append(("I5", cid, n_at_read, 2 * karenz))
    return v


def _random_program(rng, length):
    names = []
    instrs = []
    for _ in range(length):
        w = rng.random()
        if not names or w < 0.30:
            target = "v%d" % len(names)
            instrs.append(("lit", target, rng.randint(0, 9)))
            names.append(target)
        elif w < 0.75:
            x = rng.choice(names)
            y = rng.choice(names)
            if rng.random() < 0.25:            # rebinding -- the D3 shape
                target = rng.choice(names)
            else:
                target = "v%d" % len(names)
                names.append(target)
            instrs.append(("bin", target, x, rng.choice(sorted(OPS)), y))
        else:
            instrs.append(("zeige", rng.choice(names)))
    return instrs


def _break(world, which, rng):
    """Breaks the named invariant in a recorded run, in place, so that the
    checker has something to find. Returns False if the run offers nothing to
    break it on (no computed cell, or no reading)."""
    cells = world.cells
    built = [c for c in cells if c.args]
    if which == "I0":                      # a kegel that forgot its ancestors
        if not built:
            return False
        c = rng.choice(built)
        c.kegel = frozenset([c.id])
    elif which == "I1":                    # one foreign step too many credited
        rng.choice(cells).reife += 1
    elif which == "I2":                    # a threshold off by one
        rng.choice(cells).karenz += 1
    elif which == "I3":                    # a kegel no larger than its argument's
        if not built:
            return False
        c = rng.choice(built)
        c.kegel = cells[c.args[0]].kegel
    elif which in ("I4", "I5"):
        if not world.log:
            return False
        i = rng.randrange(len(world.log))
        cid, reife, karenz, n_at_read, success = world.log[i]
        if which == "I4":                  # the read gate answering wrongly
            world.log[i] = (cid, reife, karenz, n_at_read, not success)
        else:                              # a read that succeeded too early
            world.log[i] = (cid, reife, karenz, 2 * karenz - 1, True)
    return True


def beweise(runs=2000, length=15, seed=20260809):
    rng = random.Random(seed)

    violated = 0
    readings = 0
    succeeded = 0
    for _ in range(runs):
        world = World()
        lauf(world, _random_program(rng, length))
        readings += len(world.log)
        succeeded += sum(1 for p in world.log if p[4])
        if check_invariants(world):
            violated += 1

    print("Main run    : %d random programs of %d instructions" % (runs, length))
    print("              %d readings of which %d succeeded" % (readings, succeeded))
    print("              invariant violations: %d" % violated)

    # Negative control: a suite that can never fail proves nothing.
    # --karenz=const:1 violates I2 by construction -- the checker MUST see it.
    rng2 = random.Random(seed + 1)
    caught = 0
    controls = 200
    for _ in range(controls):
        world = World(karenz_const=1)
        lauf(world, _random_program(rng2, length))
        if any(x[0] == "I2" for x in check_invariants(world)):
            caught += 1

    print("Control run : %d runs under --karenz=const:1 (violates I2 deliberately)" % controls)
    print("              caught by the checker: %d" % caught)

    # Sensitivity: the control above breaks one invariant, through the substrate.
    # That shows the checker can see I2 -- and nothing about the other five. Here
    # each invariant is broken on purpose in recorded runs, and the checker has to
    # name exactly that one. A check that cannot fire proves nothing.
    rng3 = random.Random(seed + 2)
    sensitivity = []
    for inv in ("I0", "I1", "I2", "I3", "I4", "I5"):
        applicable = hit = 0
        for _ in range(controls):
            world = World()
            lauf(world, _random_program(rng3, length))
            if not _break(world, inv, rng3):
                continue
            applicable += 1
            if any(x[0] == inv for x in check_invariants(world)):
                hit += 1
        sensitivity.append((inv, hit, applicable))

    print("Sensitivity : each invariant broken on purpose in recorded runs")
    print("              " + "   ".join("%s %d/%d" % t for t in sensitivity))

    ok = (violated == 0 and caught == controls and
          all(a > 0 and h == a for (_, h, a) in sensitivity))
    print("")
    if ok:
        print("Invariants I0-I5 hold; the checker fires on a deliberate break of each.")
        print("That is a cross-check of the bounding theorem in BEWEIS.md, not a proof.")
    else:
        print("FAILURE -- see BEWEIS.md, Reach.")
    return ok


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def main(argv):
    if len(argv) < 2:
        print(__doc__.strip())
        return 0
    command = argv[1]

    if command == "demo":
        demo()
        return 0
    if command == "falsifiziere":
        return 0 if falsifiziere() else 1
    if command == "beweise":
        return 0 if beweise() else 1
    if command == "lauf":
        if len(argv) < 3:
            print("lauf needs a program file")
            return 2
        path = argv[2]
        opt = dict(herzschlag=0, zweit=None, interning=False,
                   karenz_const=None, zeige_ist_schritt=False)
        for a in argv[3:]:
            if a == "--herzschlag":
                opt["herzschlag"] = 3
            elif a.startswith("--herzschlag="):
                opt["herzschlag"] = int(a.split("=", 1)[1])
            elif a.startswith("--zweitprogramm="):
                opt["zweit"] = a.split("=", 1)[1]
            elif a == "--interning":
                opt["interning"] = True
            elif a.startswith("--karenz=const:"):
                opt["karenz_const"] = int(a.split(":", 1)[1])
            elif a == "--zeige-ist-schritt":
                opt["zeige_ist_schritt"] = True
            else:
                print("unknown switch: %s" % a)
                return 2
        outputs, world = start(path, **opt)
        for a in outputs:
            print(a)
        print("-- %d steps, %d cells" % (world.steps, len(world.cells)))
        return 0

    print("unknown command: %s" % command)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
