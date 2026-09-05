#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KARENZ v0 -- Referenzimplementierung zu DESIGN.md.

Konstitutive Eigenschaft:
    Ein Wert wird lesbar allein durch Rechenschritte, deren Abhaengigkeitskegel
    mit seinem eigenen disjunkt ist; Arbeit an ihm selbst zahlt nie, sondern
    erhoeht den Preis.

Aufrufe:
    python3 karenz.py demo
    python3 karenz.py falsifiziere
    python3 karenz.py beweise
    python3 karenz.py lauf programme/naiv.krz [SCHALTER ...]

Schalter (jeder verletzt absichtlich eine Zusicherung des Host-Vertrags,
DESIGN.md Paragraph 5 -- sie sind Falsifizierer, kein Komfort):
    --herzschlag[=K]        H2: K Umgebungsschritte je Instruktion (Default 3)
    --zweitprogramm=DATEI   H1: zweiter Mieter derselben Welt, 3 Schritte je Instruktion
    --interning             H3: gleiche Literale teilen eine Zelle
    --karenz=const:K        H4: feste Karenzschwelle statt |kegel|
    --zeige-ist-schritt     bricht Paragraph 3: Lesen erzeugt eine frische Zelle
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
# Paragraph 1 -- Zustandsmodell
# --------------------------------------------------------------------------

class Zelle(object):
    __slots__ = ("id", "wert", "kegel", "karenz", "reife", "args")

    def __init__(self, zid, wert, kegel, karenz, args=()):
        self.id = zid
        self.wert = wert
        self.kegel = kegel          # frozenset[Id]; enthaelt immer die eigene Id
        self.karenz = karenz
        self.reife = 0
        self.args = args            # nur fuer die Nachpruefung in beweise()


class Welt(object):
    """Geschlossene Welt.

    Zellen werden nie entfernt (H5). Der Listenindex ist die Id; Ids werden nie
    wiederverwendet. Eine Neubindung eines Namens verdeckt die alte Zelle,
    loescht sie aber nicht -- die alte Zelle reift weiter mit.
    """

    def __init__(self, karenz_const=None, interning=False, zeige_ist_schritt=False):
        self.zellen = []
        self.umgebung = {}          # (raum, name) -> Id
        self.schritte = 0
        self.karenz_const = karenz_const            # gesetzt => H4 gebrochen
        self.interning = interning                  # True  => H3 gebrochen
        self.zeige_ist_schritt = zeige_ist_schritt  # True  => Paragraph 3 gebrochen
        self._interniert = {}
        self.protokoll = []         # je 'zeige': (zid, reife, karenz, zellen_zur_lesezeit, erfolg)

    # ---- Paragraph 2 -- die einzige nichttriviale Regel ------------------
    def _erzeuge(self, wert, argids):
        tid = len(self.zellen)
        kegel = {tid}
        for a in argids:
            kegel |= self.zellen[a].kegel
        kegel = frozenset(kegel)

        if self.karenz_const is None:
            karenz = len(kegel)
        else:
            karenz = self.karenz_const

        t = Zelle(tid, wert, kegel, karenz, tuple(argids))

        # Reifung: NUR hier, NUR fuer kegel-disjunkte Zellen.
        for z in self.zellen:
            if not (kegel & z.kegel):
                z.reife += 1

        self.zellen.append(t)
        self.schritte += 1
        return tid

    # ---- Instruktionen, die Schritte sind -------------------------------
    def literal(self, wert):
        if self.interning and wert in self._interniert:
            return self._interniert[wert]      # H3-Bruch: KEIN Schritt
        tid = self._erzeuge(wert, ())
        if self.interning:
            self._interniert[wert] = tid
        return tid

    def binop(self, op, xid, yid):
        wert = OPS[op](self.zellen[xid].wert, self.zellen[yid].wert)
        return self._erzeuge(wert, (xid, yid))

    def takt(self):
        """Umgebungsschritt des Hosts. Keiner Nutzerzelle zugerechnet -> H2-Bruch."""
        return self._erzeuge(0, ())

    # ---- Paragraph 3 -- Lesen ist kein Schritt --------------------------
    def zeige(self, raum, name):
        if self.zeige_ist_schritt:
            self._erzeuge(0, ())               # Bruch: Lesen bezahlt sich selbst
        zid = self.umgebung[(raum, name)]
        z = self.zellen[zid]
        erfolg = z.reife >= z.karenz
        self.protokoll.append((zid, z.reife, z.karenz, len(self.zellen), erfolg))
        if erfolg:
            return str(z.wert)
        return "unreif (reife %d / karenz %d)" % (z.reife, z.karenz)

    def stand(self, raum, name):
        z = self.zellen[self.umgebung[(raum, name)]]
        return "%s: reife %d / karenz %d / kegel %d" % (
            name, z.reife, z.karenz, len(z.kegel))


