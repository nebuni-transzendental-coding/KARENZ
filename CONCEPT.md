# KARENZ — Konzept

Ein Substrat, in dem Lesbarkeit ausschließlich mit Arbeit bezahlt wird, die dem
gelesenen Wert nichts beiträgt.

---

## 1. Nordstern und Zweck

**Was ein Aufruf zeigt** — die fünf Demo-Zeilen, hier annotiert um das Programm, das sie
erzeugt. Die Spalte *Ausgabe* zitiert wörtlich; die vollständige Ausgabe im Mitschnitt steht in
[`DESIGN.md`](DESIGN.md) §6.

| | Programm | Ausgabe |
|---|---|---|
| **D1** | `naiv.krz` — `a:=6  b:=7  p:=a*b`, dazu 3 Schritte Ballast | `42` |
| **D2** | `optimiert.krz` — dasselbe, Ballast entfernt | `unreif (reife 0 / karenz 3)` |
| **D3** | `mehr_muehe.krz` — dasselbe, 100 Schritte zusätzlich *auf `p`* | `unreif (reife 0 / karenz 104)` |
| **D4** | `duplikat.krz` — dasselbe, Neuberechnung unter neuem Namen | `42`, daneben `q: unreif (reife 0 / karenz 3)` — Leck 6.1 |
| **D5** | `optimiert.krz --herzschlag` — Programm unverändert | `42` — Bruch 6.4 |

Ein Aufruf, unter einer Minute, fünf Zeilen.

**Welche Eigenschaft dadurch sichtbar wird:**

* D1 gegen D2: Ein Optimierer, der toten Code entfernt — die selbstverständlichste
  Transformation, die es gibt — nimmt dem Programm die Fähigkeit, sein eigenes
  Ergebnis auszugeben. Die Rechnung ist identisch, das Resultat identisch, nur der
  Ballast fehlt. **Bezahlt wird mit Schritten außerhalb des Kegels von `p`.**
  Nicht — wie das Wort „Ballast" nahelegt — mit *nutzloser* Arbeit: „Ballast" ist
  `[EVOKATIV]`, und D4 zeigt unten, dass auch nützliche Arbeit zahlt, solange ihr
  Kegel disjunkt ist. Wer nur diesen Abschnitt liest, soll nicht die stärkere
  Lesart mitnehmen, die §7.2 ausdrücklich zurückweist.
* D2 gegen D3: Hundert zusätzliche Schritte, die alle *am Wert selbst* arbeiten,
  machen ihn nicht lesbarer, sondern strikt unlesbarer — die Karenz wächst, die
  Reife nicht. **Mühe am Ziel ist antimonoton.** Genau das trennt KARENZ von jedem
  Proof-of-Work-, Quota- und Scheduler-Gate, in denen mehr Arbeit immer näher ans
  Ziel führt.
* D4 und D5 sind die zwei Falsifizierer, die ich selbst mitliefere (Abschnitt 6).

---

## 2. Konstitutive Eigenschaft (ein Satz)

> Ein Wert wird lesbar allein durch Rechenschritte, deren Abhängigkeitskegel mit
> seinem eigenen disjunkt ist; Arbeit an ihm selbst zahlt nie, sondern erhöht den
> Preis.

---

## 3. Prämisse (festgehalten in Schritt 1, vor jedem Entwurf)

**Familie F3, Register temporal/prozessual:**

> **P:** Ein Wert reift weder durch Zeit noch durch eigene Herstellung, sondern
> nur durch Rechenarbeit, die ihn nicht braucht.

Die vier verworfenen Familien (Instruktionen-als-Ressource, bezeugte Gleichheit,
Koinzidenz zweier Vorschläge, Messung/Rauschen) stehen mit Begründung in
`DESIGN.md`, Anhang A.

---

## 4. F1 — Der Erzeugungs-Test

### 4.1 Wahl von X

Was ein kompetenter Ingenieur beim **Ansehen** des fertigen Artefakts sagen würde
(Kegelmengen, Disjunktheitstests, ein Zähler pro Zelle, ein blockierendes `zeige`):

