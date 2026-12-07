# Import `gedcom/blake-reagan-confirmed.ged` into Ancestry

## Before you upload

1. **Regenerate** after any research update:
   ```bash
   python3 scripts/build_gedcom.py
   ```
2. **Privacy:** Use a **private, unlisted** tree first ([Ancestry upload help](https://help.ancestry.com/hc/en-us/articles/53933352542867)).
3. **Living people:** The GEDCOM sets `RESN privacy` on Blake, Alan, Debra, and the placeholder Lisa. After import, open each profile → Quick Edit → set **Living** explicitly (Ancestry may ignore `RESN`).

## Upload steps

1. Ancestry → **Trees** → **Create & manage trees** → **Upload a GEDCOM**.
2. Choose `blake-reagan-confirmed.ged`.
3. Tree name suggestion: **Blake Reagan — Confirmed (import)**.
4. **Uncheck** “Make my family tree public” for the first pass.
5. After import, open **Tree settings** → confirm living/deceased on each person born after 1926 without a death date.

## Merge strategy

| Step | Action |
|------|--------|
| 1 | Import this GEDCOM as a **new** tree (do not merge with a messy old tree yet). |
| 2 | Run **Ancestry hints** on Richard Reagan (1794), Josiah, John, Albert, Ollie, Lloyd Seagle, Otha McCarter. |
| 3 | Attach **census images** and pension **R8557** to Maj. Richard Ragan. |
| 4 | Export a backup GEDCOM from Ancestry after sources are attached. |
| 5 | Optionally merge into a master tree once vitals for Alan/Debra/Blake are verified. |

## Custom tags in this file

| Tag | Meaning |
|-----|---------|
| `_EVID` | `RECORD`, `COMPILED`, `FAMILY`, or `LEAD` — same as `BLAKE-REAGAN-GENEALOGY.md` |
| `REFN` | Short source label to match the source log |
| `RESN privacy` | Hint for living individuals |

## What is NOT in the GEDCOM

- Full source citations (attach on Ancestry after import).
- Siblings of Debra (Misty, Chuck) — add when you want a fuller tree.
- Alan + Lisa marriage event — add manually when found in Fox vol. 3–5 or Knox index.
- DNA links — upload raw data separately.

## Next files to use with the tree

- [ANCESTRY-CLICK-GUIDE.md](./ANCESTRY-CLICK-GUIDE.md) — collection searches
- [VITALS-TRACKER.md](./VITALS-TRACKER.md) — Knox/Sevier birth and marriage targets
- [VIRGINIA-REAGAN-LINE.md](./VIRGINIA-REAGAN-LINE.md) — pre-1794 deeds and pension depth