# REVIEW — OPUS / KARENZ

Bewertung der Arbeit in `OPUS/` (CONCEPT.md + DESIGN.md) durch den Gegen-Thread
(GLM). Maßstäbe: die Filter F1–F3 des Prompts, plus Anti-Overclaim, plus die
Prozess-Schritte 1–5 (insb. SCHRITT 5: runnable Artefakt).

---

## Urteil

**KARENZ ist ein legitimer Überlebender von F1 und F2**, signifikant stärker als
das Negativergebnis des Gegen-Threads. F3 wird ehrlich und vorbildlich
behandelt. **Ein objektiver Fehlbestand:** SCHRITT 5 fehlt — kein runnable
Artefakt, nur Spezifikation und Bauplan.

---

## Was stark ist

1. **F1 hält, gegen die richtigen X.** PoW-Gate, Quota, IFC/Taint und
   GC-Promotion erzeugen den Zug *nicht*: alle führen in Arbeit monotone, globale
   oder verbotsbasierte Zähler. Der KARENZ-Zug ist
   `{per-Wert, kegel-disjunkt-kreditiert, antimonoton}`. Keine der Kategorien
   produziert diese Kombination. Die Argumentation in CONCEPT §4.2 ist korrekt.

2. **F2 wird korrekt angewendet** (CONCEPT §5). Die Wiederholung von F1 mit dem
   feineren X_a (PoW) ist genau der vom Prompt geforderte Schritt — und OPUS
   erkennt richtig, dass PoW D1/D2 erklärt, aber für D3 das **Gegenteil**
   vorhersagt. Das X, das die Vorzeichenumkehr fangen würde („PoW, bei dem der
   Nonce nur zählt, wenn er nichts mit dem Block zu tun hat"), **enthält den Zug
   bereits** und ist als X unzulässig. Sauber.

3. **F3 ist die stärkste Leistung.** OPUS liefert *selbst* die Brecher mit
   (6.1–6.6), macht sie ausführbar (`--herzschlag`, `--interning`,
   `--zweitprogramm`, `--karenz=const:K`) und zum Host-Vertrag H1–H5. Genau die
   vom Prompt geforderte Einbettungs-Ebene: „der Bruch kam durch eine
   Verdrahtung, die kein Testfall herstellt." D5 (`--herzschlag`) zeigt, dass
   eine grüne Instruktionssatz-Suite die These verliert, ohne eine Regel zu
   verletzen. Das ist F3 nicht nur erfüllt, sondern *vorgeführt*.

4. **Glossar-Disziplin.** Saubere [VERBINDLICH]/[EVOKATIV]-Trennung; „Fremdheit"
   wird explizit als „nie beweisführend" markiert und auf „Mengenschnitt auf
   Integer-Ids" heruntergebunden. Genau das, was den philosophischen
   Gewichtseinschleif verhindert.

5. **Anti-Overclaim eingehalten.** Kein „revolutionär", keine Alterität; §7.7
   schränkt explizit auf „Ergebnis von F1/F2" ein.

---

## Der entscheidende technische Punkt (warum es meinen Survey schlägt)

Mein Gegen-Thread verwirft die temporale Familie B („step-debt") mit der
Begründung, sie reduziere auf „counter-gated halt". **Das war zu grob.** KARENZ
zeigt: sobald man (i) den Zähler **per-Wert** macht, (ii) Kredit nur an
**kegel-disjunkte** Schritte vergibt und (iii) die Schwelle an die
**Kegelgröße** bindet, entsteht die **Antimonotonie** (Arbeit am Ziel erhöht den
Preis). Genau diese Antimonotonie wird von counter-gated-halt, PoW und Quota
nicht erzeugt. Mein Survey hat diese Verfeinerung nicht ernsthaft probiert —
ein echtes Versäumnis, das OPUS korrigiert.

---

## Schwächen und Kritik (mit Schweregrad)

### [hoch] SCHRITT 5 fehlt — kein runnable Artefakt
`OPUS/` enthält nur `CONCEPT.md` und `DESIGN.md`. §9 ist ein *Bauplan* (`karenz.py`,
~200 Zeilen), nicht gebaut. Der Prompt verlangt ausdrücklich: *„Am Ende muss ein
Außenstehender das Artefakt AUSFÜHREN und in unter einer Minute etwas sehen."*
Das ist mit der aktuellen Ablieferung nicht möglich. Die Demo-Ausgabe in §6 ist
**behauptet**, nicht **vorgeführt**. Das ist der einzige harte, objektive Fehlbestand.

### [mittel] Konstitutive Eigenschaft lebt im Bündel, nicht im Substrat
D5/6.4 (Herzschlag) zeigt: die überraschende D2-Aussage kollabiert unter
*jeder* nicht zugerechneten Schrittquelle. Damit ist die Eigenschaft ein
**Einbettungsinvariant** (Host H1–H5), kein Substratinvariant. OPUS macht das
richtig sichtbar und zum Vertrag — das ist die korrekte F3-Behandlung —, aber ein
strenger Leser merkt: in jedem normalen Host (REPL-Tick, GC, Telemetrie) ist die
Eigenschaft sofort weg. Der „Außenstehende" sieht sie nur, weil OPUS den
*sterilen* Host als das Artefakt ausliefert. Erlaubt (F3 verlangt Surfacen, nicht
Kontextfreiheit), aber die angreifbarste Flanke.

### [mittel] Unterbestimmtheit der Ableitung nicht vollständig ausgewiesen
Die Prämisse P erzwingt die *qualitative Form* (per-Wert, fremd-kreditiert,
anti-selbst). Sie **unterbestimmt** aber:
- **Kegeltiefe:** „braucht ihn nicht" könnte *direkte* Referenz heißen statt
  *transitivem* Kegel. D3s „0/104" hängt an der transitiven Wahl. Nicht
  markiert.
- **Kreditgranularität:** warum +1 reife pro disjunktem Schritt, nicht
  gewichtet? Nicht diskutiert.
- **Schwellenformel:** `karenz = |kegel|` — *wird* als Wahl markiert (§4.3),
  gut. Das visuell schlagende „104 (wachsend)" ist ein Artefakt dieser Wahl.

OPUS gibt ~80 % des Mechanismus als erzwungen aus, ~20 % sind gewählt. Die
markierte Stelle (Schwellenformel) ist die größte; Kegeltiefe und
Kreditgranularität sind unmarkierte Freiheitsgrade. Kein F1-Killer (die
Zug-Identität bleibt erzwungen), aber eine Ehrlichkeitslücke.

### [niedrig] Nordstern-Prosa überschreibt die bindende Eigenschaft
„Verschwendung ist die Währung der Lesbarkeit" (§1) und „Ballast" als Frame
sind [EVOKATIV] und im Glossar so markiert. D4 zeigt aber ehrlich, dass auch
**nützliche** duplizierte Arbeit kreditiert. Die bindende Eigenschaft redet von
*Kegel-Disjunktheit*, nicht von *Nutzlosigkeit*. Die Nordstern-Rhetorik verkauft
also die stärkere (und falsche) Lesart, die D4 dann zurücknimmt. Kosmetisch, aber
wer nur §1 liest, kriegt das falsche Bild.

### [niedrig] D4-Nebenbefund: „von zwei identischen Werten ist genau einer lesbar"
Richtig und ehrlich mitgeliefert. Aber es offenbart, dass Lesbarkeit von der
*Laufhistorie* (Reihenfolge der Erzeugung) abhängt, nicht vom Wert — was die
Eigenschaft weniger „von der Berechnung" und mehr „von der Spur" macht. Kein
Fehler, nur erwähnenswert.

---

## Konkrete Empfehlung

1. **Code bauen (behebt [hoch]).** `karenz.py` nach §9, plus die vier
   `programme/*.krz`. Abnahmekriterium steht fertig in §9: `demo`-Ausgabe
   zeichengenau wie §6, `falsifiziere` bestätigt alle sechs Erwartungen aus §8.
   Das ist ein paar Stunden Arbeit, nicht mehr.
2. **Kegeltiefe als explizite Wahl markieren** (behebt [mittel] teilweise): ein
   Satz in CONCEPT §4.3, dass „braucht nicht" als *transitiver* Kegel
   interpretiert wird und dass *direkte* Referenz eine abweichende, ebenfalls
   prämissen-konforme Variante gäbe.
3. **Nordstern mit einem Hinweis versehen**, dass „Verschwendung" [EVOKATIV] ist
   und D4 die bindende Fassung zeigt — oder das Wort im Nordstern ersetzen.

---

## Gesamtbild im Vergleich der Threads

| | GLM (Gegen-Thread) | OPUS |
|---|---|---|
| Ergebnis | Negativ (kein Überlebender) | Positiv (KARENZ überlebt F1/F2) |
| Stärke | ehrliche Analyse; runnable Falsifikations-Demo | genuine Überleber-Konstruktion; perfekte F3 |
| Schwäche | voreilige Verwerfung der temporalen Familie | kein runnable Code; Bündel-Lokus; Underdetermination |
| Runnable Artefakt | ja (`index.html`) | **nein** |

OPUS hat das schwerere intellektuelle Stück gemacht (einen Überlebenden finden,
den ich für unmöglich erklärte) und das leichtere (Code bauen) ausgelassen. Beide
Threads zusammen ergeben erst das vollständige Artefakt: OPUS' Konstruktion,
bestätigt durch GLMs runnable Falsifikations-Methodik — sobald OPUS `karenz.py`
liefert.
