# process/ — how this repository came about

**The documents in this folder are in German, and they stay that way.**

Everything else in KARENZ is published in English. This folder is the exception,
and the exception is the point: these are primary records, reproduced unaltered.
A translated document is not an unaltered document, and half of what is here was
written by a different author — a second model working the same task. Translating
someone else's report and still presenting it as their wording would be a second
inaccuracy on top of the first.

What is here is not documentation of the artifact. It is evidence about how the
artifact was selected.

---

## What each file is

| File | What it is | Written by |
|---|---|---|
| [`ENTWICKLUNGSPROMPT.md`](ENTWICKLUNGSPROMPT.md) | The task statement. One text, given to two models that stayed isolated from each other until both were finished. It defines the three filters F1 (generation test), F2 (anti-gaming mirror) and F3 (falsifiers fixed before building), and it expressly permits a negative result as a full result. | Jonas Landeck |
| [`thread-b-vergleich/`](thread-b-vergleich/) | The other thread's complete work, plus the two cross-reviews the threads wrote about each other. Its own [`README.md`](thread-b-vergleich/README.md) maps the historically inconsistent filenames to their subjects and authors. | GLM 5.1 and Claude Opus 5 |

The two threads reached opposite conclusions: GLM 5.1 found that no family of
premises passes all three filters, this thread found one survivor. **Why the
surviving thread became canonical is argued in the [root README](../README.md),
with two checkable reasons rather than a preference.** That argument is not
repeated here.

---

## What "unaltered" means here, concretely

`thread-b-vergleich/README.md` states the guarantee in German. Translated:

> The reviews are as of 2026-08-09 and are **not** brought up to date. The
> shortfall "no runnable artifact", which GLM notes about the Opus thread, has
> since been remedied (`karenz.py`); the sentence nevertheless stands exactly as
> it was written.

So the reviews contain claims that were true when written and are not true now.
That is deliberate. A review corrected after the fact is no longer evidence of
what was seen at the time — it becomes a second opinion wearing the first one's
date.

For the same reason the reviews name working directories (`../OPUSab/`, `OPUS/`)
that are not part of this repository. They were folders on the machine where the
work happened. What they refer to is what now sits in the repository root.

**One change of form, none of wording (2026-10-08).** `ENTWICKLUNGSPROMPT.md` was an
editor export: headings, bold markers and indentation had been written out as escape
sequences, so GitHub showed the task statement as one unformatted block. Those escapes
were removed — 33 escaped characters and 26 encoded spaces — and nothing else. The
commit's word diff shows only those tokens. An English translation of its filter
section is in [`../FILTERS.md`](../FILTERS.md); the German text here stays
authoritative.

---

## Two things worth knowing before reading

**The archived page runs.** `thread-b-vergleich/glm-5.1/index.html` opens in a
browser and executes 1000 random traces live. It is archived, not maintained.
Its own limitation — that both sides of its comparison run over one shared
implementation, so the check cannot come out red — is stated in the [root
README](../README.md) and, more to the point, in the page's own source comment.

**Quotations from this folder are translated elsewhere.** Where the root README
or `CONCEPT.md` quotes one of these documents, the quotation is given in English.
The original wording is here.

---

*This file was added when the repository was prepared for publication. It
explains the folder; it is not itself part of the evidence.*
