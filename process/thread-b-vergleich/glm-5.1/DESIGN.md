# DESIGN.md — Familie A (asserted grouping) als committed Kandidat

> Dies ist KEIN Sieger. Familie A fällt in F2. Dieses Dokument führt den
> Kandidaten durch die Schritt-4-Struktur **mit ausgewiesenem Bruch**, damit
> die runnable Demo (SCHRITT 5) genau diesen Bruch vorführt. Ehrlichkeit vor
> Sieger-Inszenierung.

## Nordstern und Zweck (für die Demo)

Der Ausführende startet das Artefakt und sieht in unter einer Minute:
1. ein Substrat Σ, das eine Gruppierung verweigert („kein freier Merge") —
   das sieht aus wie eine konstitutive Eigenschaft;
2. daneben ein trivialer Wald Φ, der **dasselbe** Verhalten zeigt;
3. 1000 zufällige Traces — Σ und Φ bleiben beobachtbar identisch;
4. ein Einbettungs-Knopf: der Host fügt eine implizite Wurzel ein → der
   „konstitutive" Verzug bricht sofort.

Die Überraschung, die offenbart wird: **die vermeintlich konstitutive
Eigenschaft ist eine Verdrahtungsannahme, kein Substrat-Zwang.** Das ist die
ehrliche Offenbarung — sie zeigt die Grenze, an der Dekoration von Zwang
unterschieden wird.

## Konstitutive Eigenschaft (ein Satz, beantragt)

> „Nur explizit behauptete Gruppierungen existieren; jede Verbindung ist ein
> primitives Ereignis, und es gibt keine freie Verknüpfungsoperation."

**Status:** beantragt, in F2 widerlegt.

## F1 — Der Erzeugungs-Test

**X (vom Ingenieur beim Ansehen genannt), 2–3 Stück:**
- X₁ = geordnetes Event-Log
- X₂ = AST / Parse-Baum
- X₃ = freie Magme

**Gedankenexperiment je X** (Ingenieur bekommt NUR X):

- **X₁ (Event-Log):** Baut Append-Sequenz; Merge = Concat (definiert, frei,
  assoziativ). Baut er Σ („kein freier Merge")? **Nein.**
  Fehlender Zug: *Merge ohne neues Primitiv undefiniert.*
- **X₂ (AST):** Baut Bäume; Merge = neue Wurzel (definiert). Baut er Σ? **Nein**
  (oberflächlich).
  Fehlender Zug: *Verbindung nur als externes primitives Ereignis.*
- **X₃ (freie Magme):** Baut totalen Operator. Baut er Σ? **Nein.**
  Fehlender Zug: *Operation nicht frei verfügbar.*

**Ableitungskette (Prämisse → Zug):**
```
Prämisse: nur explizit behauptete Gruppierungen existieren
   → erzwingt Zug: kein freier Operator; jedes Paar primitives Ereignis
   → Zug fehlt in X₁ (Concat frei), X₃ (Operator frei)
```
Pfeil 1 hält (Prämisse verlangt „nichts außer Behauptetem", schließt freien
Operator aus). Pfeil 2 hält gegen X₁, X₃.

→ F1 gegen **grobe** X: überlebt.

## F2 — Der Anti-Gaming-Spiegel

Sagt eine Reduktion X das **überraschende** Verhalten („kein freier Merge;
Gruppierung konstitutiv") voraus?

Feineres, erkennbar-näheres X = **Φ = „manuell aufgebaute binäre Bäume ohne
freie Operation"** (ein Wald aus Paaren). Φ fängt die Überraschung ein:
Bäume ohne freien Operator verhalten sich beim Merge exakt wie Σ.

**F1 mit Φ wiederholt:** Ein Ingenieur, der nur „baue einen Wald binärer
Bäume; Knoten nur durch explizites Anlegen" hört, baut Σ punktgenau
(„Knoten anlegen" ↔ „Gruppierung behaupten"; Merge in beiden nur via
primitives Ereignis). Beobachtbar identisch.

→ **F1 FÄLLT. Ergebnis: GESCHEITERT.** (Nicht „Warnung".)

Konsequenz: Der Zug „kein freier Merge" ist **kategorie-immanent in Φ**, kein
Prämissen-Surplus. Σ fügt gegenüber einem Wald aus Paaren nichts hinzu.

## F3 — Falsifizierer VOR dem Bauen

Drei Angriffe, der dritte auf die **Einbettung** (nicht das Programm):

1. **Programmangriff:** `trace(seq, Σ) == trace(seq, Φ)` für 1000 Zufallssequenzen.
2. **Konfigurationsangriff:** Bijektion der Aktionen („behaupten" ↔ „Knoten anlegen").
3. **Einbettungsangriff (entscheidend):** Host, der beim Einpacken eine
   implizite Wurzel setzt, macht „Merge" definiert → die Eigenschaft existiert
   nur unter einer **Verdrahtungsannahme**. Genau der vom Prompt geforderte
   Bruchpunkt: „der Bruch kam dort nicht durch eine Regelverletzung, sondern
   durch eine Verdrahtung, die kein Testfall herstellte."

Skizze siehe CONCEPT.md, SCHRITT 3.

## Mechanik als Skizze

```
Atom      ::= Bezeichner
Zustand   ::= Menge von (Atom ∪ Paar); Paar = (Zustand, Zustand) als behauptetes Ereignis
Aktionen  ::= assert(Atom) | group(x, y) → neues Paar (primitives Ereignis)
merge(s,t):: Σ: undefiniert ohne neue assert/group-Aktion
            Φ: undefiniert ohne neuen Knoten    ← beobachtbar identisch
gleich    ::= strukturelle Baum-Isomorphie (NICHT inhaltsbasiert)
```

Σ und Φ teilen dieselbe Übergangsfunktion; nur die Benennung differiert.

## Demo-Verhalten (SCHRITT 5, Spezifikation)

Vier Bedienelemente, reihum in <1 Minute:

1. **„Gruppe behaupten"** auf Σ → Paar erscheint; **„zwei Zustände mergen"**
   → Anzeige `⊥  (ohne neues Primitiv undefiniert)`.
2. **Tabwechsel zu Φ** → gleiche Aktionen, **gleiche** `⊥`-Antwort. Kein
   sichtbarer Unterschied.
3. **„1000 zufällige Traces"** → Zähler `Σ == Φ : 1000/1000`. Die
   Eigenschaft löst sich auf.
4. **„Host: implizite Wurzel einfügen"** → Merge wird `OK (definiert)`.
   Der vermeintliche Zwang war Verdrahtung.

Technik: ein HTML-File, null Installation, Browser öffnen, klicken.

## Ehrlichkeits-Grenze (was NICHT behauptet wird)

- Nicht behauptet: Familie A sei „fast durchgekommen." Sie fällt sauber in F2
  gegen Φ.
- Nicht behauptet: die Demo beweise eine konstitutive Eigenschaft. Sie
  beweist deren **Abwesenheit** — das ist das erlaubte Negativergebnis,
  runnable gemacht.
- Nicht behauptet: andere Register (B, C, D) seien vielversprechender. Sie
  fallen ebenfalls (CONCEPT.md, Tabelle).
- Die Demo ist eine **Falsifikations-Vorführung**, gebaut gemäß F3, incl.
  Einbettungsangriff. Ihr Wert ist die Sichtbarmachung der Filter-Grenze,
  nicht eine Sieger-Inszenierung.

## GLOSSAR (design-spezifisch)

- **Σ** [VERBINDLICH] — das Substrat mit *beantragter* konstitutiver Eigenschaft.
- **Φ** [VERBINDLICH] — der Wald aus Paaren; die Kategorie, auf die Σ reduziert.
- **Trace** [VERBINDLICH] — beobachtbare Folge von (Aktion, Antwort); das
  Äquivalenzmaß.
- **primitives Ereignis** [VERBINDLICH] — assert(Atom) oder group(x,y); der
  einzige Weg, neue Struktur zu erzeugen.
- **Verdrahtung** [VERBINDLICH] — Eigenschaft des Hosts/Einbettung, nicht des
  Übergangssystems. Träger des F3-Bruchs.
- **Wurzel (implizit)** [VERBINDLICH] — vom Host eingeführte, nicht behauptete
  Gruppierung; ihre Existenz bricht die Claim.
- **konstitutiv** [EVOKATIV] — nur in Anführungszeichen / als *beantragt*;
  beweisführend ersetzt durch „Prämisse → Zug → fehlt in Φ".
