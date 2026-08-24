# KARENZ — Der Schrankensatz

Ergänzt [DESIGN.md](./DESIGN.md). Schließt die Lücke, die `CONCEPT.md` §6 offenließ:
bisher gab es eine Demo und sechs Falsifizierer, aber kein Argument über **alle**
Läufe.

> **Vorbemerkung zur Bezeichnung.** Was hier steht, ist ein **Handbeweis über eine
> Schrittrelation mit einem einzigen Fall**, plus eine maschinelle Gegenprobe über
> Zufallsläufe. Es ist **kein mechanisierter Beweis** — keine Formalisierung in
> Lean oder TLA⁺, keine Induktion, die eine Maschine geprüft hätte. Die Schrittregel
> ist klein genug, dass ein Handbeweis trägt; das ist eine Einschätzung, keine
> Garantie. Die Bezeichnung wird hier vorab festgelegt, damit sie später nicht
> heruntergestuft werden muss.

---

## 1. Formaler Rahmen

Ein **Lauf** ist eine endliche Folge von Schritten. Der `i`-te Schritt erzeugt genau
eine Zelle mit `id = i` (0-basiert). Für eine Zelle `t` mit Argumentliste `A(t)`
(`|A(t)| ∈ {0, 2}`):

```
kegel(t)  = {id(t)} ∪ ⋃_{a ∈ A(t)} kegel(a)
karenz(t) = |kegel(t)|
reife(t)  = 0   bei Erzeugung
```

**Regel R** (die einzige Regel, die `reife` ändert): Bei Erzeugung von `t` wird für
jede bereits existierende Zelle `z`

```
reife(z) += 1     genau dann, wenn   kegel(t) ∩ kegel(z) = ∅
```

**Lesetor:** `zeige z` gelingt genau dann, wenn `reife(z) ≥ karenz(z)`.

**Lemma 0.** `id(t) ∈ kegel(t) ⊆ {0, …, id(t)}`.
*Beweis:* Induktion über `id`. Ein Literal hat `kegel = {id}`. Bei `t` aus
Argumenten `a` gilt `id(a) < id(t)`, nach Induktionsvoraussetzung
`kegel(a) ⊆ {0,…,id(a)}`, also `kegel(t) ⊆ {0,…,id(t)}`. ∎

---

## 2. Erschöpfung über den Instruktionssatz

Der Instruktionssatz (DESIGN.md §4) hat vier Formen; `wiederhole` ist ein Makro und
führt keine fünfte ein.

| Form | erzeugt Zelle? | ändert `reife`? |
|---|---|---|
| `x := <int>` | ja | nur über R |
| `x := y ⊕ z` | ja | nur über R |
| `zeige x` | nein | nein |
| `stand x` | nein | nein |

**Beide** zellerzeugenden Formen laufen durch dieselbe Erzeugung und damit durch R.
`zeige` und `stand` erzeugen keine Zelle und rühren keinen Zähler an.

> **Es gibt genau eine Genesis für Reife und keine zweite.** Alles Weitere folgt aus
> R allein.

Das ist die Stelle, an der ANANKEs Erschöpfungsargument sein Gegenstück hat — dort
„eine Genesis (`SEAL`), eine Propagation (`ADD`)", hier „eine Genesis (R), keine
Propagation".

---

## 3. Die Sätze

### Satz 1 — Kegelarbeit zahlt nicht

*Für Zellen `z`, `t` mit `kegel(t) ∩ kegel(z) ≠ ∅` lässt der Schritt, der `t` erzeugt,
`reife(z)` unverändert.*

*Beweis:* unmittelbar aus R. ∎

**Korollar 1.1.** Jeder Schritt, der `z` oder einen Vorfahren von `z` als Argument
benutzt, zahlt nicht: ist `a ∈ A(t)` mit `kegel(a) ∩ kegel(z) ≠ ∅`, so folgt
`kegel(t) ⊇ kegel(a)` und damit `kegel(t) ∩ kegel(z) ≠ ∅`. Ein Wert kann durch
Arbeit an sich selbst niemals reifen — auch nicht mittelbar.

