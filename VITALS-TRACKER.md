# Knox / Sevier vitals tracker (Blake generation backward)

Status key: `OPEN` | `ORDERED` | `FOUND` | `NEGATIVE`

| ID | Event | Who | Where to look | Status | Notes |
|----|-------|-----|---------------|--------|-------|
| V1 | Birth | Blake Alan Reagan, 25 Jan 1982 | Knox Co. vital records; TN birth index post-1908; delayed birth if any | **OPEN** | Family date; confirm with cert or hospital record |
| V2 | Birth | Clint Tyler Reagan, 15 May 1985 | Knox Co. (place of birth in obit) | **FOUND** | Obit + autopsy; cert still optional |
| V3 | Marriage | Alan K. Reagan + Debra Kay Seagle | Fox, *Official Marriage Records*, **v. 3 (1945–1971)** or **v. 4 (1972–1981)**; McClung 976.87 SEVIER | **OPEN** | Couple + children COMPILED on [Smokykin F59812](https://www.smokykin.com/tng/familygroup.php?familyID=F59812&tree=Smokykin); date still missing |
| V4 | Marriage / divorce | Alan + **Lisa** (prior) | Same Fox volumes groom index **REAGAN**; Knox Co. if they married in Knox | **OPEN** | Family lead only |
| V5 | Birth | Debra Kay Seagle | TN birth index 1930s; SS-5 if obtainable | **OPEN** | Parents Charles/Sylvia dates known |
| V6 | Birth | Alan K. Reagan | TN birth index ~1955–1965 (estimate from Blake 1982) | **OPEN** | No public date in Smokykin |
| V7 | Death | (verify) Ollie C. Reagan | TN death cert **#22960**, 1983 | **FOUND** | Index + Atchley |
| V8 | Marriage | Lloyd Seagle + Rosetta Brown | Fox or Atchley note **m. 8 Nov 1919** | **FOUND** | Obit abstract |
| V9 | Marriage | Otha McCarter + Zelma Shelton | Sevier index **18 Oct 1925** | **FOUND** | Smokykin F14028 |

## McClung Collection (in person or lookup service)

| Call number | Coverage |
|-------------|----------|
| 976.87 SEVIER v. 3 | Marriages **1945–1971** ← **start here for Alan/Debra** |
| 976.87 SEVIER v. 4 | Marriages **1972–1981** |
| 976.87 SEVIER v. 5 | Jan.–Aug. **1987** |

Knox County Library — [McClung Collection](https://www.knoxlib.org/locations/mcclung-collection)

## Ancestry collections (at home)

- *Tennessee, U.S., Birth Records, 1908–2009*
- *Tennessee, U.S., Marriage Records, 1780–2002*
- *Tennessee, U.S., Divorce Records* (if available for your subscription tier)

## When you find a record

1. Update `scripts/build_gedcom.py` (dates/places).
2. Run `python3 scripts/build_gedcom.py`.
3. Re-import or manually edit Ancestry (re-import only on a scratch tree).
4. Note **FOUND** in this table with citation.