* **X_a — „Im Grunde ein Interpreter mit Proof-of-Work-Gate vor der Ausgabe."**
* **X_b — „Im Grunde ein Quota-/Token-Bucket-Limit auf Lesezugriffe."**
* **X_c — „Im Grunde Taint-/Information-Flow-Tracking."** (wegen der Kegelmengen)

Ein vierter Kandidat, generationelle GC-Promotion („ein Objekt reift, indem
*andere* allozieren"), liegt begrifflich nahe und wird in 4.3 mitbehandelt.

### 4.2 Das Gedankenexperiment, je X

| X | Was der Ingenieur baut | Baut er dieses Artefakt? |
|---|---|---|
| **X_a** PoW-Gate | Vor der Ausgabe N Hashes rechnen, dann freigeben. Die Arbeit ist dem Ziel **gewidmet** (der Nonce committet auf den Block). | **Nein.** Bei ihm ist Arbeit am Ziel genau das, was freigibt. Bei KARENZ ist sie das Einzige, was *nicht* freigibt. Vorzeichen umgekehrt. |
| **X_b** Quota | Globaler Zähler, nach k Schritten (oder t Sekunden) ist gelesen erlaubt. | **Nein.** Ein globaler Zähler kennt kein „relativ zu welchem Wert". D2 und D3 wären bei ihm ununterscheidbar: beide haben Schritte gemacht. |
| **X_c** IFC/Taint | Labels/Kegel propagieren, illegale Flüsse **verbieten**. | **Nein.** IFC nutzt Kegel als Verbotskriterium und **kreditiert nie**. Kein IFC-System belohnt einen Wert dafür, dass anderswo etwas Unverwandtes gerechnet wurde. |
| GC-Promotion | Objekt wird nach überlebten Sammlungen befördert. | **Nein.** Promotion ist für das Programm unsichtbar und blockiert nie ein Lesen. |

### 4.3 Die Ableitungskette

```
P: "reift nur durch Arbeit, die ihn nicht braucht"
 |
 |-- (i) "ihn nicht braucht" ist relativ zu IHM
 |        -> Reife ist eine Groesse PRO WERT, nicht global.
 |
 |-- (ii) "braucht nicht" muss im Substrat entscheidbar sein
 |        -> Abhaengigkeitskegel + Disjunktheitstest ist die einzige im
 |           Substrat verfuegbare Approximation.
 |
 |-- (iii) Herstellungsarbeit ist per Definition NICHT fremd
 |        -> sie kann nie reifen. Bindet man die Schwelle an die
 |           Herstellungskosten, wirkt eigene Arbeit antimonoton.
 v
ZUG: Reifezaehler pro Wert, gespeist ausschliesslich von kegel-disjunkten
     Schritten, mit antimonotoner Wirkung eigener Arbeit.
 |
 v
FEHLT IN X_a/X_b/X_c: alle drei fuehren globale, in Arbeit MONOTONE Zaehler.
```

**Selbstkritik am ersten Pfeil.** (i) und (ii) sind erzwungen: ohne
Wert-Relativität hat „ihn nicht braucht" keinen Referenten, und ohne
Kegel-Disjunktheit gibt es im Substrat keinen anderen Test dafür. (iii) ist
**teilweise** erzwungen: dass eigene Arbeit *nicht kreditiert*, folgt direkt aus P;
dass sie den Preis *erhöht*, folgt erst aus der zusätzlichen Wahl
`karenz(v) = |kegel(v)|`. Diese Wahl ist die einzige ohne freie Konstante, aber sie
ist eine Wahl. Ich weise sie als solche aus, statt sie der Prämisse
unterzuschieben.

**Was die Prämisse sonst noch offenlässt.** Erzwungen ist die *qualitative Form*
des Zuges — pro Wert, fremd-kreditiert, nicht selbst-kreditierend. Drei
Freiheitsgrade bleiben, und alle drei sind Wahlen, keine Folgerungen:

* **Kegeltiefe.** „braucht ihn nicht" wird hier als *transitiver* Kegel gelesen.
  Die *direkte* Referenz wäre ebenso prämissenkonform und ergäbe ein anderes
  Substrat — D3s wachsende `karenz 104` hängt an der transitiven Wahl.
* **Kreditgranularität.** `reife += 1` je Fremdschritt. Eine Gewichtung nach
  Kegelgröße oder Rechenaufwand wäre gleichermaßen zulässig.
* **Schwellenformel.** `karenz = |kegel|`, siehe (iii) oben.

Grob geschätzt sind vier Fünftel des Mechanismus erzwungen und ein Fünftel
gewählt. Der F1-Zug — die Kombination *pro Wert · kegel-disjunkt kreditiert ·
eigene Arbeit zahlt nicht* — liegt vollständig im erzwungenen Teil; die drei
Freiheitsgrade betreffen seine Kalibrierung, nicht seine Identität.

**Perversität des Zuges.** Er ist ingenieurmäßig nicht motivierbar: er verlangt,
für jede lebende Zelle bei jedem Schritt einen Mengenschnitt zu prüfen, macht
Programme durch Optimierung kaputt, macht Common-Subexpression-Elimination
tödlich (Abschnitt 6.3) und stellt sicher, dass niemand sein eigenes Ergebnis
durch Anstrengung erreichen kann. Kein Zweck verlangt das.

---

## 5. F2 — Anti-Gaming-Spiegel

**Frage:** Sagt eine Reduktion das *überraschende* Verhalten vorher — D2 gegen D3,
also „optimieren macht stumm **und** mehr Mühe am Ziel macht stummer"?

* „Quota" (X_b) sagt nur „irgendwann blockiert es" vorher — Oberklasse.
* **„Proof of Work" (X_a) ist der gefährliche Fall und war feiner als mein erstes
  X.** PoW sagt „nutzlos verbrannte Arbeit ist die Währung" vorher — das ist die
  halbe Überraschung. **F1 wurde deshalb mit X_a wiederholt.**
* Ergebnis der Wiederholung: PoW erklärt D1/D2, aber sagt für D3 das **Gegenteil**
  vorher. In jedem PoW-System bringt zusätzliche Arbeit am Ziel das Ziel näher; in
  KARENZ entfernt sie es. Diese Vorzeichenumkehr wird von keiner der Reduktionen
  erzeugt.
* Ein X, das die Umkehr vorhersagt, müsste „PoW, bei dem der Nonce nur zählt, wenn
  er nichts mit dem Block zu tun hat" lauten — das enthält meinen Zug bereits und
  ist nach den Regeln als X unzulässig.

**Sieb-Ergebnis: durchgelassen, nach einer Wiederholung von F1 mit dem feineren X_a.**

---

## 6. F3 — Falsifizierer

Jeder Punkt ist eine konkrete Beobachtung, die die Claim widerlegt. Die Angriffe 6.4
und 6.5 greifen die **Einbettung** an, nicht das Programm.

### 6.1 Duplikat-Angriff (Programm) — *erwarteter Bruch, wird mitgeliefert*
Berechnet man dasselbe Ergebnis unter frischen Namen, ist der Kegel disjunkt, das
Original reift, und die Arbeit war **nützlich**. Das falsifiziert die starke
Lesart „nur nutzlose Arbeit zahlt". Es falsifiziert **nicht** die konstitutive
Eigenschaft aus Abschnitt 2, die nur über Kegel redet. Konsequenz: Die Claim steht
in der engen Form; das Leck läuft als Demo D4 mit. Nebenbefund, den ich nicht
wegdefinieren will: von zwei identischen Werten ist genau einer lesbar.

### 6.2 Ausbleiben des Bruchs in 6.1
Falls D4 **nicht** bricht, ist mein Kegelbegriff enger als beschrieben (etwa weil
Literale interniert werden) — dann ist die Beschreibung in `DESIGN.md` falsch.

### 6.3 Kegel-Kollaps (Programm) — *bestätigt als T2*
Werden gleiche Literale zu einer Zelle zusammengelegt (Value Numbering, CSE,
String-Interning der Host-Sprache), fällt der Ballast in den Kegel des Ziels und
das Programm verstummt. Gemessen: `naiv.krz` gibt `42` aus und unter
`--interning` `unreif (reife 0 / karenz 3)` — **allein weil sein Ballast zufällig
dasselbe Literal `6` verwendet wie ein Faktor des Ergebnisses**. Eine
Wertkoinzidenz in unbeteiligtem Code entscheidet über die Lesbarkeit.
Beobachtung, die widerlegt: dasselbe Programm bleibt unter `--interning` lesbar.
Dann kollabieren die Kegel nicht wie beschrieben.

### 6.4 Herzschlag (Einbettung) — *bestätigt als T3*
Fügt der Host irgendeine nicht zugerechnete Schrittquelle hinzu — Idle-Loop,
GC-Thread, Telemetrie-Tick, ein REPL, das den Prompt als Schritt zählt —, reift
alles gratis, D2 druckt 42, und **jeder Instruktionssatz-Test bleibt grün**.
Gemessen über die Umgebungsrate `K` (Takte je Instruktion): `K=0,1,2` ergibt
`unreif (reife K / karenz 3)`, `K=3` ergibt `42`. Der Bruch tritt exakt ab
`K ≥ karenz(p)` ein. Beobachtung, die widerlegt: Der Referenz-Host macht auch nur
einen Schritt, der keiner Nutzerzelle zugerechnet ist. Läuft als `--herzschlag[=K]`.

### 6.5 Mehrprogramm-Welt (Einbettung) — *bestätigt als T4*
Zwei unabhängige Nutzerprogramme in derselben Welt reifen einander umsonst. Die
Antagonie zwischen Effizienz und Lesbarkeit gilt also nur in einer **geschlossenen
Ein-Programm-Welt**. Das ist die tragende Kontextannahme. Beobachtung, die
widerlegt: die Claim wird ohne diese Einschränkung behauptet.

Gemessen liefert T4 dasselbe Ergebnis wie T3 (`42`) — mit dem Unterschied, dass
die Schritte hier von einem zweiten Nutzerprogramm stammen statt vom Host. **Das
Substrat kann die beiden nicht unterscheiden; es sieht nur Kegel.** Das ist die
schärfste Fassung der Einschränkung: Nicht die Herkunft der Fremdarbeit trägt die
These, sondern allein ihre Abwesenheit.

### 6.6 Karenz-Konfiguration (Einbettung) — *bestätigt als T5*
Ist `karenz` konfigurierbar (`--karenz=const:1`, `--karenz=0`), verschwindet die
Antimonotonie und damit der Unterschied zu X_b. Gemessen: D3 meldet `karenz 104`
im Referenzbetrieb und `karenz 1` unter `--karenz=const:1`; die eigene Mühe
erhöht den Preis dann nicht mehr. Beobachtung, die widerlegt: D3 zeigt die Umkehr
auch unter `--karenz=const:1` — dann erkläre ich den Effekt falsch.

### 6.7 Lesen als Schritt (Semantik) — *bestätigt als T6*
Wäre `zeige` ein Schritt, könnte ein Programm sich durch bloße Wiederholung des
Lesens selbst reif lesen. Gemessen unter `--zeige-ist-schritt`: dreimal
`zeige p` liefert `unreif 1/3`, `unreif 2/3`, `42`. Im Referenzbetrieb bleibt es
dreimal `unreif 0/3`. Das ist der Grund für die Festlegung in `DESIGN.md` §3, und
es ist die Stelle, an der die konstitutive Eigenschaft am billigsten zu
verlieren wäre.

---

## 7. Ehrlichkeits-Grenze — was **nicht** behauptet wird

1. **Nicht:** „Ein Programm kann sich nicht selbst genügen." Es kann. Ballast, der
   ihm selbst fremd ist, reicht. Diese stärkere Lesart hat die Prämisse nie getragen
   und wurde in Schritt 2 verworfen.
2. **Nicht:** „Nur nutzlose Arbeit zahlt." 6.1 zeigt das Gegenteil. Behauptet wird
   nur: Arbeit **im Kegel** zahlt nicht.
3. **Nicht:** eine Aussage über Zeit, Nebenläufigkeit oder Verteilung. KARENZ hat
   keine Uhr und keinen Nichtdeterminismus.
4. **Nicht:** Linearität oder Affinität. Werte sind frei kopierbar und beliebig oft
   lesbar; nichts wird durch Lesen verbraucht. Die Knappheit sitzt woanders.
5. **Nicht:** Berechnungsstärke. v0 hat keine Schleifen mit datenabhängigem Abbruch
   und keine Bedingungen; es ist nicht Turing-vollständig. Die Claim betrifft die
   Verrechnung von Lesbarkeit, nicht die Ausdrucksstärke.
6. **Nicht:** Sicherheit, Kryptografie oder Zugriffskontrolle. Die Zählerabfrage
   `stand` legt Kegelgrößen offen; sie hängt nicht vom Wertinhalt ab, aber sie ist
   ein Kanal.
7. **Nicht:** Neuheit im Sinne von „so etwas gab es noch nie". Behauptet wird
   ausschließlich das Ergebnis von F1/F2: ein Zwang, der aus Zweckmäßigkeit nicht
   entstanden wäre.

---

## 8. Mechanik als Skizze

Vollständige Semantik in `DESIGN.md`. Der Kern:

```
Zelle  = { id, wert, kegel: Menge[Id], karenz: Nat, reife: Nat }

erzeugen(t, args):
    t.kegel  = {t.id} vereinigt mit kegel(a) fuer alle a in args
    t.karenz = |t.kegel|
    t.reife  = 0
    fuer jede andere lebende Zelle z:
        wenn kegel(t) geschnitten kegel(z) == leer:  z.reife += 1

zeige(z):
    wenn z.reife >= z.karenz:  gib z.wert aus
    sonst:                     "unreif (reife R / karenz K)"     # kein Schritt
```

`zeige` ist selbst kein Schritt und reift nichts — sonst könnte Lesen sich selbst
bezahlen.

---

## 9. Glossar

| Begriff | Status | Definition bzw. Warnung |
|---|---|---|
| **Zelle** | `[VERBINDLICH]` | Unveränderliches Tupel `(id, wert, kegel, karenz, reife)`. |
| **Abhängigkeitskegel** `kegel(z)` | `[VERBINDLICH]` | `{z.id} ∪ ⋃ kegel(arg)`, transitiv, rein syntaktisch. |
| **Fremdschritt** (bzgl. z) | `[VERBINDLICH]` | Schritt, der Zelle `t` erzeugt mit `kegel(t) ∩ kegel(z) = ∅`. |
| **Reife** `reife(z)` | `[VERBINDLICH]` | Anzahl der Fremdschritte seit Erzeugung von `z`. Ein Zähler, nichts weiter. |
| **Karenz** `karenz(z)` | `[VERBINDLICH]` | Schwelle, `= |kegel(z)|`. |
| **Lesbar** | `[VERBINDLICH]` | `reife(z) ≥ karenz(z)`. |
| **Welt** | `[VERBINDLICH]` | Menge der Zellen plus Schrittzähler. Geschlossen: keine Schrittquelle außerhalb. |
| **Schritt** | `[VERBINDLICH]` | Eine Zellerzeugung. `zeige` und `stand` sind keine Schritte. |
| „Fremdheit", „das Fremde" | `[EVOKATIV]` | Kurzwort für Kegel-Disjunktheit. **Nie beweisführend.** Kein Bezug auf Alterität irgendeiner Art. |
| „Reifen", „Mündigkeit" | `[EVOKATIV]` | Prosa für „Zähler erreicht Schwelle". **Nie beweisführend.** |
| „Ballast", „Verschwendung" | `[EVOKATIV]` | Prosa für Schritte mit disjunktem Kegel. Sagt nichts über Nutzen — siehe 6.1. |
| „Beobachtung" | `[EVOKATIV]` | Prosa für `zeige`. |
| „Anerkennung" | `[EVOKATIV]` | Kommt in KARENZ **nicht** vor; hier nur genannt, damit es nicht später einwandert. |

Die Zeile, an der sich Gewicht ohne Argument einschleichen würde, ist
„Fremdheit". Sie ist im Substrat exakt ein Mengenschnitt auf Integer-Ids.
