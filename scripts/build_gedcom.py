#!/usr/bin/env python3
"""Build blake-reagan-confirmed.ged from structured research (2026-12-07)."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Literal

Evidence = Literal["RECORD", "COMPILED", "FAMILY", "LEAD"]

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "gedcom" / "blake-reagan-confirmed.ged"

_counter = 0


def _id(prefix: str) -> str:
    global _counter
    _counter += 1
    return f"@{prefix}{_counter}@"


@dataclass
class Person:
    gid: str
    name: str  # "Given / Surname"
    sex: Literal["M", "F", "U"] = "U"
    birth: str | None = None
    birth_place: str | None = None
    death: str | None = None
    death_place: str | None = None
    burial_place: str | None = None
    evidence: Evidence = "COMPILED"
    notes: list[str] = field(default_factory=list)
    sources: list[str] = field(default_factory=list)
    living_hint: bool = False


@dataclass
class Family:
    gid: str
    husb: str | None
    wife: str | None
    marriage: str | None = None
    marriage_place: str | None = None
    children: list[str] = field(default_factory=list)
    evidence: Evidence = "COMPILED"
    notes: list[str] = field(default_factory=list)


def esc(text: str) -> str:
    return text.replace("@", "@@").replace("\n", " ")


def line(level: int, tag: str, value: str = "", pointer: str = "") -> str:
    if pointer:
        return f"{level} {tag} {pointer}"
    if value:
        return f"{level} {tag} {esc(value)}"
    return f"{level} {tag}"


def build() -> str:
    people: dict[str, Person] = {}
    fams: dict[str, Family] = {}

    def person(
        prefix: str,
        name: str,
        sex: Literal["M", "F", "U"] = "U",
        **kwargs,
    ) -> str:
        gid = _id(prefix)
        people[gid] = Person(gid=gid, name=name, sex=sex, **kwargs)
        return gid

    def family(
        prefix: str,
        husb: str | None,
        wife: str | None,
        **kwargs,
    ) -> str:
        gid = _id(prefix)
        fams[gid] = Family(gid=gid, husb=husb, wife=wife, **kwargs)
        return gid

    # --- Generation 0–1 ---
    i_blake = person(
        "I",
        "Blake Alan / Reagan",
        "M",
        birth="25 JAN 1982",
        birth_place="Knoxville, Knox, Tennessee, USA",
        evidence="RECORD",
        notes=[
            "Attorney Knoxville; Seymour childhood per Drive Docs.pdf",
            "Grandson of Ollie Caswell Reagan per Atchley obit 9 Jul 1983 (Smokykin S76)",
        ],
        sources=["Uniform Residential Loan Application 2022 Drive Docs.pdf DOB", "Smokykin Ollie I114089"],
        living_hint=True,
    )
    i_clint = person(
        "I",
        "Clint Tyler / Reagan",
        "M",
        birth="15 MAY 1985",
        birth_place="Knoxville, Knox, Tennessee, USA",
        death="6 AUG 2005",
        death_place="Seymour, Sevier, Tennessee, USA",
        burial_place="Atchley's Seymour Memory Gardens, Sevier, Tennessee",
        evidence="RECORD",
        sources=[
            "Knoxville News-Sentinel 2005-08-06",
            "Autopsy A05-255",
            "TN birth index parents ALAN K REAGAN + DEBRA K SEAGLE",
        ],
    )
    i_alan = person(
        "I",
        "Alan Kent / Reagan",
        "M",
        birth="21 JUL 1952",
        birth_place="Tennessee, USA",
        evidence="FAMILY",
        notes=[
            "DOB 7/21/1952 per Blake; birth place/certificate OPEN",
            "Seymour 1983 per grandfather Ollie obit (Find a Grave 67722179 / Atchley Vol III)",
            "Prior marriage to Lisa (FAMILY) — verify Knox/Sevier marriage index",
            "Mark Living in Ancestry after import",
        ],
        living_hint=True,
    )
    i_debra = person(
        "I",
        "Debra Kay / Seagle",
        "F",
        birth="6 AUG 1956",
        birth_place="Tennessee, USA",
        evidence="FAMILY",
        notes=[
            "DOB 8/6/1956 per Blake; birth place/certificate OPEN",
            "Also Debra S. Reagan; mark Living after import",
            "Birth index for son Clint: mother DEBRA K SEAGLE (sortedbyname TN birth linkage)",
        ],
        living_hint=True,
    )
    i_lisa = person(
        "I",
        "Lisa / Unknown",
        "F",
        evidence="FAMILY",
        notes=["First name only from family; marriage to Alan Kent Reagan unverified"],
        living_hint=True,
    )
    i_danny = person(
        "I",
        "Danny Craig / Reagan",
        "M",
        evidence="RECORD",
        notes=["Survivor Ollie C. Reagan obit 9 Jul 1983 Seymour"],
        sources=["Atchley FH Vol III Smokykin S76"],
        living_hint=True,
    )

    f_parents = family(
        "F",
        i_alan,
        i_debra,
        marriage="DEC 1980",
        marriage_place="Sevier, Tennessee, USA",
        evidence="FAMILY",
        notes=[
            "December 1980, Sevier County per Blake (family); exact day and license file # OPEN",
            "COMPILED support: Debra Reagan Open to Hope bio (~33 years husband c. 2012 → ~1979–80)",
            "Verify in Fox Official Marriage Records vol. IV (S149 1972-1981), McClung 976.87 SEVIER V. 4",
        ],
        children=[i_blake, i_clint],
    )

    # --- Grandparents Reagan ---
    i_ollie = person(
        "I",
        "Ollie Caswell / Reagan",
        "M",
        birth="27 APR 1920",
        birth_place="Tennessee, USA",
        death="9 JUL 1983",
        death_place="Sevier, Tennessee, USA",
        burial_place="Dupont-Reagan Cemetery, Sevier, Tennessee",
        evidence="RECORD",
        sources=["TN death index 22960", "Atchley FH Vol III"],
    )
    i_billie = person(
        "I",
        "Billie Jean / Reagan",
        "F",
        birth="7 AUG 1933",
        death="30 JUL 2007",
        burial_place="Dupont-Reagan Cemetery, Sevier, Tennessee",
        evidence="RECORD",
    )
    i_charles = person(
        "I",
        "Charles Robert / Seagle",
        "M",
        birth="15 JUL 1931",
        birth_place="Sevier, Tennessee, USA",
        death="25 MAR 1991",
        burial_place="Mt. Zion Cemetery, Sevier, Tennessee",
        evidence="RECORD",
    )
    i_sylvia = person(
        "I",
        "Sylvia Lee / McCarter",
        "F",
        birth="27 DEC 1934",
        birth_place="Sevier, Tennessee, USA",
        death="7 AUG 1996",
        burial_place="Mt. Zion Cemetery, Sevier, Tennessee",
        evidence="RECORD",
    )

    f_alan_parents = family("F", i_ollie, i_billie, children=[i_alan, i_danny])
    i_misty = person(
        "I",
        "Misty / Seagle",
        "F",
        evidence="RECORD",
        sources=["Clint obit 2005 aunt Misty Seagle"],
        living_hint=True,
    )
    i_chuck = person(
        "I",
        'Charles Eric "Chuck" / Seagle',
        "M",
        evidence="RECORD",
        sources=["Clint obit; Smokykin F45767"],
        living_hint=True,
    )
    f_debra_parents = family(
        "F", i_charles, i_sylvia, children=[i_debra, i_misty, i_chuck]
    )

    # --- Great Reagan ---
    i_daniel_jr = person(
        "I",
        "Daniel / Reagan",
        "M",
        birth="7 NOV 1891",
        birth_place="Sevier, Tennessee, USA",
        death="12 MAR 1951",
        burial_place="Ellejoy Cemetery, Blount, Tennessee",
        evidence="RECORD",
    )
    i_lula = person(
        "I",
        "Lula / Rogers",
        "F",
        birth="18 NOV 1895",
        birth_place="Sevier, Tennessee, USA",
        death="25 APR 1946",
        burial_place="Ellejoy Cemetery, Blount, Tennessee",
        evidence="RECORD",
    )
    i_john_r = person(
        "I",
        "John / Reagan",
        "M",
        birth="MAY 1858",
        birth_place="Tennessee, USA",
        evidence="RECORD",
        notes=["1910 census Sevier Dist 10 — Daniel Jr. in household"],
    )
    i_narcis = person(
        "I",
        "Narcis Adeline / Wilkins",
        "F",
        birth="AUG 1866",
        birth_place="Georgia, USA",
        evidence="RECORD",
    )
    i_earl = person(
        "I",
        "Earl Franklin / Reagan",
        "M",
        birth="24 JUL 1906",
        birth_place="Tennessee, USA",
        death="29 JAN 1974",
        burial_place="Dupont-Reagan Cemetery, Sevier, Tennessee",
        evidence="RECORD",
    )
    i_eula = person(
        "I",
        "Eula Viola / Loposser",
        "F",
        birth="27 NOV 1909",
        death="27 AUG 1970",
        burial_place="Dupont-Reagan Cemetery, Sevier, Tennessee",
        evidence="RECORD",
    )
    i_albert = person(
        "I",
        "Albert / Reagan",
        "M",
        birth="4 SEP 1871",
        birth_place="Sevier, Tennessee, USA",
        death="8 JUL 1953",
        burial_place="Dupont-Reagan Cemetery, Sevier, Tennessee",
        evidence="RECORD",
    )
    i_leanner = person("I", "Leanner / Rogers", "F", evidence="COMPILED")

    f_ollie = family("F", i_daniel_jr, i_lula, children=[i_ollie])
    f_billie = family("F", i_earl, i_eula, children=[i_billie])
    f_john = family("F", i_john_r, i_narcis, children=[i_daniel_jr])
    f_earl = family("F", i_albert, i_leanner, children=[i_earl])

    i_josiah = person(
        "I",
        "Josiah / Reagan",
        "M",
        birth="7 NOV 1827",
        birth_place="Virginia, USA",
        death="7 OCT 1903",
        burial_place="Dupont-Reagan Cemetery, Sevier, Tennessee",
        evidence="RECORD",
    )
    i_mary_c = person(
        "I",
        "Mary Katheryn / Cagle",
        "F",
        birth="15 AUG 1834",
        birth_place="Sevier, Tennessee, USA",
        death="3 MAY 1922",
        burial_place="Dupont-Reagan Cemetery, Sevier, Tennessee",
        evidence="RECORD",
    )
    f_josiah_john = family("F", i_josiah, i_mary_c, children=[i_john_r, i_albert])

    i_richard = person(
        "I",
        "Richard / Reagan",
        "M",
        birth="11 JAN 1794",
        birth_place="Virginia, USA",
        death="8 MAR 1883",
        burial_place="Dupont-Reagan Cemetery, Sevier, Tennessee",
        evidence="RECORD",
        sources=["Gravestone", "VA marriage 1815 Rockingham"],
    )
    i_phoebe = person(
        "I",
        "Phoebe / Samples",
        "F",
        birth="15 MAY 1794",
        birth_place="Virginia, USA",
        death="ABT 1870",
        burial_place="Dupont-Reagan Cemetery, Sevier, Tennessee",
        evidence="RECORD",
    )
    f_richard = family(
        "F",
        i_richard,
        i_phoebe,
        marriage="4 OCT 1815",
        marriage_place="Rockingham, Virginia, USA",
        children=[i_josiah],
    )

    i_daniel1772 = person(
        "I",
        "Daniel / Ragan",
        "M",
        birth="1772",
        birth_place="Rockingham, Virginia, USA",
        evidence="RECORD",
        notes=["Affidavit in widow pension R8557, 29 Mar 1837"],
        sources=["revwarapps.org/r8557.pdf", "Wardell Rev War Pension Vol X"],
    )
    i_mary_vanpelt_r = person(
        "I",
        "Mary / Ragan",
        "F",
        birth="ABT 1789",
        evidence="COMPILED",
        notes=["m. Benjamin Van Pelt per Wardell abstract R8557"],
        sources=["Wardell Rev War Pension Vol X"],
    )
    i_maj_richard = person(
        "I",
        "Richard / Ragan",
        "M",
        birth="ABT 1745",
        birth_place="Fairfax, Virginia, USA",
        death="16 MAY 1827",
        death_place="Harrisonburg, Rockingham, Virginia, USA",
        evidence="RECORD",
        notes=["Militia captain; Rev War widow pension R8557"],
        sources=["revwarapps.org/r8557.pdf"],
    )
    i_cecelia = person(
        "I",
        "Cecelia / Creppy",
        "F",
        birth="1749",
        birth_place="County Cork, Ireland",
        death="1841",
        evidence="RECORD",
        sources=["Pension R8557"],
    )
    i_moses_s = person(
        "I",
        "Moses / Samples",
        "M",
        evidence="COMPILED",
        notes=["m. Mary Rutherford 30 OCT 1787"],
    )
    i_mary_r = person("I", "Mary / Rutherford", "F", evidence="COMPILED")

    f_maj_richard = family(
        "F",
        i_maj_richard,
        i_cecelia,
        marriage="ABT 1766",
        marriage_place="Augusta, Virginia, USA",
        children=[i_daniel1772, i_mary_vanpelt_r, i_richard],
    )
    f_samples = family("F", i_moses_s, i_mary_r, children=[i_phoebe])

    i_timothy = person(
        "I",
        "Timothy / Reagan",
        "M",
        birth="ABT 1714",
        death="1768",
        evidence="LEAD",
        notes=[
            "Compiled father of Maj. Richard Ragan — merge with Gatlinburg Timothy line not proved",
        ],
    )
    i_mary_n = person("I", "Mary / Nelson", "F", evidence="LEAD")

    f_timothy = family(
        "F",
        i_timothy,
        i_mary_n,
        marriage="ABT 1740",
        children=[i_maj_richard],
    )

    # --- Seagle / McCarter spine ---
    i_lloyd = person(
        "I",
        "Lloyd Manson / Seagle",
        "M",
        birth="3 MAR 1899",
        birth_place="North Carolina, USA",
        death="19 DEC 1980",
        burial_place="Headrick Cemetery, Sevier, Tennessee",
        evidence="RECORD",
    )
    i_rosetta = person(
        "I",
        "Rosetta / Brown",
        "F",
        birth="28 JUL 1903",
        birth_place="Tennessee, USA",
        death="2 OCT 1979",
        burial_place="Headrick Cemetery, Sevier, Tennessee",
        evidence="RECORD",
    )
    i_john_s = person(
        "I",
        "John Jackson / Seagle",
        "M",
        birth="24 SEP 1873",
        birth_place="North Carolina, USA",
        death="3 NOV 1963",
        burial_place="Mountain View Cemetery, Sevier, Tennessee",
        evidence="RECORD",
    )
    i_cynthia = person(
        "I",
        "Cynthia A. / Justus",
        "F",
        birth="10 SEP 1870",
        birth_place="North Carolina, USA",
        death="13 JUL 1958",
        evidence="RECORD",
        sources=["1880 Haywood NC census"],
    )
    f_lloyd = family("F", i_john_s, i_cynthia, children=[i_lloyd])
    f_lloyd_ro = family("F", i_lloyd, i_rosetta, marriage="8 NOV 1919", children=[i_charles])

    i_otha = person(
        "I",
        "Otha Olice / McCarter",
        "M",
        birth="3 APR 1905",
        death="7 AUG 1980",
        burial_place="Mt. Zion Cemetery, Sevier, Tennessee",
        evidence="RECORD",
    )
    i_zelma = person(
        "I",
        "Zelma Pearl / Shelton",
        "F",
        birth="8 FEB 1910",
        birth_place="Sevier, Tennessee, USA",
        evidence="RECORD",
    )
    i_bob_m = person(
        "I",
        "Robert Arthur / McCarter",
        "M",
        birth="4 JUN 1884",
        birth_place="Sevier, Tennessee, USA",
        death="11 NOV 1952",
        burial_place="Sutton Cemetery, Sevier, Tennessee",
        evidence="RECORD",
    )
    i_ellen_o = person(
        "I",
        "Ellen O. / Ogle",
        "F",
        birth="15 OCT 1876",
        death="18 DEC 1968",
        burial_place="Sutton Cemetery, Sevier, Tennessee",
        evidence="COMPILED",
    )
    i_middleton = person(
        "I",
        "Middleton / McCarter",
        "M",
        birth="6 APR 1854",
        death="29 DEC 1925",
        burial_place="Huskey Cemetery, Sevier, Tennessee",
        evidence="RECORD",
    )
    i_sarah_t = person("I", "Sarah Ruth / Tyson", "F", birth="1 OCT 1858", evidence="RECORD")
    i_james_jr = person(
        "I",
        "James / McCarter",
        "M",
        birth="1813",
        birth_place="Sevier, Tennessee, USA",
        death="ABT 1865",
        evidence="RECORD",
        sources=["1850 Sevier census"],
    )
    i_edna = person("I", "Edna / Abbott", "F", birth="1815", evidence="RECORD")
    i_james_sr = person(
        "I",
        "James / McCarter",
        "M",
        birth="ABT 1782",
        birth_place="Abbeville, South Carolina, USA",
        death="1815",
        evidence="COMPILED",
        notes=["1804 pioneer to Cartertown; Scots tradition per Smoky Mountain Clans"],
    )
    i_rebecca_o = person(
        "I",
        "Rebecca / Ogle",
        "F",
        birth="1782",
        death="ABT 1870",
        evidence="RECORD",
        notes=["Named in father William Ogle will 1803 Edgefield SC"],
    )
    i_wm_ogle = person(
        "I",
        'William "Old Billy" / Ogle',
        "M",
        birth="ABT 1754",
        birth_place="New Castle, Delaware, USA",
        death="1803",
        death_place="South Carolina, USA",
        evidence="COMPILED",
    )
    i_martha_h = person(
        "I",
        "Martha Jane / Huskey",
        "F",
        birth="ABT 1756",
        evidence="COMPILED",
    )

    f_sylvia = family(
        "F",
        i_otha,
        i_zelma,
        marriage="18 OCT 1925",
        marriage_place="Sevier, Tennessee, USA",
        children=[i_sylvia],
    )
    f_otha = family("F", i_bob_m, i_ellen_o, children=[i_otha])
    f_middleton = family(
        "F",
        i_middleton,
        i_sarah_t,
        marriage="13 SEP 1874",
        marriage_place="Sevier, Tennessee, USA",
        children=[i_bob_m],
    )
    f_james_jr = family(
        "F",
        i_james_jr,
        i_edna,
        marriage="ABT 1835",
        marriage_place="Sevier, Tennessee, USA",
        children=[i_middleton],
    )
    f_james_sr = family(
        "F",
        i_james_sr,
        i_rebecca_o,
        marriage="ABT 1800",
        marriage_place="Edgefield, South Carolina, USA",
        children=[i_james_jr],
    )
    f_ogle = family("F", i_wm_ogle, i_martha_h, children=[i_rebecca_o])

    # Link child→family pointers via INDI FAMC/FAMS - done in emit

    child_of: dict[str, list[str]] = {}
    spouse_of: dict[str, list[str]] = {}

    for fam in fams.values():
        if fam.husb:
            spouse_of.setdefault(fam.husb, []).append(fam.gid)
        if fam.wife:
            spouse_of.setdefault(fam.wife, []).append(fam.gid)
        for c in fam.children:
            child_of.setdefault(c, []).append(fam.gid)

    lines: list[str] = [
        "0 HEAD",
        "1 SOUR Blake_Ancestry",
        "2 NAME Cursor Cloud Agent GEDCOM builder",
        "2 VERS 1.0",
        "1 GEDC",
        "2 VERS 5.5.1",
        "2 FORM LINEAGE-LINKED",
        "1 CHAR UTF-8",
        "1 DATE 7 DEC 2026",
        "2 TIME 13:30:00",
        "1 SUBM @SUB1@",
        "0 @SUB1@ SUBM",
        "1 NAME Blake Reagan Confirmed Tree",
    ]

    for p in people.values():
        lines.append(f"0 {p.gid} INDI")
        lines.append(line(1, "NAME", p.name))
        if p.sex != "U":
            lines.append(line(1, "SEX", p.sex))
        if p.living_hint:
            lines.append(line(1, "RESN", "privacy"))
        if p.birth:
            lines.append("1 BIRT")
            lines.append(line(2, "DATE", p.birth))
            if p.birth_place:
                lines.append(line(2, "PLAC", p.birth_place))
        if p.death:
            lines.append("1 DEAT")
            lines.append(line(2, "DATE", p.death))
            if p.death_place:
                lines.append(line(2, "PLAC", p.death_place))
        if p.burial_place:
            lines.append("1 BURI")
            lines.append(line(2, "PLAC", p.burial_place))
        for fam in child_of.get(p.gid, []):
            lines.append(line(1, "FAMC", pointer=fam))
        for fam in spouse_of.get(p.gid, []):
            lines.append(line(1, "FAMS", pointer=fam))
        lines.append(line(1, "_EVID", p.evidence))
        for n in p.notes:
            lines.append(line(1, "NOTE", n))
        for s in p.sources:
            lines.append(line(1, "REFN", s))

    for f in fams.values():
        lines.append(f"0 {f.gid} FAM")
        if f.husb:
            lines.append(line(1, "HUSB", pointer=f.husb))
        if f.wife:
            lines.append(line(1, "WIFE", pointer=f.wife))
        for c in f.children:
            lines.append(line(1, "CHIL", pointer=c))
        if f.marriage:
            lines.append("1 MARR")
            lines.append(line(2, "DATE", f.marriage))
            if f.marriage_place:
                lines.append(line(2, "PLAC", f.marriage_place))
        lines.append(line(1, "_EVID", f.evidence))
        for n in f.notes:
            lines.append(line(1, "NOTE", n))

    lines.append("0 TRLR")
    return "\n".join(lines) + "\n"


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()