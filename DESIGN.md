# KARENZ — Design

Ausführbare Spezifikation. Begründung, Filterergebnisse und Glossar stehen in
`CONCEPT.md`; dieses Dokument ist so geschrieben, dass jemand daraus das Artefakt
bauen kann, ohne `CONCEPT.md` gelesen zu haben.

---

## 1. Zustandsmodell

```
Id     = Nat                      # global fortlaufend, nie wiederverwendet
Wert   = Int

Zelle  = {
    id     : Id
    wert   : Wert
    kegel  : Menge[Id]            # {id} vereinigt mit den Kegeln aller Argumente
    karenz : Nat                  # = |kegel|, bei Erzeugung fixiert
    reife  : Nat                  # startet 0
}

Welt   = {
    zellen  : Liste[Zelle]        # alle je erzeugten, in Erzeugungsreihenfolge
    umgebung: Map[Name, Id]       # Namensbindung; Zellen selbst sind unveraenderlich
    schritte: Nat
}
```

Zellen werden **nie** entfernt. Eine Neubindung von `p` verdeckt die alte Zelle,
löscht sie aber nicht — die alte Zelle reift weiter mit. Das ist teuer und
absichtlich nicht optimiert (siehe §7).

---

## 2. Schrittregel — die einzige nichttriviale Regel

Ein **Schritt** ist genau eine Zellerzeugung.

```
schritt(op, argnamen) -> Zelle:
    args   = [zelle(umgebung[n]) fuer n in argnamen]
    t.id   = frisch()
    t.wert = anwenden(op, [a.wert fuer a in args])
    t.kegel  = {t.id} vereinigt mit (vereinigung der a.kegel)
    t.karenz = |t.kegel|
    t.reife  = 0

    # Reifung: NUR hier, NUR fuer kegel-disjunkte Zellen
    fuer z in welt.zellen:                       # alle bereits existierenden
        wenn t.kegel geschnitten z.kegel == {}:
            z.reife += 1

    welt.zellen.anhaengen(t)
    welt.schritte += 1
    gib t zurueck
```

Konsequenzen, die aus dieser Regel und sonst nichts folgen:

* Eine frisch erzeugte Zelle hat `reife = 0`. Sie kann nie durch ihre eigene
  Erzeugung reifen.
* Jede Zelle im Kegel von `t` — also jeder Vorfahre und jeder Nachfahre, der `t`
  benutzt — geht bei diesem Schritt leer aus.
* Ein Literal hat `kegel = {id}`, also `karenz = 1`: selbst `a := 6` braucht einen
  Fremdschritt, bevor `zeige a` etwas ausgibt.
* Aufwand pro Schritt: O(|zellen| · |kegel|). Wird nicht wegoptimiert (§7).

---

## 3. Lesen

```
zeige(name):
    z = zelle(umgebung[name])
    wenn z.reife >= z.karenz:  drucke z.wert
    sonst:                     drucke "unreif (reife {z.reife} / karenz {z.karenz})"

stand(name):
    z = zelle(umgebung[name])
    drucke "{name}: reife {z.reife} / karenz {z.karenz} / kegel {|z.kegel|}"
```

**`zeige` und `stand` sind keine Schritte.** Sie erzeugen keine Zelle, erhöhen
`welt.schritte` nicht und reifen nichts. Andernfalls könnte Lesen sich selbst
bezahlen und die konstitutive Eigenschaft wäre wirkungslos.

`zeige` **blockiert nicht** und wirft nicht — es druckt den Unreif-Bericht und
fährt fort. Ein Fehler wäre eine Aussage über Korrektheit; Unreife ist keine.

`stand` gibt nur Zähler und Kegelgröße aus, nie den Wert. Diese drei Zahlen hängen
ausschließlich von der Programmstruktur ab, nicht vom Wertinhalt (siehe
`CONCEPT.md` §7.6 zur Kanal-Einschränkung).

---

