# sf-hpc-packets — Historic Preservation Commission hearing packets, SF Planning (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `sf-hpc-packets-<record no.>`, e.g. `sf-hpc-packets-2020-004724coa`.
>
> - **Kind:** PDF staff reports · **Tier:** primary · **Status:** open
> - **Search-invisibility:** high: the packets are linked only from each hearing's "supporting documents" page.
> - **Coverage:** 2019-2026, and 2015-2018 by record number (see the register row); the 2009-14 packets cannot be fetched.
> - **Local corpus:** `research/corpora/hpc-packets/` (gitignored: `<md5[:12]>.txt` per packet, `index.json` hash → url, hearing date)
>
> Update this dossier at the end of every pass: the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** the packet the Planning Department sends the Historic Preservation
  Commission for each agenda item. A Certificate of Appropriateness (COA),
  Permit to Alter (PTA), Mills Act (MLS) or environmental (ENV) case report
  opens with `Project Address:` and has a "Property Description" paragraph
  giving the year built, the architect or builder and the original use
  ("Designed by T. Rønneberg ... constructed in 1926. Originally built as a
  printing facility for the Sunset Press"). Mills Act packets carry the
  owners' Historic Structure Reports, often with water-tap and permit dates.
- **Where:** hearing list `https://sfplanning.org/hearings-hpc-list?field_date_range_value=2&field_date_range_value_8=All&sort_order=DESC&page=N`
  → `/event/historic-preservation-commission-NNN` → a
  `/resource/historic-preservation-commission-supporting-documents-NN` page
  listing the PDFs. 2022 onward they sit on
  `citypln-m-extnl.sfgov.org/Commissions/HPC/<M_D_YYYY>/Commission%20Packet/`;
  2019-2021 on `commissions.sfplanning.org/hpcpackets/`. Plain curl works.
  The list reaches back only to about 2018; older packets exist at
  `commissions.sfplanning.org/hpcpackets/<record>.pdf` but need their
  record numbers from the old agendas.
- **How to get at it:** `/mnt/project-files/hpc-packets/`: `crawl.py`
  (events.jsonl), `fetch.py OUTDIR` (skips presentations, minutes, agendas),
  `subj.py` (Project Address → page, property-description sentences),
  `cands.py` + `filt.py` (architect names not yet on the page),
  `where.py "N Street"` (EAS → APN → page), `pub.py` (env `HPC_PR`).
- **What is actually usable:** the subject property's own description in a
  COA, PTA, MLS or ENV report, where the page lacks it. Landmark designation
  (DES), National Register review (CRV), context statement (SRV) and Legacy
  Business (LBR) packets restate `article-10-landmarks`, `nrhp-nominations`,
  `sf-context-statements` and `legacy-business-registry`, all already mined.
- **Cautions:**
  - Neighbours are described in passing ("Across Townsend Street ... the
    former Charles Harley Company building designed by ... Albert Pissis");
    use only the subject. Multi-case packets (LBR, Mills Act, the Academy of
    Art master COA) need the section's own address, not the packet's first.
  - Public comment is bundled into the `_pre` packets; it is not staff
    work and is skipped.
  - Owners named in Mills Act reports are current private owners: never used.
- **Verified:** 2026-12-01 (202 hearings, 894 PDFs, 863 with text; 100
  single-address case reports screened by `subj.py`; 9 published on 9 pages,
  2 held (714 Steiner, 1216 Fulton: no page). Most subjects already carried
  their architect; 2731 Folsom's architect conflict (Pissis vs. James F.
  Dunn) was already noted on its page.)
- **Verified:** **2026-12-05** (2015 – 2018: the 350 record numbers printed
  in the Commission's minutes (`sf-hpc-minutes`) tried at
  `commissions.sfplanning.org/hpcpackets/<record>.pdf`; only the long-form
  numbers (2015-001234COA) are posted, and 96 of them answered; the 2009-14
  numbers (2012.0123A) never do). 35 packets gave a dated subject-property
  sentence, almost all already on the page. **6 findings: 3 published (1876
  Real Estate Associates house at 347 Lexington, the 1155-1179 Hayes
  development, the 1923 concrete church at 1345 Ocean), 2 held (2321
  Webster, 903 Minnesota, one of the Pelton Cottages), 1 left on a
  condominium unit lot.** The staff reports give today's address for the
  building standing today, so an old construction year is not a pre-1909
  number: resolve those by hand. Scripts in `/mnt/project-files/hpc-packets-2015/`.
