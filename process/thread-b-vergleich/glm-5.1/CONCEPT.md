# CONCEPT.md — Thread B: Ein Substrat mit generativem Zwang

> Greenfield. Keine Fortschreibung früherer Entwürfe. Die Filter F1–F3
> entscheiden; kein Filter schreibt eine Antwort vor.

## Nordstern und Zweck

Zweck (verbindlich): Ein Außenstehender führt das Artefakt aus und sieht in
unter einer Minute eine Überraschung, die eine konstitutive Eigenschaft
**offenbart** — nicht ein Gimmick.

Nordstern dieses Dokuments: herausfinden, ob eine Prämisse existiert, deren
Zwang ein ingenieurmäßig **perverser** Zug ist, den keine Kategorie X
hervorbringt. Gefunden wurde: im durchsuchbaren Raum **nein**. Das wird im
Folgenden nicht behauptet, sondern vorgeführt — inklusive der runnableen
Falsifikation, die den Bruch sichtbar macht.

## Konstitutive Eigenschaft (Ergebnis-Satz)

> Es wurde **keine** Prämisse gefunden, deren erzwungener Zug unter F1+F2+F3
> nicht auf eine wiedererkennbare Kategorie reduziert. Das stärkste Substrat
> (Familie A) reduziert auf „ein Wald aus Paaren". Die konstitutive Eigenschaft
> ist kategorie-immanent, kein Surplus.

Das ist ein vollwertiges Negativergebnis gemäß „Gültige Ergebnisse". Es wird
vertreten, nicht als Vorläufer eines späteren Siegers umgedeutet.

## SCHRITT 1 — Prämissen-Survey (4 Familien, 4 Register)

| # | Register | Prämisse (commitment) | Zwang, der daraus folgt |
|---|----------|----------------------|--------------------------|
| A | strukturell/logisch | Nur **explizit behauptete** Gruppierungen existieren; es gibt keine freie Verknüpfung. | Kein automatischer Merge; jede Verbindung ist ein primitives Ereignis; Gleichheit ist strukturell, nicht inhaltsbasiert. |
| B | temporal/prozessual | Ein Resultat ist erst gültig, nachdem das Programm **nachgelagerte** Schritte getilgt hat; Halt blockiert bei Schuld > 0. | Schuldzähler, Halt-Gate, erzwungene Nebenschritte vor Terminierung. |
| C | relational/sozial | Fakten sind **standpunktrelativ**; kein privilegierter Globalstandpunkt; Uneinigkeit ist irreduzibel. | Standpunkt-Index; keine globale Anfrage; kein Merge ohne Standpunktwahl. |
| D | physikalisch/extern | Ein aufgezeichnetes Ereignis ist **nicht selbstinterpretierend**; spätere Ereignisse deuten es rückwirkend um. | Aufgeschobene Semantik; retroaktive Neubewertung; kein finaler Zustand vor Closure. |

Register sind ECHT verschieden (nicht vier Varianten einer Idee). Familie D
wird, wie verlangt, besonders streng geprüft (I/O-Falle).

## SCHRITT 2 — Stress-Test F1/F2/F3

Legende: F1-Pass = gegen grobe X überlebt. F2-Catch = ein feineres X fängt die
Überraschung; dann F1 mit diesem X wiederholt.

### Familie A — asserted grouping

**F1 (X benennen):** X₁ = geordnetes Event-Log; X₂ = AST/Parse-Baum; X₃ = freie Magme.

- X₁ baut Concat-Merge (assoziativ, frei). Zug „Merge ohne neues Primitiv
  undefiniert" fehlt. ✓ X erzeugt es nicht.
- X₂ baut Bäume mit freiem „Knoten anlegen". Merge = neue Wurzel (definiert).
  Zug fehlt gegen X₂ (oberflächlich). ✓
- X₃ baut totalen Operator. Zug „Operation nicht frei" fehlt. ✓

Ableitungskette: Prämisse „nur behauptete Gruppierungen" → erzwingt Zug
„keine freie Verknüpfung; jedes Paar primitives Ereignis" → Zug fehlt in X₁, X₃.