## 4. Instruktionssatz (v0, vollständig)

```
<name> := <int>                  # Literal, ein Schritt
<name> := <name> <op> <name>     # op in { + , - , * }, ein Schritt
zeige <name>                     # kein Schritt
stand <name>                     # kein Schritt
wiederhole <int>: <instr>        # rein syntaktisch: n Kopien von <instr>
# ... bis Zeilenende                 Kommentar
```

Operanden binärer Operationen sind **immer Namen**, nie Inline-Literale. Grund:
Ein Inline-Literal müsste entweder eine Zelle erzeugen (dann ist die Notation
irreführend) oder keine (dann gäbe es Werte ohne Kegel, und die Regel aus §2 hätte
eine Ausnahme). Ausnahmen an dieser Stelle sind genau der Weg, auf dem der Zug
verwässert.

`wiederhole` ist ein Makro mit konstanter Zählung. Kein datenabhängiger Abbruch,
keine Bedingungen, keine Sprünge. v0 ist nicht Turing-vollständig; das ist erklärt
und beabsichtigt (`CONCEPT.md` §7.5).

---

## 5. Der Referenz-Host — Vertrag

Die These wird von der Verdrahtung getragen, nicht nur vom Instruktionssatz.
Deshalb ist der Host Teil der Spezifikation, nicht Beiwerk.

| # | Zusicherung | Bruch bedeutet |
|---|---|---|
| H1 | **Genau ein Nutzerprogramm pro Welt.** | Zwei Programme reifen einander gratis (`CONCEPT.md` §6.5). |
| H2 | **Keine nicht zugerechnete Schrittquelle.** Kein Idle-Tick, kein GC-Schritt, keine Telemetrie, kein REPL, das den Prompt als Schritt zählt. | Alles reift gratis (§6.4). |
| H3 | **Kein Literal-Interning, keine Value-Numbering, keine CSE.** Jedes `x := 6` erzeugt eine eigene Id. | Kegel kollabieren; jedes Programm, dessen Ballast ein Literal mit dem Ziel teilt, verstummt (§6.3, T2). |
| H4 | **`karenz` ist nicht konfigurierbar.** `karenz(z) = |kegel(z)|`, hart. | Antimonotonie verschwindet, KARENZ fällt auf ein Quota zurück (§6.6). |
| H5 | **Keine Zellsammlung.** | Reifungsbuchhaltung verlöre Zellen; Effekt unbestimmt. |

Die Schalter `--herzschlag`, `--zweitprogramm`, `--karenz=const:K` und `--interning`
verletzen H1–H4 **absichtlich** und sind die ausführbaren Falsifizierer (§8).
Sie sind kein Konfigurationskomfort. Sie stehen im Artefakt, damit der Bruch
vorführbar ist statt behauptet.

---

## 6. Demo — was auf dem Bildschirm passiert

Ein Aufruf, `karenz demo`, führt fünf Programme aus und druckt eine Zeile je
Programm. Ziel: unter einer Minute, ohne Erklärung durch einen Anwesenden.

### D1 `naiv.krz` — die Referenz

```
a := 6                  # S1  kegel{a}      karenz 1
b := 7                  # S2  kegel{b}      -> reife(a)=1
p := a * b              # S3  kegel{a,b,p}  karenz 3, reife 0
m := 6                  # S4  disjunkt      -> reife(p)=1
n := m + m              # S5  disjunkt      -> reife(p)=2
o := n + n              # S6  disjunkt      -> reife(p)=3
zeige p                 # 3 >= 3
```
**Ausgabe: `42`.** Drei Ballastschritte sind genau die Karenz von `p`.
Mit zwei Ballastschritten schweigt dasselbe Programm — eine Zeile Unterschied.

