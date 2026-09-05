#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
pruefe_doku.py -- haelt die Zusicherung, die DESIGN.md Paragraph 6 aufmacht.

DESIGN.md sagt: "demo gibt die Tabelle aus Paragraph 6 zeichengenau aus." Das war
bis 2026-09-05 die einzige tragende Behauptung des Repos, die von nichts geprueft
wurde -- die CI rief demo auf und verglich die Ausgabe mit nichts. Genau daneben
stand in README.md die Behauptung, dieselbe Ausgabe sei auch mit CONCEPT.md
Paragraph 1 identisch; sie war es nie, und niemandem ist es aufgefallen.

Dieses Skript liest die zitierten Bloecke aus den Dokumenten, laesst demo laufen
und vergleicht. Es sucht die Bloecke ueber ihre Ueberschrift, nicht ueber
Zeilennummern -- Zeilennummern wandern, und ein Pruefer, der an ihnen haengt,
prueft irgendwann die falsche Stelle.

Zeilenenden werden auf LF normalisiert. Unter Windows gibt Python CRLF aus,
die Dateien sind LF; ohne Normalisierung waere dieser Pruefer auf dem
Entwicklungsrechner rot und in der CI gruen. Das ist der Unterschied zwischen
Zeichengenauigkeit und Byte-Genauigkeit, und gemeint ist die erste.

Aufruf:
    python3 pruefe_doku.py

Exit 0 = alle Zitate stimmen. Exit 1 = mindestens eine Abweichung.
"""

import os
import subprocess
import sys

HIER = os.path.dirname(os.path.abspath(__file__))


def lies(name):
    with open(os.path.join(HIER, name), "r", encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n").split("\n")


def block_nach(zeilen, marke, datei):
    """Der erste ```-Block nach der Zeile, die 'marke' enthaelt."""
    start = None
    for i, z in enumerate(zeilen):
        if marke in z:
            start = i
            break
    if start is None:
        raise LookupError("%s: Marke nicht gefunden: %r" % (datei, marke))

    auf = None
    for i in range(start, len(zeilen)):
        if zeilen[i].startswith("```"):
            auf = i
            break
    if auf is None:
        raise LookupError("%s: kein Codeblock nach %r" % (datei, marke))

    for i in range(auf + 1, len(zeilen)):
        if zeilen[i].startswith("```"):
            return zeilen[auf + 1:i], auf + 2   # 1-basierte Zeilennummer
    raise LookupError("%s: Codeblock nach %r wird nicht geschlossen" % (datei, marke))


def demo_ausgabe():
    r = subprocess.run(
        [sys.executable, os.path.join(HIER, "karenz.py"), "demo"],
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
    )
    if r.returncode != 0:
        raise RuntimeError("karenz.py demo endete mit %d" % r.returncode)
    text = r.stdout.decode("utf-8").replace("\r\n", "\n")
    return text.rstrip("\n").split("\n")


def melde(name, erwartet, beobachtet, herkunft):
    if erwartet == beobachtet:
        print("  OK      %s (%s, %d Zeilen)" % (name, herkunft, len(erwartet)))
        return 0
    print("  ABWEICHUNG  %s (%s)" % (name, herkunft))
    for i in range(max(len(erwartet), len(beobachtet))):
        a = erwartet[i] if i < len(erwartet) else "<fehlt>"
        b = beobachtet[i] if i < len(beobachtet) else "<fehlt>"
        if a != b:
            print("      Zeile %d" % (i + 1))
            print("        Dokument : %r" % a)
            print("        Programm : %r" % b)
    return 1


def main():
    print("=" * 46)
    print(" Doku gegen Ausgabe")
    print(" %s" % HIER)
    print("=" * 46)
    print("")

    ausgabe = demo_ausgabe()
    befunde = 0

    # DESIGN.md Paragraph 6: der vollstaendige Mitschnitt, zeichengenau zugesichert.
    zeilen = lies("DESIGN.md")
    blk, nr = block_nach(zeilen, "Erwartete Gesamtausgabe", "DESIGN.md")
    befunde += melde("DESIGN.md Par. 6, vollstaendige Ausgabe",
                     blk, ausgabe, "DESIGN.md:%d" % nr)

    # README.md: derselbe Block, aber gekuerzt -- Prompt-Zeile, Leerzeile, dann
    # die fuenf Datenzeilen. Verglichen wird gegen den Anfang der echten Ausgabe.
    zeilen = lies("README.md")
    blk, nr = block_nach(zeilen, "python3 karenz.py demo", "README.md")
    while blk and (blk[0].startswith("$") or blk[0] == ""):
        blk = blk[1:]
        nr += 1
    befunde += melde("README.md, Demo-Auszug",
                     blk, ausgabe[:len(blk)], "README.md:%d" % nr)

    print("")
    print("=" * 46)
    if befunde == 0:
        print(" ALLES GRUEN -- die Zitate stimmen mit dem Lauf ueberein")
        print("=" * 46)
        return 0
    print(" %d ABWEICHUNG(EN) -- Dokument und Programm sind auseinander" % befunde)
    print(" Reparieren heisst: das Dokument nachziehen, nicht den Pruefer.")
    print("=" * 46)
    return 1


if __name__ == "__main__":
    sys.exit(main())