**F2 (Spiegel):** Feineres X = „manuell aufgebaute binäre Bäume **ohne** freie
Operation" (Φ). Φ fängt die Überraschung („kein freier Merge") ein.
F1 mit Φ: Ingenieur baut exakt Σ („Knoten anlegen" = „Gruppierung behaupten";
beide erlauben Merge nur via primitives Ereignis).
→ **GESCHEITERT.** Σ und Φ sind beobachtbar identisch; das vermeintlich
konstitutive „kein freier Merge" ist kategorie-immanent in Φ.

**F3:** siehe Falsifikation unten.

### Familie B — step-debt

**F1:** X₁ = Gas-Accounting (EVM, präbezahlt); X₂ = VDF (sequenzielle Verzögerung).
Beide erzeugen den Zug „Halt blockiert bis nachgelagerte *beliebige* Schritte
die Schuld tilgen" nicht (Gas ist prä-, VDF fordert spezifische Arbeit). ✓

**F2:** Feineres X = „counter-gated halt" (Halt erst bei Zähler==0, Zähler
dekrementiert pro Schritt). Fängt die Überraschung. F1 damit: Ingenieur baut
es direkt. → **GESCHEITERT.**

### Familie C — perspectival facts

**F1:** X₁ = Eventual Consistency; X₂ = kontextuelle Logik (McCarthy).
Beide erzeugen „kein Globalstandpunkt, Merge verweigert" nicht (EC konvergiert
per Merge-Definition; kontextuelle Logik hat Lift-Regeln). ✓ oberflächlich.

**F2:** Feineres X = „Multi-Agenten-Speicher mit restringierter Schnittstelle".
Zudem: „semantisch kein Globalstandpunkt" kollabiert — ist es eine
Schnittstellen-Restriktion (trivial, generierbar), oder eine Aussage über das
interne Modell? Ein System hat stets eine interne Repräsentation; ein externer
Beobachter kann sie global lesen. Damit ist die Eigenschaft Schnittstellen-Kosmetik.
→ **GESCHEITERT** (Reduktion + Illusionär-Kollaps).

### Familie D — retroaktive Umdeutung (streng geprüft)

**F1:** X₁ = Event-Sourcing (append-only, feste Semantik). Erzeugt
„retroaktive Umdeutung als konstitutiv" nicht (ES interpretiert sofort).
✓ oberflächlich.

**F2/I/O-Falle:** „Spätere Information deutet frühere um" = **externer Input
verändert den Zustand** = gerade „I/O-Effekt" / „Nichtdeterministischer Automat
mit Oracle". Ein Ingenieur mit „I/O-Effekt" baut es vollständig. Genau die
verlangte Verwerfung. → **GESCHEITERT.**

### Verdict-Tabelle

| Familie | F1 (grobe X) | F2 (feineres X) | F3-Einbettung | Verdict |
|---------|--------------|-----------------|---------------|---------|
| A asserted grouping | überlebt | Φ (Wald aus Paaren) fängt ein → F1 fällt | Wurzel-Einbettung bricht Claim | **GESCHEITERT** |
| B step-debt | überlebt | counter-gated halt fängt ein → F1 fällt | Halt-Gate umgehbar | **GESCHEITERT** |
| C perspectival facts | überlebt | multi-agent store + Restriktion; semantischer Kollaps | externer Beobachter liest global | **GESCHEITERT** |
| D retroaktive Umdeutung | überlebt | **I/O-Effekt / Oracle** (verlangte Verwerfung) | Closure erzwingen → normales Event-Sourcing | **GESCHEITERT** |

Kein Favorit wurde geschont. Alle vier fallen.

## SCHRITT 3 — Falsifikations-Skizze (stärkster Kandidat: Familie A)

