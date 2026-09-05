# KARENZ

**Typ:** Forschungsartefakt · keine Anwendung
**Status:** 6/6 Falsifizierer bestätigt · 0 Invariantenverletzungen in 2000 Läufen · Gegenprobe 200/200 erkannt (`python3 karenz.py falsifiziere`, `python3 karenz.py beweise`, 05.09.2026)
**Läuft:** `python3 karenz.py demo` — keine Abhängigkeiten, reine Standardbibliothek, Python 3.12
**Nicht enthalten:** Turing-Vollständigkeit, Nebenläufigkeit, Zeit, Sicherheit/Zugriffskontrolle, Neuheitsanspruch

[![test](https://github.com/nebuni-transzendental-coding/KARENZ/actions/workflows/test.yml/badge.svg)](https://github.com/nebuni-transzendental-coding/KARENZ/actions/workflows/test.yml)

Dieses Repo behauptet nichts über Reife im Sinne von Produktqualität. Die Prämisse ist
eine bewusste Setzung, gewählt weil sie einen ingenieurmäßig unmotivierten Zug erzwingt.

---

**Ein Substrat, in dem Lesbarkeit ausschließlich mit Arbeit bezahlt wird, die dem
gelesenen Wert nichts beiträgt.**

```
$ python3 karenz.py demo

D1  naiv.krz                     42
D2  optimiert.krz                unreif (reife 0 / karenz 3)
D3  mehr_muehe.krz               unreif (reife 0 / karenz 104)
D4  duplikat.krz                 42   |   q: unreif (reife 0 / karenz 3)     [Leck 6.1]
D5  optimiert.krz --herzschlag   42                                          [Bruch 6.4]
```

Fünf Zeilen, ein Aufruf, unter einer Minute. Zwei Dinge daran sind unerwartet:

* **D1 gegen D2.** Toten Code zu entfernen — die selbstverständlichste Transformation,
  die es gibt — nimmt dem Programm die Fähigkeit, sein eigenes Ergebnis auszugeben.
  Dieselbe Rechnung, dasselbe Resultat, nur der Ballast fehlt.
* **D2 gegen D3.** Hundert zusätzliche Schritte, die alle *am Wert selbst* arbeiten,
  machen ihn nicht lesbarer, sondern strikt unlesbarer. Mühe am Ziel ist antimonoton.
  Genau das trennt KARENZ von jedem Proof-of-Work-, Quota- und Scheduler-Gate, bei
  denen mehr Arbeit immer näher ans Ziel führt.

D4 und D5 sind keine Erfolge, sondern die zwei mitgelieferten Stellen, an denen die
Behauptung nicht trägt. Sie stehen absichtlich in derselben Ausgabe wie die drei
tragenden Zeilen.

Die konstitutive Eigenschaft in einem Satz:

> Ein Wert wird lesbar allein durch Rechenschritte, deren Abhängigkeitskegel mit
> seinem eigenen disjunkt ist; Arbeit an ihm selbst zahlt nie, sondern erhöht den Preis.

---

## Warum das existiert

KARENZ ist kein Werkzeug und löst kein Problem. Es prüft eine methodische Frage:

> Kann eine philosophische Prämisse einen Mechanismus **erzeugen**, den ein Ingenieur
> aus Zweckmäßigkeit nie gebaut hätte — oder wird der Prämissenname einem ohnehin
> naheliegenden Mechanismus nur nachträglich angeheftet?

Der Feind ist nicht Reduzierbarkeit (jedes berechenbare System lässt sich reduzieren),
sondern **Dekoration**: ein Mechanismus, der ohne die Prämisse identisch wäre. Der
Prüfaufbau — drei Filter F1 (Erzeugungs-Test), F2 (Anti-Gaming-Spiegel), F3
(Falsifizierer vor dem Bauen) — steht in [`process/ENTWICKLUNGSPROMPT.md`](process/ENTWICKLUNGSPROMPT.md).

Behauptet wird ausschließlich das Ergebnis dieser Filter: **ein generativer Zwang, der
aus Zweckmäßigkeit nicht entstanden wäre.** Nicht mehr.

---

## Starten

Keine Installation, keine Abhängigkeiten, Python 3.12, nur Standardbibliothek.
Auf Windows heißt der Interpreter `py`, nicht `python3`.

```bash
python3 karenz.py demo            # die fünf Demo-Zeilen oben
python3 karenz.py falsifiziere    # die sechs Falsifizierer T1–T6
python3 karenz.py beweise         # 2000 Zufallsprogramme + Gegenprobe
python3 karenz.py lauf programme/naiv.krz
```

Die Schalter (`--herzschlag`, `--interning`, `--karenz=const:K`,
`--zweitprogramm=DATEI`, `--zeige-ist-schritt`) sind kein Komfort. Jeder verletzt
absichtlich eine Zusicherung des Host-Vertrags aus `DESIGN.md` §5 — sie sind die
Angriffe, nicht die Bedienung.

---

## Reifegrad

Alle Zahlen unten stammen aus Läufen am **05.09.2026** auf Python 3.12.8, gegen den
Stand des Repos, der hier beschrieben ist.

| Befehl | Ergebnis |
|---|---|
| `python3 karenz.py demo` | 5 Demo-Zeilen, zeichengenau identisch mit dem Mitschnitt in `DESIGN.md` §6 |
| `python3 karenz.py falsifiziere` | **6 von 6** Erwartungen bestätigt (T1–T6) |
| `python3 karenz.py beweise` | 2000 Zufallsprogramme à 15 Instruktionen, 6860 Lesungen davon 2582 gelungen, **0 Invariantenverletzungen**; Gegenprobe: 200 Läufe unter absichtlich verletzter Invariante, **200 von 200** vom Prüfer entdeckt |

Der Zufallslauf ist über einen festen Seed reproduzierbar.

**Was das nicht ist:** `beweise` ist eine maschinelle Gegenprobe zum Schrankensatz in
[`BEWEIS.md`](BEWEIS.md), kein Beweis. Der Beweis selbst ist von Hand geführt und nicht
mechanisiert.

**Warum die Gegenprobe der Punkt ist:** Eine grüne Suite, die gar nicht rot werden kann,
belegt nichts. Deshalb läuft `beweise` zusätzlich 200 Läufe unter einer absichtlich
verletzten Invariante und meldet Fehlschlag, wenn der Prüfer sie *nicht* in allen 200
Fällen sieht. Diese Lehre ist geborgt — siehe unten.

---

## Was KARENZ nicht behauptet

Vollständig in [`CONCEPT.md`](CONCEPT.md) §7. Die tragenden Punkte:

1. **Nicht:** „Ein Programm kann sich nicht selbst genügen." Es kann. Ballast, der ihm
   selbst fremd ist, reicht.
2. **Nicht:** „Nur nutzlose Arbeit zahlt." D4 zeigt das Gegenteil. Behauptet wird nur:
   Arbeit **im Kegel** zahlt nicht.
3. **Nicht:** eine Aussage über Zeit, Nebenläufigkeit oder Verteilung. KARENZ hat keine
   Uhr und keinen Nichtdeterminismus.
4. **Nicht:** Berechnungsstärke. v0 hat keine datenabhängigen Schleifen und keine
   Bedingungen; es ist nicht Turing-vollständig.
5. **Nicht:** Sicherheit, Kryptografie oder Zugriffskontrolle.
6. **Nicht:** Neuheit im Sinne von „so etwas gab es noch nie".

Dazu die tragende Kontextannahme, die T3 und T4 offenlegen: Die Antagonie zwischen
Effizienz und Lesbarkeit gilt **nur in einer geschlossenen Ein-Programm-Welt**. Fügt der
Host irgendeine nicht zugerechnete Schrittquelle hinzu — Idle-Loop, GC-Thread,
Telemetrie-Tick — oder läuft ein zweites Nutzerprogramm in derselben Welt, reift alles
gratis und die These wird unsichtbar, ohne dass eine einzige Substratregel verletzt oder
ein Zeichen im Programm geändert wurde.

---

## Warum zwei Threads — und warum dieser hier

Der Ordner [`process/`](process/) enthält ein zweites, **widersprechendes** Ergebnis. Das
ist kein Versehen, sondern der Aufbau.

[`process/ENTWICKLUNGSPROMPT.md`](process/ENTWICKLUNGSPROMPT.md) ist *ein* Auftragstext.
Er wurde von zwei Modellen bearbeitet, die bewusst voneinander isoliert blieben — keines
sah die Arbeit des anderen, bis beide fertig waren. Der Auftrag lässt ausdrücklich beide
Ausgänge zu: „Ein sauberes Negativergebnis (*keine Familie besteht alle drei, hier ist
warum*) ist ein vollwertiges Resultat."

Die beiden kamen zu entgegengesetzten Ergebnissen:

| Thread | Ergebnis |
|---|---|
| GLM 5.1 | **Negativergebnis** — keine Prämissenfamilie besteht alle drei Filter |
| Opus (dieser) | **Ein Überlebender** — F1 und F2 halten, F3 bricht an zwei benannten Stellen |

Danach haben sich beide Threads wechselseitig rezensiert. Beide Reviews liegen
unverändert bei, auch der kritische über diesen Thread:
[`process/thread-b-vergleich/`](process/thread-b-vergleich/).

**Warum der Opus-Thread kanonisch wurde** — zwei nachprüfbare Gründe, keine
Geschmacksfrage:

1. **SCHRITT 5 des Auftrags ist erfüllt.** Der Auftrag verlangt ein Artefakt, das ein
   Außenstehender *ausführt*. Hier liegen Konzept, Design, ein formaler Beweis und
   lauffähiger, verifizierter Code vor. (Das Cross-Review von GLM notierte den
   Fehlbestand „kein runnable Artefakt" zu einem Zeitpunkt, an dem `karenz.py` noch
   nicht existierte — er ist inzwischen behoben, und das Review steht unkorrigiert da,
   wo es die Lücke benannt hat.)
2. **Das Gegenstück kann seine eigene These nicht widerlegen.** GLMs `index.html`
   führt 1000 Zufalls-Traces gegen Σ und Φ, aber beide laufen über *dieselbe*
   JavaScript-Implementierung; der Quelltext sagt das in einem Kommentar selbst
   („Σ und Φ verwenden DIESELBE Implementation"). GLM führt das als Absicht — der
   Punkt sei, dass es nichts zu unterscheiden gebe. Als **Beleg** trägt der Lauf
   dadurch trotzdem nicht: er kann konstruktionsbedingt nicht rot werden. Genau
   gegen diese Fehlerform stellt `beweise` hier seine Gegenprobe.

**Warum GLM trotzdem im Repo bleibt:** Ein Negativergebnis, das von einem unabhängigen
Bearbeiter desselben Auftrags stammt, ist der einzige verfügbare Beleg dafür, dass die
Filter überhaupt etwas aussieben — dass sie also nicht so gebaut sind, dass jeder
Kandidat durchkommt. Die dokumentierte Auswahlkette ist Teil des Belegs, nicht Abfall.

---

## Einordnung: PhiloScript → ANANKE → KARENZ

Drei Artefakte derselben Untersuchung, jedes am eigenen Ort:

| | Wo die Prämisse sitzt |
|---|---|
| [**PhiloScript**](https://github.com/nebuni-transzendental-coding/PhiloScript) | in der **Grammatik** — was sagbar ist. Der Methoden-Vorläufer. |
| [**ANANKE**](https://github.com/nebuni-transzendental-coding/ANANKE) | im **Substrat** — was vollziehbar ist. Die Substrat-Fallstudie. |
| **KARENZ** (dieses Repo) | im **Substrat** — was lesbar wird, und wodurch. |

Was KARENZ von ANANKE übernimmt, ist keine Technik, sondern eine Lehre aus einem
Fehlschlag: ANANKEs `peer === self`-Bruch war bei vollständig grüner Testsuite falsch,
weil die Suite nur den Instruktionssatz prüfte und nie die Verdrahtung. Daraus folgt hier
zweierlei — die Falsifizierer greifen die **Einbettung** an, nicht nur Programme (T3, T4,
T5), und `beweise` führt eine **Negativkontrolle** mit, die anschlagen *muss*, damit der
grüne Hauptlauf überhaupt etwas belegt. Die zwei Stellen, an denen KARENZ ANANKE zitiert,
stehen in [`BEWEIS.md`](BEWEIS.md) §2 und §4.

---

## Dokumente

| | |
|---|---|
| [CONCEPT.md](CONCEPT.md) | Nordstern, konstitutive Eigenschaft, F1/F2/F3, Ehrlichkeits-Grenze, Glossar |
| [DESIGN.md](DESIGN.md) | Zustandsmodell, Schrittregel, Instruktionssatz, Host-Vertrag, verworfene Prämissenfamilien |
| [BEWEIS.md](BEWEIS.md) | Der Schrankensatz — Sätze 1–5, Korollar, maschinelle Gegenprobe, Reichweite |
| [karenz.py](karenz.py) | Referenzimplementierung, Demo, Falsifikations-Suite, Gegenprobe |
| [programme/](programme/) | Die `.krz`-Quelltexte der Demo |
| [process/](process/) | Der gemeinsame Auftragstext, der Gegen-Thread und die beiden Cross-Reviews |

---

## Lizenz

MIT — siehe [LICENSE](LICENSE). Jonas Landeck, 2026.

---

*Karenz — die Wartezeit, nach der ein Anspruch entsteht.*