# --------------------------------------------------------------------------
# Paragraph 4 -- Instruktionssatz
# --------------------------------------------------------------------------

def parse_eine(zeile, nr):
    t = zeile.split()
    if len(t) == 2 and t[0] in ("zeige", "stand"):
        return (t[0], t[1])
    if len(t) == 3 and t[1] == ":=":
        return ("lit", t[0], int(t[2]))
    if len(t) == 5 and t[1] == ":=" and t[3] in OPS:
        return ("bin", t[0], t[2], t[3], t[4])
    raise SyntaxError("Zeile %d: %r" % (nr, zeile))


def parse(quelle):
    """'wiederhole N: <instr>' ist ein rein syntaktisches Makro."""
    instrs = []
    for nr, roh in enumerate(quelle.splitlines(), 1):
        zeile = roh.split("#", 1)[0].strip()
        if not zeile:
            continue
        if zeile.startswith("wiederhole "):
            kopf, rest = zeile.split(":", 1)
            n = int(kopf.split(None, 1)[1])
            instrs.extend([parse_eine(rest.strip(), nr)] * n)
        else:
            instrs.append(parse_eine(zeile, nr))
    return instrs


def lade(pfad):
    with open(pfad, "r", encoding="utf-8") as f:
        return parse(f.read())


def fuehre_aus(welt, ins, raum="1"):
    """Fuehrt eine Instruktion aus; gibt Ausgabetext zurueck oder None."""
    art = ins[0]
    if art == "lit":
        welt.umgebung[(raum, ins[1])] = welt.literal(ins[2])
        return None
    if art == "bin":
        _, ziel, x, op, y = ins
        xid = welt.umgebung[(raum, x)]
        yid = welt.umgebung[(raum, y)]
        welt.umgebung[(raum, ziel)] = welt.binop(op, xid, yid)
        return None
    if art == "zeige":
        return welt.zeige(raum, ins[1])
    if art == "stand":
        return welt.stand(raum, ins[1])
    raise SyntaxError(repr(ins))


# --------------------------------------------------------------------------
# Paragraph 5 -- Der Referenz-Host
# --------------------------------------------------------------------------

def lauf(welt, instrs, herzschlag=0, fremd=None, rate=3):
    """H1..H5 gelten, solange herzschlag == 0 und fremd is None."""
    ausgaben = []
    fremd_iter = iter(fremd) if fremd is not None else None
    for ins in instrs:
        for _ in range(herzschlag):
            welt.takt()
        if fremd_iter is not None:
            for _ in range(rate):
                nxt = next(fremd_iter, None)
                if nxt is None:
                    break
                fuehre_aus(welt, nxt, raum="2")
        a = fuehre_aus(welt, ins, raum="1")
        if a is not None:
            ausgaben.append(a)
    return ausgaben