Der Ballast benutzt absichtlich dasselbe Literal `6` wie `a`. Ohne Interning sind
das zwei verschiedene Zellen, alles ist disjunkt. Unter `--interning` (H3) ist es
dieselbe Zelle, der Ballast fällt in den Kegel von `p`, und genau diese Datei
verstummt — T2 ist damit ein Schalter-Flip auf dem Demoprogramm statt einer
Sonderdatei.

### D2 `optimiert.krz` — dieselbe Rechnung, Ballast entfernt

```
a := 6
b := 7
p := a * b
zeige p
```
**Ausgabe: `unreif (reife 0 / karenz 3)`.**
Der Unterschied zu D1 ist exakt das, was jeder Optimierer als Erstes tut: toten
Code entfernen. `m`, `n`, `o` werden nirgends verwendet.

### D3 `mehr_muehe.krz` — hundert Schritte, alle am Ziel

```
a := 6
b := 7
p := a * b
z := 0                  # kegel{z}, disjunkt -> reife(p)=1
wiederhole 100: p := p + z
zeige p
```
Jede Iteration bindet `p` an eine neue Zelle mit
`kegel = {neu} ∪ kegel(p_alt) ∪ {z}`; die Karenz wächst pro Iteration um 1, die
Reife bleibt 0, weil jeder dieser Schritte im eigenen Kegel liegt.

**Ausgabe: `unreif (reife 0 / karenz 104)`.**
Hundertmal mehr Arbeit, und der Wert ist weiter entfernt als in D2. Das ist die
Vorzeichenumkehr gegenüber jedem Proof-of-Work-Gate, live auf dem Schirm.

### D4 `duplikat.krz` — der Programm-Falsifizierer, mitgeliefert

```
a := 6
b := 7
p := a * b              # karenz 3
c := 6                  # disjunkt -> reife(p)=1
d := 7                  # disjunkt -> reife(p)=2
q := c * d              # disjunkt -> reife(p)=3
zeige p                 # 42
zeige q                 # unreif (reife 0 / karenz 3)
```
**Ausgabe: `42` und `unreif (reife 0 / karenz 3)`.**
Die Arbeit, die `p` lesbar gemacht hat, war **nützlich** — sie hat dasselbe
Ergebnis noch einmal berechnet. Damit ist „nur nutzlose Arbeit zahlt" widerlegt.
Von zwei identischen Werten ist genau einer lesbar. Das steht so in der Demo, weil
es die Claim einschränkt und nicht weginterpretiert werden soll.

### D5 `optimiert.krz --herzschlag` — der Einbettungs-Falsifizierer

Das Programm aus D2, **unverändert**. Der Host injiziert vor jeder Instruktion
`K` Zellen `h_i := 0` mit `kegel = {h_i}`, disjunkt zu allem — das Modell einer
Umgebung, die mit eigener Rate tickt (GC-Thread, Telemetrie, Idle-Loop). Default
`K = 3`.

Da `p` bei der drittletzten Instruktion entsteht und danach nur noch `zeige p`
folgt, gilt exakt **`reife(p) = K`**. Der Bruch ist deshalb scharf und nicht
zufällig: Er tritt genau ab `K ≥ karenz(p) = 3` ein.

**Ausgabe bei `K = 3`: `42`.**
Kein Programmtext geändert, keine Substratregel verletzt, sämtliche
Instruktionssatz-Tests grün — und die These ist unsichtbar. Der Bruch sitzt in der
Verdrahtung. Der vollständige Verlauf `K = 0,1,2,3` läuft als T3 in §8.

### Erwartete Gesamtausgabe

```
D1  naiv.krz                     42
D2  optimiert.krz                unreif (reife 0 / karenz 3)
D3  mehr_muehe.krz               unreif (reife 0 / karenz 104)
D4  duplikat.krz                 42   |   q: unreif (reife 0 / karenz 3)     [Leck 6.1]
D5  optimiert.krz --herzschlag   42                                          [Bruch 6.4]

D1 gegen D2:  Ballast entfernen nimmt dem Programm die Ausgabe.
D2 gegen D3:  Muehe am Ziel entfernt das Ziel.
D4 und D5:    die zwei Stellen, an denen die Claim nicht traegt.
```