### Satz 2 — Antimonotonie

*Ist `a ∈ A(t)`, so gilt `karenz(t) ≥ karenz(a) + 1`, und `reife(t) = 0` bei
Erzeugung.*

*Beweis:* `kegel(t) ⊇ kegel(a) ∪ {id(t)}`. Nach Lemma 0 ist
`max kegel(a) ≤ id(a) < id(t)`, also `id(t) ∉ kegel(a)`. Damit
`|kegel(t)| ≥ |kegel(a)| + 1`. ∎

Das ist die Vorzeichenumkehr gegenüber PoW, Quota und Scheduler, als Satz: **Jede
Fortsetzung eines Wertes ist teurer als er selbst und startet bei null.**

### Satz 3 — Kettenwachstum

*Sei `kegel(z) ∩ kegel(p₀) = ∅` und `p_{i+1}` aus `p_i` und `z` gebildet. Dann*

```
karenz(p_k) = karenz(p₀) + |kegel(z)| + k
```

*und `reife(p_k) = 0`, solange kein zu `p_k` kegelfremder Schritt erfolgt.*

*Beweis:* `kegel(p₁) = {id₁} ⊍ kegel(p₀) ⊍ kegel(z)` (disjunkt nach Voraussetzung und
Lemma 0), also `+|kegel(z)|+1`. Für `i ≥ 1` ist `kegel(z) ⊆ kegel(p_i)`, also wächst
der Kegel je Schritt um genau die neue Id. Alle Kettenschritte liegen im Kegel des
jeweils folgenden, nach Satz 1 also ohne Kredit. ∎

**Kontrolle an D3:** `karenz(p₀)=3`, `|kegel(z)|=1`, `k=100` → **104**. Die gemessene
Ausgabe `unreif (reife 0 / karenz 104)` ist damit kein Befund, sondern ein Theorem.

### Satz 4 — Der Schrankensatz

*Gelingt `zeige z` an einer Stelle, an der die Welt `n` Zellen enthält, so enthält der
Lauf mindestens `karenz(z) = |kegel(z)|` Schritte `t` mit `id(z) < id(t) < n` und
`kegel(t) ∩ kegel(z) = ∅`.*

*Beweis:* Das Tor verlangt `reife(z) ≥ karenz(z)`. `reife(z)` beginnt bei 0 und wächst
nach §2 ausschließlich über R, jeweils um 1, und nur bei einem Schritt mit zu `z`
disjunktem Kegel, der nach `z` erfolgt. Also existieren mindestens `karenz(z)` solche
Schritte. ∎

### Korollar 4.1 — Kostenschranke

*Ein Lauf, in dem `zeige z` gelingt, umfasst zu diesem Zeitpunkt mindestens
`2·|kegel(z)|` Schritte.*

*Beweis:* Die `|kegel(z)|` Ids in `kegel(z)` gehören zu paarweise verschiedenen
Zellen, jede von genau einem Schritt erzeugt, alle mit Id `≤ id(z)`. Die
`karenz(z)` Fremdschritte aus Satz 4 haben Id `> id(z)`, sind von jenen also
verschieden. ∎

> **In Worten:** Die Beobachtung eines Wertes kostet mindestens so viel Arbeit
> außerhalb seines Kegels wie seine Herstellung innerhalb. Das ist die formale
> Fassung der konstitutiven Eigenschaft aus `CONCEPT.md` §2.

### Satz 5 — Die Schranke ist syntaktisch, nicht semantisch

*Zu jeder Zelle `z` gibt es einen Lauf, in dem die `karenz(z)` Fremdschritte eine
Zelle `q` mit `wert(q) = wert(z)` erzeugen.*

*Beweis:* Man wiederhole die Erzeugung jeder Zelle aus `kegel(z)` unter frischen Ids.
Das sind genau `|kegel(z)|` Schritte; ihre Kegel bestehen ausschließlich aus neuen
Ids, sind also zu `kegel(z)` disjunkt und zahlen sämtlich. Die letzte erzeugte Zelle
`q` hat denselben Wert wie `z`. ∎

