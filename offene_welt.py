#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
offene_welt.py -- "open world". Runs the predictions V1, V2 and V4 in OPEN_WORLD.md.

    python3 offene_welt.py

Leaves karenz.py untouched; imports it. Importable: the lab imports
ZurechnungsWelt and lauf from here. M (attribution) lives only here:
a step ripens only cells of the same program; host steps ripen nothing.
"""

import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import karenz as k  # noqa: E402

HOST = "host"


class ZurechnungsWelt(k.World):
    """World under M. Identical to karenz.World except for the ripening line."""

    def __init__(self, **kw):
        k.World.__init__(self, **kw)
        self.owner = "1"
        self.owners = []

    def _create(self, value, argids):
        tid = len(self.cells)
        kegel = {tid}
        for a in argids:
            kegel |= self.cells[a].kegel
        kegel = frozenset(kegel)
        karenz = len(kegel) if self.karenz_const is None else self.karenz_const
        t = k.Cell(tid, value, kegel, karenz, tuple(argids))
        for z, o in zip(self.cells, self.owners):
            # M: only the same program pays; the host pays nobody.
            if o == self.owner and o != HOST and not (kegel & z.kegel):
                z.reife += 1
        self.cells.append(t)
        self.owners.append(self.owner)
        self.steps += 1
        return tid


def lauf(world, instrs, herzschlag=0, foreign=None, rate=3):
    """karenz.lauf, but tells a ZurechnungsWelt who is stepping."""
    outputs = []
    fi = iter(foreign) if foreign is not None else None
    for ins in instrs:
        world.owner = HOST
        for _ in range(herzschlag):
            world.tick()
        if fi is not None:
            world.owner = "2"
            for _ in range(rate):
                nxt = next(fi, None)
                if nxt is None:
                    break
                k.execute(world, nxt, room="2")
        world.owner = "1"
        a = k.execute(world, ins, room="1")
        if a is not None:
            outputs.append(a)
    return outputs


def run(prog, m, herzschlag=0, zweit=None):
    world = ZurechnungsWelt() if m else k.World()
    foreign = k.load(k.P(zweit)) if zweit else None
    return lauf(world, k.load(k.P(prog)), herzschlag=herzschlag, foreign=foreign)


def run_instrs(instrs, m, herzschlag=0, foreign=None):
    world = ZurechnungsWelt() if m else k.World()
    return lauf(world, instrs, herzschlag=herzschlag, foreign=foreign), world


DEMO = ["naiv.krz", "optimiert.krz", "mehr_muehe.krz", "duplikat.krz"]
results = []


def check(name, ok, detail):
    results.append(ok)
    print("%-4s %s" % ("OK" if ok else "FAIL", name))
    for line in detail:
        print("       " + line)
    print("")


# ---- V3' -- added AFTER the run, not a prediction --------------------------
# X_e "cooldown proportional to manufacturing cost": a value is readable once
# the environment has ticked |kegel| times since it was made; program work is
# ignored. Modelled as a world in which ONLY host steps ripen. How often does
# KARENZ in the open world without M print exactly what X_e prints?

class NurUmgebung(ZurechnungsWelt):
    """X_e: only the host's clock ripens -- cost-proportional cooldown."""

    def _create(self, value, argids):
        tid = len(self.cells)
        kegel = {tid}
        for a in argids:
            kegel |= self.cells[a].kegel
        kegel = frozenset(kegel)
        t = k.Cell(tid, value, kegel, len(kegel), tuple(argids))
        if self.owner == HOST:
            for z in self.cells:
                z.reife += 1
        self.cells.append(t)
        self.owners.append(self.owner)
        self.steps += 1
        return tid