def starte(pfad, herzschlag=0, zweit=None, interning=False,
           karenz_const=None, zeige_ist_schritt=False):
    welt = Welt(karenz_const=karenz_const, interning=interning,
                zeige_ist_schritt=zeige_ist_schritt)
    fremd = lade(zweit) if zweit else None
    return lauf(welt, lade(pfad), herzschlag=herzschlag, fremd=fremd), welt


# --------------------------------------------------------------------------
# Paragraph 6 -- Demo
# --------------------------------------------------------------------------

HIER = os.path.dirname(os.path.abspath(__file__))
P = lambda name: os.path.join(HIER, "programme", name)


def demo():
    d1 = starte(P("naiv.krz"))[0]
    d2 = starte(P("optimiert.krz"))[0]
    d3 = starte(P("mehr_muehe.krz"))[0]
    d4 = starte(P("duplikat.krz"))[0]
    d5 = starte(P("optimiert.krz"), herzschlag=3)[0]

    print("D1  naiv.krz                     %s" % d1[0])
    print("D2  optimiert.krz                %s" % d2[0])
    print("D3  mehr_muehe.krz               %s" % d3[0])
    print("D4  duplikat.krz                 %s   |   q: %s     [Leck 6.1]" % (d4[0], d4[1]))
    print("D5  optimiert.krz --herzschlag   %s%s[Bruch 6.4]"
          % (d5[0], " " * max(1, 44 - len(d5[0]))))
    print("")
    print("D1 gegen D2:  Ballast entfernen nimmt dem Programm die Ausgabe.")
    print("D2 gegen D3:  Muehe am Ziel entfernt das Ziel.")
    print("D4 und D5:    die zwei Stellen, an denen die Claim nicht traegt.")


# --------------------------------------------------------------------------
# Paragraph 8 -- Falsifikations-Suite
# --------------------------------------------------------------------------

def _pruefe(nr, name, bricht, erwartet, beobachtet, deutung):
    ok = (erwartet == beobachtet)
    print("%s %-18s verletzt %-14s %s" % (nr, name, bricht, "OK" if ok else "ABWEICHUNG"))
    print("      erwartet   : %s" % erwartet)
    print("      beobachtet : %s" % beobachtet)
    print("      %s" % deutung)
    print("")
    return ok