```
# Claim A: "Nur explizit behauptete Gruppierungen existieren; keine freie
# Verknüpfung. Diese Eigenschaft ist konstitutiv, nicht kosmetisch."
#
# Falsifikator: Φ (ein Wald binärer Bäume ohne freie Operation) reproduziert
# das beobachtbare Verhalten von Σ vollständig. Σ hat kein Surplus.

def trace(seq, sys):           # beobachtbare Spur = Folge (Aktion, Antwort)
    return [(a, sys.act(a)) for a in seq]

# (1) Programmangriff: gleiche Sequenz → gleiche Spur?
for seq in random_sequences(1000):
    assert trace(seq, Σ) == trace(seq, Φ)   # bricht ⇒ Σ beobachtbar = Φ

# (2) Konfigurationsangriff: Aktionen bijektiv?
#     "gruppierung behaupten" (Σ) ↔ "knoten anlegen" (Φ)
assert bijection(actions(Σ), actions(Φ))   # bricht ⇒ Σ führt nichts Neues ein

# (3) EINBETTUNGSANGRIFF (entscheidend, F3):
#     Host, der beim Einpacken implizit eine Wurzel setzt (wie jeder
#     AST-Interpreter), macht "Merge" plötzlich definiert. Die Eigenschaft
#     existiert nur unter einer Verdrahtungsannahme — ist also Verdrahtung,
#     nicht Substrat.
def wrap_with_root(s): return Node(ROOT, [s])   # unbehauptete Gruppierung
assert merge(wrap_with_root(s1), wrap_with_root(s2)) is not None  # Claim bricht
```

Der Einbettungsangriff (3) ist der Träger: die vermeintlich konstitutive
Eigenschaft lebt in der **Verdrahtung** (Host verweigert implizite Wurzel),
nicht im Substrat. Eine Verdrahtungsannahme reduziert auf „Schnittstellen-
Restriktion" — derselbe Kollaps wie Familie C.

## Meta-Beobachtung (bescheiden)

Im durchsuchbaren Raum reduziert jede konstruierbare Prämisse auf eine
wiedererkennbare Kategorie. Struktureller Grund: ein Substrat, dessen Verhalten
vollständig durch seine Regeln bestimmt ist, **ist** eine Instanz der durch
diese Regeln definierten Kategorie. Entkommt man den Regeln Richtung
Kontext/Einbettung, reduziert man auf „I/O-Effekt"/„Oracle" — die
physikalische Falle, die Familie D ausdrücklich ausschließt.

Ein Survivor müsste also weder regelbestimmt (sonst kategorisierbar) noch
kontextbestimmt (sonst I/O) sein. Das ist nahezu ein Widerspruch. **Keine
Unmöglichkeits-Behauptung** — nur: im durchsuchbaren Raum kein Survivor, und
ein benennbarer Grund für die Seltenheit.

## Ehrlichkeits-Grenze (was NICHT behauptet wird)

- Nicht behauptet: „generative Zwänge sind unmöglich." Nur: diese vier Familien
  bestehen F1+F2+F3 nicht, und der benannte strukturelle Grund macht Survivors
  selten.
- Nicht behauptet: Bewusstsein, Alterität, ontologischer Vorrang irgendeiner
  Familie. Die Claim ist technisch: Prämisse → erzwungener Zug, der in X fehlt.
- Nicht behauptet: Familie A sei „fast durchgekommen". Sie fällt sauber in F2.
- Das runnable Artefakt (SCHRITT 5) ist eine **Falsifikations-Demo**, kein
  Beweis für eine konstitutive Eigenschaft. Es macht den Bruch sichtbar.

## GLOSSAR

- **Substrat** [VERBINDLICH] — berechenbares System mit festgelegtem
  Übergang und Beobachtungsschnittstelle. Darf beweisführend stehen.
- **konstitutive Eigenschaft** [VERBINDLICH] — Eigenschaft, deren Entfernen
  das System in eine *andere* Kategorie überführt (nicht: eine, die es hat).
- **Kategorie X** [VERBINDLICH] — Benennung, die ein Ingenieur beim Ansehen
  des fertigen Artefakts nennt; weder die gröbste rechtfertigbare noch eine,
  die den Zug schon enthält.
- **Zug** [VERBINDLICH] — einzelnes konstruktives Element des Designs.
- **Dekoration** [VERBINDLICH] — Mechanismus, der ohne die Prämisse identisch
  wäre; der Feind (nicht: Reduzierbarkeit).
- **Prämisse** [VERBINDLICH] — commitment aus SCHRITT 1, das den Zug
  erzwingen soll; wird vor dem Artefakt festgehalten.
- **generativer Zwang** [EVOKATIV] — Prosa-Rahmen des Prompts; in der
  Beweisführung ersetzt durch die Kette „Prämisse → Zug". Nie beweisführend.
- **Substrat (philosophisch)** [EVOKATIV] — Konnotation; nicht technisch
  definiert, darf nie eine Claim tragen.