def main():
    """Runs V1, V2, V4 and V3'. Returns the exit code."""
    # ---- V1 -- heartbeat without M ---------------------------------------------
    rows, ok = [], True
    for K in range(6):
        d1, d2, d3 = (run(p, m=False, herzschlag=K)[0] for p in DEMO[:3])
        rows.append("K=%d  D1 %-30s D2 %-30s D3 %s" % (K, d1, d2, d3))
        ok &= (d1 == "42") and ((d2 == "42") == (K >= 3)) and d3.startswith("unreif")
    check("V1  heartbeat without M: D1 always, D2 from K>=3, D3 never (K<=5)", ok, rows)

    # ---- V2 -- duplicate without M ---------------------------------------------
    rows, ok = [], True
    for K in range(4):
        p, q = run("duplikat.krz", m=False, herzschlag=K)
        rows.append("K=%d  p %-30s q %s" % (K, p, q))
        ok &= (p == "42") and ((q == "42") == (K >= 2))
    check("V2  duplicate without M: the asymmetry ends at K=2", ok, rows)

    # ---- V4 (i) -- M is inert in the closed world ------------------------------
    same = all(run(p, m=True) == run(p, m=False) for p in DEMO)
    check("V4i demo programs, closed world: identical under M", same,
          ["%-16s %s" % (p, run(p, m=True)) for p in DEMO])

    rng = random.Random(20260809)
    progs = [k._random_program(rng, 15) for _ in range(2000)]
    diff = viol = 0
    for instrs in progs:
        out_m, w_m = run_instrs(instrs, m=True)
        out_0, _ = run_instrs(instrs, m=False)
        diff += (out_m != out_0)
        viol += bool(k.check_invariants(w_m))
    # Negative control: the same comparison must SEE a difference when there is one.
    seen = sum(run_instrs(i, m=True, herzschlag=1)[0] != run_instrs(i, m=False, herzschlag=1)[0]
               for i in progs)
    check("V4i 2000 random programs, closed world: identical under M", diff == 0 and viol == 0 and seen > 0,
          ["outputs differing from karenz.World : %d" % diff,
           "invariant violations under M        : %d" % viol,
           "control (K=1, M vs no M) differing  : %d of 2000 -- the comparison can fire" % seen])

    # ---- V4 (ii) -- M under openings equals the closed world -------------------
    rows, ok = [], True
    for K in range(6):
        for p in DEMO:
            o = run(p, m=True, herzschlag=K)
            ok &= (o == run(p, m=False))
        rows.append("K=%d  D1-D4 under M identical to closed world" % K if ok else "K=%d  DEVIATION" % K)
    for p in DEMO:
        o = run(p, m=True, zweit="zweit.krz")
        ok &= (o == run(p, m=False))
    rows.append("second tenant (zweit.krz): %s" % ("identical" if ok else "DEVIATION"))

    rng = random.Random(20261202)
    diff = 0
    for instrs in progs:
        K = rng.randint(1, 5)
        tenant = k._random_program(rng, 30)
        opened, _ = run_instrs(instrs, m=True, herzschlag=K, foreign=tenant)
        closed, _ = run_instrs(instrs, m=False)
        diff += (opened != closed)
    rows.append("2000 random programs, K in 1..5 plus random tenant: %d differ" % diff)
    check("V4ii under M, heartbeat and second tenant change nothing", ok and diff == 0, rows)

    print("%d of %d predictions confirmed." % (sum(results), len(results)))
    print("V3 and V5 are arguments, not runs -- see OPEN_WORLD.md.")
    ok_predictions = all(results)


    print("")
    print("V3' (added after the run): agreement of KARENZ-open (no M) with X_e")
    print("     K    programs identical    readings identical")
    for K in (0, 1, 2, 3, 5, 8, 13, 21):
        same_p = same_r = total_r = 0
        for instrs in progs:
            a, _ = run_instrs(instrs, m=False, herzschlag=K)
            b = lauf(NurUmgebung(), instrs, herzschlag=K)
            same_p += (a == b)
            same_r += sum(x == y for x, y in zip(a, b))
            total_r += len(a)
        print("    %3d   %4d / 2000            %5.1f %%" % (K, same_p, 100.0 * same_r / total_r))

    return 0 if ok_predictions else 1


if __name__ == "__main__":
    sys.exit(main())