def falsifiziere():
    alle = []

    # T1 -- Duplikat. Erwarteter Bruch der starken Lesart, mitgeliefert.
    d4 = starte(P("duplikat.krz"))[0]
    alle.append(_pruefe(
        "T1", "duplikat", "--",
        ["42", "unreif (reife 0 / karenz 3)"], d4,
        "p ist lesbar, bezahlt mit einer Neuberechnung DESSELBEN Ergebnisses. "
        "'kegelfremd' ist nicht 'nutzlos'. Von zwei identischen Werten ist genau einer lesbar."))

    # T2 -- Interning. naiv.krz nutzt fuer den Ballast dasselbe Literal 6 wie a.
    ohne = starte(P("naiv.krz"))[0][0]
    mit = starte(P("naiv.krz"), interning=True)[0][0]
    alle.append(_pruefe(
        "T2", "interning", "H3",
        ["42", "unreif (reife 0 / karenz 3)"], [ohne, mit],
        "Literal-Deduplizierung laesst den Ballast in den Kegel von p fallen. "
        "Eine Wert-Koinzidenz in unbeteiligtem Code macht das Programm stumm."))

    # T3 -- Herzschlag. reife(p) == K exakt; Karenz von p ist 3.
    sweep = [starte(P("optimiert.krz"), herzschlag=k)[0][0] for k in range(4)]
    alle.append(_pruefe(
        "T3", "herzschlag", "H2",
        ["unreif (reife 0 / karenz 3)", "unreif (reife 1 / karenz 3)",
         "unreif (reife 2 / karenz 3)", "42"], sweep,
        "K=0..3 Umgebungsschritte je Instruktion. Ab K >= karenz(p) ist die These "
        "unsichtbar, ohne dass eine Substratregel verletzt oder ein Zeichen im Programm "
        "geaendert wurde."))

    # T4 -- Zweiter Mieter. Dieselbe Wirkung wie T3, nur mit echter Nutzerarbeit.
    z = starte(P("optimiert.krz"), zweit=P("zweit.krz"))[0][0]
    alle.append(_pruefe(
        "T4", "zweitprogramm", "H1",
        "42", z,
        "Das Substrat unterscheidet Umgebungsschritte nicht von den Schritten eines "
        "zweiten Mieters. Die Antagonie Effizienz/Lesbarkeit gilt nur in einer "
        "geschlossenen Ein-Programm-Welt."))

    # T5 -- Feste Karenz. Die Antimonotonie verschwindet.
    frei = starte(P("mehr_muehe.krz"))[0][0]
    fest = starte(P("mehr_muehe.krz"), karenz_const=1)[0][0]
    alle.append(_pruefe(
        "T5", "karenz=const:1", "H4",
        ["unreif (reife 0 / karenz 104)", "unreif (reife 0 / karenz 1)"], [frei, fest],
        "Ohne die Bindung karenz = |kegel| waechst der Preis nicht mehr mit der eigenen "
        "Muehe. Die Vorzeichenumkehr gegenueber Proof-of-Work ist dann weg."))

    # T6 -- Lesen als Schritt.
    normal = starte(P("lesen_lesen.krz"))[0]
    bruch = starte(P("lesen_lesen.krz"), zeige_ist_schritt=True)[0]
    alle.append(_pruefe(
        "T6", "zeige-ist-schritt", "Par. 3",
        [["unreif (reife 0 / karenz 3)"] * 3,
         ["unreif (reife 1 / karenz 3)", "unreif (reife 2 / karenz 3)", "42"]],
        [normal, bruch],
        "Waere Lesen ein Schritt, koennte ein Programm sich durch blosses Wiederholen "
        "des Lesens selbst reif lesen. Deshalb ist 'zeige' kein Schritt."))

    print("%d von %d Erwartungen bestaetigt." % (sum(alle), len(alle)))
    print("T1 schraenkt die Claim ein, T2..T6 zeigen, woran sie haengt.")
    return all(alle)


# --------------------------------------------------------------------------
# BEWEIS.md -- maschinelle Gegenprobe zum Schrankensatz
# --------------------------------------------------------------------------

def _fremdzahl(welt, zid, bis):
    """Unabhaengige Nachzaehlung: Schritte nach z (exklusiv bis 'bis'), die zu z
    kegelfremd sind. Benutzt die inkrementellen Zaehler NICHT."""
    kz = welt.zellen[zid].kegel
    n = 0
    for t in welt.zellen[zid + 1:bis]:
        if not (t.kegel & kz):
            n += 1
    return n


def pruefe_invarianten(welt):
    """Gibt die Liste der verletzten Invarianten zurueck (leer = alles haelt)."""
    v = []
    n = len(welt.zellen)

    for z in welt.zellen:
        # I1 -- Satz 1+2: reife(z) zaehlt genau die kegelfremden Schritte nach z.
        if z.reife != _fremdzahl(welt, z.id, n):
            v.append(("I1", z.id, z.reife, _fremdzahl(welt, z.id, n)))
        # I2 -- karenz(z) = |kegel(z)|
        if z.karenz != len(z.kegel):
            v.append(("I2", z.id, z.karenz, len(z.kegel)))
        # I3 -- Satz 3: jedes Argument hat echt kleineren Kegel
        for a in z.args:
            if not (len(welt.zellen[a].kegel) < len(z.kegel)):
                v.append(("I3", z.id, a, len(welt.zellen[a].kegel), len(z.kegel)))

    for (zid, reife, karenz, n_bei_lesung, erfolg) in welt.protokoll:
        fremd = _fremdzahl(welt, zid, n_bei_lesung)
        # I4 -- Satz 4: das Lesetor haengt an der unabhaengig nachgezaehlten Fremdarbeit
        if erfolg != (fremd >= karenz):
            v.append(("I4", zid, erfolg, fremd, karenz))
        # I5 -- Korollar: ein gelungenes Lesen setzt >= 2*karenz Schritte voraus
        if erfolg and n_bei_lesung < 2 * karenz:
            v.append(("I5", zid, n_bei_lesung, 2 * karenz))
    return v