---

## 7. Was ausdrücklich nicht optimiert wird

Der Reifungs-Scan in §2 ist O(|zellen| · |kegel|) pro Schritt. Die naheliegenden
Optimierungen sind alle verboten, weil sie die Regel verändern statt sie zu
beschleunigen:

* **Kegel als Bitset mit gemeinsamem Wurzelknoten** — würde alles verbinden.
* **Literal-Deduplizierung** — H3, Kegelkollaps.
* **Tote Zellen sammeln** — H5, ändert die Buchhaltung.
* **Reifung faul erst bei `zeige` berechnen** — verlöre die Erzeugungsreihenfolge
  und damit die Aussage „reift *seit* seiner Erzeugung".

Eine korrekte Beschleunigung (Kegel als Intervall-Mengen, inkrementelle
Disjunktheitsindizes) ist möglich und uninteressant. Sie gehört nicht in v0.

---

## 8. Falsifikations-Suite (Teil des Artefakts, nicht Anhang)

`karenz falsifiziere` läuft und druckt für jeden Punkt *erwartet* gegen *beobachtet*.

| Test | Verletzt | Erwartet | Bedeutung bei Abweichung |
|---|---|---|---|
| `T1 duplikat` | — | `p` → `42`, `q` → `unreif 0/3` | Bleibt der Bruch aus, ist der Kegelbegriff enger als dokumentiert. |
| `T2 interning` | H3 | `naiv.krz` fällt von `42` auf `unreif 0/3` | Bleibt es lesbar, kollabieren die Kegel nicht wie behauptet. |
| `T3 herzschlag` | H2 | `K=0,1,2` → `unreif K/3`; `K=3` → `42` | Weicht die Reihe ab, ist meine Erklärung der Reifungsquelle falsch. |
| `T4 zweitprogramm` | H1 | `optimiert.krz` → `42` | Bleibt es stumm, gilt die Ein-Programm-Annahme nicht als tragend. |
| `T5 karenz=const:1` | H4 | `karenz 104` → `karenz 1` | Wächst die Karenz weiter, erkläre ich die Antimonotonie falsch. |
| `T6 zeige-ist-schritt` | §3 | drittes `zeige p` → `42` | Bleibt es stumm, ist die Begründung in §3 überflüssig. |

T3 und T4 greifen die Einbettung an, T2 und T5 die Konfiguration, T1 und T6 das
Programm bzw. die Semantik. Eine grüne Instruktionssatz-Suite allein hätte T2–T5
nie hergestellt — das ist der Grund, warum sie mitläuft.

T3 und T4 zeigen dasselbe Ergebnis mit unterschiedlicher Herkunft der Schritte:
einmal Host-Umgebungsarbeit, einmal ein zweiter Nutzer. **Das Substrat kann die
beiden nicht unterscheiden** — es sieht nur Kegel. Das ist die präzise Fassung
der Kontextannahme, die die These trägt.

---

## 9. Umsetzung (gebaut)

Eine Datei, Python 3, keine Abhängigkeiten, keine Installation.

```
karenz.py                 Zelle/Welt §1 · Schrittregel §2 · Lesen §3 ·
                          parse §4 · Host+Schalter §5 · demo §6 · falsifiziere §8
programme/  naiv.krz  optimiert.krz  mehr_muehe.krz  duplikat.krz
            lesen_lesen.krz (T6)     zweit.krz (T4)
```

```
python3 karenz.py demo            # §6, fünf Zeilen, unter einer Minute
python3 karenz.py falsifiziere    # §8, sechs Falsifizierer
python3 karenz.py beweise         # BEWEIS.md §4, Invarianten + Negativkontrolle
python3 karenz.py lauf programme/naiv.krz [--herzschlag[=K]] [--interning]
                                         [--karenz=const:K] [--zeige-ist-schritt]
                                         [--zweitprogramm=DATEI]
```