**Korollar 5.1 — Schärfe.** Die untere Schranke aus Satz 4 wird erreicht: `|kegel(z)|`
Fremdschritte genügen. Unter den Minimierern befindet sich die Neuberechnung von `z`
— **die Schranke lässt sich also genau dadurch begleichen, dass man `z` ein zweites
Mal ausrechnet.**

Damit ist D4/T1 kein Leck, sondern ein scharfer Satz. Und er ist der Grund, warum die
konstitutive Eigenschaft über **Kegel** und nicht über **Nutzen** formuliert ist:
„kegelfremd" impliziert nicht „nutzlos".

---

## 4. Maschinelle Gegenprobe

`python3 karenz.py beweise` prüft fünf Invarianten auf Zufallsläufen. Die Zähler
werden dabei **unabhängig nachgerechnet** (`_fremdzahl`), nicht aus den
inkrementellen Werten abgelesen.

| Invariante | prüft | Satz |
|---|---|---|
| I1 | `reife(z)` = Zahl der kegelfremden Schritte nach `z` | 1, 2 |
| I2 | `karenz(z) = \|kegel(z)\|` | Rahmen |
| I3 | jedes Argument hat echt kleineren Kegel | 2 |
| I4 | Lesetor = (unabhängig nachgezählte Fremdarbeit ≥ karenz) | 4 |
| I5 | gelungenes Lesen ⇒ ≥ `2·karenz` Schritte | 4.1 |

Gemessen (Seed `20260809`):

```
Hauptlauf   : 2000 Zufallsprogramme a 15 Instruktionen
              6860 Lesungen davon 2582 gelungen
              Invariantenverletzungen: 0
Gegenprobe  : 200 Laeufe unter --karenz=const:1 (verletzt I2 absichtlich)
              vom Pruefer entdeckt: 200
```

**Die Gegenprobe ist der Punkt.** Eine grüne Suite, die gar nicht rot werden kann,
belegt nichts — das ist die Lehre aus ANANKEs `peer === self`-Bruch, wo 7/7 grün
waren und der Hauptclaim trotzdem falsch. Deshalb läuft `beweise` zusätzlich 200
Läufe unter einer absichtlich verletzten Invariante und meldet Fehlschlag, wenn der
Prüfer sie **nicht** in allen 200 Fällen sieht.

---

## 5. Reichweite — was der Satz nicht leistet

**Er gilt für den Instruktionssatz, über alle Läufe.** Das ist mehr als die sechs
Falsifizierer leisten, die nur einzelne Läufe prüfen.

**Er gilt nicht für die Einbettung — und zwar auf eine Weise, die man genau lesen
muss.** T3 (Herzschlag) und T4 (Zweitprogramm) **widerlegen Satz 4 nicht**. Der Satz
bleibt wahr: die `karenz(z)` kegelfremden Schritte finden statt. Was sich ändert, ist
**wer sie bezahlt** — der Host oder ein zweiter Mieter statt des lesenden Programms.
Satz 4 sagt über die Herkunft der Fremdschritte nichts, und kann es nicht, weil das
Substrat sie nicht unterscheiden kann.

> Der Satz sichert die **Existenz** der Bezahlung. Er sichert nicht ihre
> **Zurechnung**. Genau deshalb ist der Host-Vertrag H1–H5 Teil der Spezifikation und
> nicht Beiwerk.

Weiter nicht geleistet:

- **Keine Mechanisierung.** Siehe Vorbemerkung.
- **Keine Aussage über v1.** Bedingungen, Schleifen mit datenabhängigem Abbruch oder
  Rekursion sind nicht abgedeckt; Lemma 0 hängt an der Monotonie der Ids, die eine
  reichere Sprache brechen könnte.
- **Keine Aussage über Nebenläufigkeit.** Der Lauf ist eine Folge, keine Halbordnung.
- **Die Gegenprobe prüft Invarianten, keine Sätze.** Sie kann die Sätze widerlegen,
  nicht belegen. Sie hat es in 2000 Läufen nicht getan.
