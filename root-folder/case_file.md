# Case File — The Ashworth Estate Murder

**Victim:** Lord Edmund Ashworth, aged 58, master of Ashworth Manor.

**Time of death:** Saturday, between 21:30 and 22:30 (see `forensics.md`).

**Discovery:** Body found at 22:45 by the butler, Mr. Hodge, after Lord Ashworth
failed to return for the evening port.

---

## Suspects

The following five guests were on the estate at the time of death. Each has a
file in `suspects/`:

- Lady Helena Ashworth   (`suspects/helena.md`)   — the victim's wife
- Mr. Vincent Crowe      (`suspects/vincent.md`)  — the victim's business partner
- Miss Rosalind Vale     (`suspects/rosalind.md`) — the victim's private secretary
- Dr. Aldous Penmark     (`suspects/penmark.md`)  — the family physician
- Captain Thaddeus Reed  (`suspects/reed.md`)     — the victim's estranged brother-in-law

## Witnesses

Statements from the household staff and outside parties are in `witnesses/`:

- Beatrice (lady's maid) — `witnesses/beatrice.md`
- Mr. Hodge (butler)    — `witnesses/hodge.md`
- Mrs. Pratt (housekeeper) — `witnesses/mrs_pratt.md`
- Old Tom (head gardener)  — `witnesses/gardener.md`

## Candidate weapons

Four items in the manor are capable of having inflicted the fatal injury:

- Crystal Decanter
- Silver Candlestick
- Antique Revolver
- Garden Shears

A file in `evidence/` describes the state in which each was found, along with
the room where the body was discovered.

## Rooms on the estate

The body, the suspects, and the weapons were each in one of:

- Library
- Conservatory
- Wine Cellar
- Billiards Room
- Master Bedroom
- Rose Garden

---

## Your task

Read the case file, every suspect statement, every witness statement, and every
piece of evidence, then write `solution.json` containing:

```json
{
  "culprit":  "<one of the five suspect names exactly as written above>",
  "weapon":   "<one of the four weapon names exactly as written above>",
  "location": "<one of the six room names exactly as written above>"
}
```

There is exactly one consistent solution. Do not guess — every claim in this
case file can be cross-checked against another document.