Der Schrankensatz — die Aussage über **alle** Läufe statt über einzelne — steht in
[BEWEIS.md](./BEWEIS.md): `zeige z` gelingt nur, wenn mindestens `|kegel(z)|`
kegelfremde Schritte stattgefunden haben, und ein Lauf mit gelungener Lesung umfasst
mindestens `2·|kegel(z)|` Schritte. Satz 5 dort zeigt zugleich, dass diese Schranke
scharf ist und sich durch **Neuberechnung** von `z` begleichen lässt — womit D4 vom
Leck zum Theorem wird.

**Abnahmekriterium erfüllt.** `demo` gibt die Tabelle aus §6 zeichengenau aus;
`falsifiziere` bestätigt alle sechs Erwartungen aus §8 — einschließlich T1 und
T3/T4, die die Claim einschränken. Alle sechs Erwartungen standen vor dem Bauen
fest und wurden nicht nachträglich an das Beobachtete angepasst; die einzigen
Korrekturen betrafen T2 (die ursprüngliche Formulierung „kein Wert wird je
lesbar" war zu stark — Interning kollabiert nur Kegel mit *gleichen* Literalen)
und die Rate `K` des Herzschlags, die in der Spezifikation nicht beziffert war.

---

## Anhang A — Verworfene Prämissen-Familien

Vollständig in `CONCEPT.md` §3 verankert; hier die Begründungen, damit dieses
Dokument allein lesbar bleibt.

**A1 — Instruktionen sind die knappe Ressource, Ausführung verbraucht sie.**
Gescheitert an F1. X = *Chemische Abstrakte Maschine* (Berry/Boudol), *lineare
Logikprogrammierung* (Lolli, Celf), *Multiset-Rewriting*. Wer nur „CHAM" bekommt,
baut Multimengen von Termen, deren Reaktionen Reagenzien verbrauchen und Produkte
erzeugen — verhaltensäquivalent, ohne dass die Prämisse etwas beigetragen hätte.

**A2 — Gleichheit ist nicht gegeben, sondern muss bezeugt werden.**
Gescheitert an F1. X = *Martin-Löf-Identitätstyp* / *Setoid*. Wer nur
„propositionale Gleichheit, kein entscheidbares `==`" bekommt, baut genau das:
Gleichheit als Typ, Beweise als Werte, Vergleich nur mit Zeugen.

**A3 — Ein Wert entsteht nur als Koinzidenz zweier unabhängiger Vorschläge.**
F1 hätte gehalten (der Zug „keine Literale, keine unäre Konstruktion" wird von
*Join-Kalkül*, *Linda* und *byzantinischem Quorum* nicht erzeugt). Gescheitert an
**F3**: „unabhängig" ist im Substrat nicht prüfbar — ein Programm gabelt und
schlägt zweimal dasselbe vor. Was übrig bleibt, ist „binäre Konstruktoren mit
Gleichheitsbedingung", also eine redundante Stelligkeit mit einem Namen darauf:
Dekoration. Der Rest fiele dann an F1 gegen *n-of-m-Voting*.

**A4 — Es gibt keine Konstanten; jeder Wert stammt aus verrauschter Messung.**
Gescheitert an F1, wie in der Aufgabenstellung vorhergesagt. X = *I/O-Effekt*,
*nichtdeterministischer Automat mit Orakel*, *probabilistische Programmierung* —
jedes davon erzeugt den Entwurf vollständig.

**Ebenfalls verworfen: eine Lesart innerhalb der gewählten Familie.**
Die stärkere Behauptung *„ein Programm kann sich nicht selbst genügen; es braucht
einen Fremden"* ist von der Prämisse nicht gedeckt. Ballast, den ein Programm sich
selbst schreibt, ist ihm kegel-fremd und reift seine Werte. Diese Lesart fiel vor
dem Entwurf, nicht nachträglich.
