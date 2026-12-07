# Knox / Sevier vitals tracker (Blake generation backward)

Status key: `OPEN` | `ORDERED` | `FOUND` | `NEGATIVE`

| ID | Event | Who | Where to look | Status | Notes |
|----|-------|-----|---------------|--------|-------|
| V1 | Birth | Blake Alan Reagan, 25 Jan 1982 | Knox Co. vital records; TN birth index post-1908; delayed birth if any | **PARTIAL** | DOB on 2022 loan application in Drive `Docs.pdf`; state birth cert still **OPEN** |
| V2 | Birth | Clint Tyler Reagan, 15 May 1985 | Knox Co. (place of birth in obit) | **FOUND** | Obit + autopsy; TN birth index lists parents **ALAN K REAGAN** + **DEBRA K SEAGLE** ([sortedbyname.com](https://sortedbyname.com/letter_r/reagan/index_3.html) excerpt — do not republish SSN) |
| V3 | Marriage | Alan K. Reagan + Debra Kay Seagle | **Dec 1980, Sevier Co. (FAMILY)** → Fox **v. 4** groom **REAGAN, ALAN**; Ancestry TN marriages / S58 | **PARTIAL** | Open-web **NEGATIVE** for license line; **COMPILED** ~1979–80 from [Debra Reagan Open to Hope bio](https://www.opentohope.com/author/dreagan/) (“33 years” c. 2012); see [MARRIAGE-EVIDENCE.md](./MARRIAGE-EVIDENCE.md); day + file # **OPEN** |
| V4 | Marriage / divorce | Alan + **Lisa** (prior) | Same Fox volumes groom index **REAGAN**; Knox Co. if they married in Knox | **OPEN** | Family lead only |
| V5 | Birth | Debra Kay Seagle, **6 Aug 1956** | TN birth index; confirm county/hospital | **PARTIAL** | Date **FAMILY** (Blake); parents Charles/Sylvia |
| V6 | Birth | Alan K. Reagan, **21 Jul 1952** | TN birth index 1952; confirm county | **PARTIAL** | DOB **FAMILY**; Seymour **1983** **RECORD** — [Ollie obit](./OLLIE-OBIT-EXCERPT.md); brother Danny Craig |
| V7 | Death | (verify) Ollie C. Reagan | TN death cert **#22960**, 1983 | **FOUND** | Index + Atchley |
| V8 | Marriage | Lloyd Seagle + Rosetta Brown | Fox or Atchley note **m. 8 Nov 1919** | **FOUND** | Obit abstract |
| V9 | Marriage | Otha McCarter + Zelma Shelton | Sevier index **18 Oct 1925** | **FOUND** | Smokykin F14028 |

## McClung Collection (in person or lookup service)

| Call number | Coverage |
|-------------|----------|
| 976.87 SEVIER v. 3 | Marriages **1945–1971** |
| 976.87 SEVIER v. 4 | Marriages **1972–1981** ← **Dec 1980 Alan/Debra** |
| 976.87 SEVIER v. 5 | **1982–Aug. 1987** (Smokykin [S35](https://www.smokykin.com/tng/showsource.php?sourceID=S35&tree=Smokykin); ISBN 1-890150-00-7) |

**McClung vs. published Fox:** Library call number for vol. 5 is often **Jan.–Aug. 1987** only; the Society’s **1982–1987** volume may include Alan+Debra if married in that span — check groom index **REAGAN, ALAN** in both.

**Coverage gap (if vol. 5 is 1987-only at McClung):** Published Fox stops at **1981** until **Jan 1987** (v. 5). Marriages **1982–1986** need Sevier clerk microfilm ([TSLA reel #21+](https://sos.tn.gov/tsla/pages/genealogical-fact-sheets-about-sevier-county)) or Ancestry **Tennessee marriage certificates** (S58-style extracts).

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