def _zufallsprogramm(rng, laenge):
    namen = []
    instrs = []
    for _ in range(laenge):
        w = rng.random()
        if not namen or w < 0.30:
            ziel = "v%d" % len(namen)
            instrs.append(("lit", ziel, rng.randint(0, 9)))
            namen.append(ziel)
        elif w < 0.75:
            x = rng.choice(namen)
            y = rng.choice(namen)
            if rng.random() < 0.25:            # Neubindung -- die D3-Form
                ziel = rng.choice(namen)
            else:
                ziel = "v%d" % len(namen)
                namen.append(ziel)
            instrs.append(("bin", ziel, x, rng.choice(sorted(OPS)), y))
        else:
            instrs.append(("zeige", rng.choice(namen)))
    return instrs


def beweise(laeufe=2000, laenge=15, seed=20260809):
    rng = random.Random(seed)

    verletzt = 0
    lesungen = 0
    gelungen = 0
    for _ in range(laeufe):
        welt = Welt()
        lauf(welt, _zufallsprogramm(rng, laenge))
        lesungen += len(welt.protokoll)
        gelungen += sum(1 for p in welt.protokoll if p[4])
        if pruefe_invarianten(welt):
            verletzt += 1

    print("Hauptlauf   : %d Zufallsprogramme a %d Instruktionen" % (laeufe, laenge))
    print("              %d Lesungen davon %d gelungen" % (lesungen, gelungen))
    print("              Invariantenverletzungen: %d" % verletzt)

    # Negativkontrolle: eine Suite, die nie fehlschlaegt, belegt nichts.
    # --karenz=const:1 verletzt I2 per Konstruktion -- der Pruefer MUSS das sehen.
    rng2 = random.Random(seed + 1)
    entdeckt = 0
    kontrollen = 200
    for _ in range(kontrollen):
        welt = Welt(karenz_const=1)
        lauf(welt, _zufallsprogramm(rng2, laenge))
        if any(x[0] == "I2" for x in pruefe_invarianten(welt)):
            entdeckt += 1

    print("Gegenprobe  : %d Laeufe unter --karenz=const:1 (verletzt I2 absichtlich)" % kontrollen)
    print("              vom Pruefer entdeckt: %d" % entdeckt)

    ok = (verletzt == 0 and entdeckt == kontrollen)
    print("")
    if ok:
        print("Invarianten I1-I5 halten; der Pruefer schlaegt bei absichtlichem Bruch an.")
        print("Das ist eine Gegenprobe zum Schrankensatz in BEWEIS.md, kein Beweis.")
    else:
        print("FEHLSCHLAG -- siehe BEWEIS.md, Reichweite.")
    return ok


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def main(argv):
    if len(argv) < 2:
        print(__doc__.strip())
        return 0
    befehl = argv[1]

    if befehl == "demo":
        demo()
        return 0
    if befehl == "falsifiziere":
        return 0 if falsifiziere() else 1
    if befehl == "beweise":
        return 0 if beweise() else 1
    if befehl == "lauf":
        if len(argv) < 3:
            print("lauf braucht eine Programmdatei")
            return 2
        pfad = argv[2]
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
                print("unbekannter Schalter: %s" % a)
                return 2
        ausgaben, welt = starte(pfad, **opt)
        for a in ausgaben:
            print(a)
        print("-- %d Schritte, %d Zellen" % (welt.schritte, len(welt.zellen)))
        return 0

    print("unbekannter Befehl: %s" % befehl)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
