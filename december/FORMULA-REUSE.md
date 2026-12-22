# When one joined form appears inside another construction

**22 December 2026 · Exploratory transcription count** · [Earlier Bread and Joining notes](FOLLOWUPS.md#could-a-word-be-a-formula) · [Code](formula_reuse.py) · [Complete results](formula_reuse.txt)

Bread noted that `ol` could be both a result and a part. The earlier notes count forms and compare their order on individual pages. Here we ask a different question across the manuscript. **How many distinct results appear as a whole input in another matching passage?**

## Follow the spelling

Read each row from left to right to trace the spelling. The first passage can be later in the book. The arrows indicate reuse, without assuming which passage the writer composed first.

| Result passage | Form reused | Passage containing it as an input | Reading with clear spaces | Order in file |
|---|---|---|---|---|
| f111v.18 · `o l r ol` | `ol` → | f80v.40 · `ol chedy qotal olchedy` | IT and ZL | Backward |
| f111v.18 · `o l r ol` | `ol` → | f81v.2 · `ol kain olkain` | IT and ZL | Backward |
| f111v.18 · `o l r ol` | `ol` → | f79r.37 · `ol sheey olsheey` | IT only | Backward |
| f89r2.28 · `o r ain or` | `or` → | f101v.19 · `chor or choror` | IT only | Forward |

Only the first row fits the original four-word pattern at both ends. The next three allow the joined form to follow the parts directly. The final row is the one instance where the reused form occupies the **second** input slot. ZL has `o,r,ain.ar` at its source, so the disagreement involves both spacing and the final spelling.

## Count results and links separately

In `A B X AB`, the final word must equal the literal concatenation of the first two. `X` can be any single readable word. A link requires this result to equal all of A or all of B at a different position. A substring, an appearance as X, or ordinary use elsewhere does not count. A result used in three passages counts once in the fraction and three times in the link column.

| Allowed pattern at both ends | Reading | Eligible windows | Distinct results reused / found | Links | Forward links |
|---|---|---:|---:|---:|---:|
| Four words only | IT | 20,393 | 1 / 5 | 1 | 0 |
| Four words only | ZL | 15,072 | 1 / 4 | 1 | 0 |
| Three or four words | IT | 24,781 + 20,393 | 2 / 8 | 4 | 1 |
| Three or four words | ZL | 20,022 + 15,072 | 1 / 6 | 2 | 0 |

The three-word pattern is `A B AB`. On its own it contributed no result that became another input. None of the links continues to a third construction. We also searched separately for the proposed three-piece form `A B C ABC`. Neither reading yielded an exact match.

## How much depends on spacing?

- **Treat uncertain commas as spaces.** ZL then includes `ol,sheey.olsheey` on f79r.37. Its four-word count becomes 1 of 6 results reused. The broader count becomes 1 of 10 with three links. IT stays unchanged.
- **Require both input strings to be longer than one transcription letter in every construction.** No links survive in either reading. A transcription letter need not correspond to a single physical sign.
- **Check ordinary frequency.** In the strict sample `ol` occurs 521 times in IT and 525 in ZL. A common short form has many chances to recur. This count does not estimate how surprising the overlap is under a model of ordinary spelling.

IT and ZL describe one manuscript. The question was prompted by the `ol` example itself. Finding that example again confirms the count, not an independent prediction. Nothing here establishes a recipe, an instruction, or the meaning of a sign.

## Reproduce the scan

Use Python 3.10 or later with the standard library. Obtain [Takahashi IT2a](https://www.voynich.nu/data/IT2a-n.txt) and [Zandbergen–Landini ZL3b](https://www.voynich.nu/data/ZL3b-n.txt). Save the original bytes. The script checks both SHA-256 values against the versions used here, recorded as `it` and `zl` under Palimpsest in the [source inventory](inventory.tsv). A changed source or line ending will stop the run. Raw transcriptions remain outside this archive.

From the December directory run

```sh
python formula_reuse.py IT2a-n.txt ZL3b-n.txt
```

Compare stdout with [the saved output](formula_reuse.txt). The script first checks constructed examples for boundary handling, both input positions and false matches. It scans numbered paragraph records with a P locus code. It strips inline comments, splits at paragraph markers, gaps and drawing breaks, and keeps only windows of dot-separated lowercase ASCII words within a single record. Commas break windows in the primary count. Uncertain or marked words invalidate any window containing them. File order describes the transcriptions, not historical composition or intended reading order.
