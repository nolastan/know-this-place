# sf-dpr-forms — Historic resource survey forms per parcel, SF Planning (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `sf-dpr-forms-<apn>`, e.g. `sf-dpr-forms-3533060`. (Older pages cite the
> bare `sf-dpr-forms` from DATA-SOURCES.md.)
>
> - **Kind:** PDF forms with a text layer · **Tier:** primary · **Status:** open
> - **Search-invisibility:** high: one PDF per parcel, linked only from the Property Information Map.
> - **Coverage:** every parcel the Historic Resource Status layer rates by a survey or evaluation (32,065 APNs) probed; 6,583 forms.
> - **Local corpus:** `research/corpora/dpr-forms/` (gitignored: `status.json` the layer, `pdf/`, `txt/`, `miss/` one empty file per 404)
>
> Update this dossier at the end of every pass: the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** the State of California DPR 523 forms that sit behind a parcel's
  historic-resource rating. A 523A primary record describes the building; a
  523B building record adds the construction history (B6, often the original
  building permit application: "BPA 1907 - Erect a three story ... for
  $12,600"), the architect (B9a), the builder (B9b) and a history. See
  DATA-SOURCES.md → sf-dpr-forms for the endpoint.
- **Where:** `https://sfplanninggis.org/docs/DPRForms/<apn>.pdf`, the APN
  with no dash, lot letters kept (`3555031C`). A 404 is a 1,245-byte HTML
  page. Which APNs to try: DataSF `3tsw-4idn`, rows whose `ceqacodereason`
  mentions "Historic Survey Result" or "Historic Resource Evaluation
  Response". About one in five has a form.
- **How to get at it:** `/mnt/project-files/dpr-forms-fetch.sh` (one APN,
  run with `xargs -P 4` from the corpus folder; ~950 probes a minute), then
  `pdftotext -layout`. `/mnt/project-files/dpr-forms/` holds `parse.py`
  (523B fields), `draft.py` and `curate.py` (env `DPR_PR`).
- **What the set is:** 6,583 forms. 5,382 are 523A reconnaissance records
  (the Eastern Neighborhoods Mission and SoMa surveys, 2008), with no
  architect, a water-tap year and the current owner's name. 1,201 are 523B
  records, most from the Planning Department's Inner Mission North survey
  (2003-2005), which transcribed the original permit applications. 470 of
  those name an architect or builder.
- **What is actually usable:** the construction year from B6 (the BPA year,
  else "Erected in", else P6) with the architect and builder. Written as
  "Built in 1907, designed by Havens & Toepke and built by Charles M. Depew."
- **Cautions:**
  - **People.** Every 523A form prints the current owner and mailing address
    in P7; B10 histories name past private owners from block books. None of
    it is used. "(Owner) X" in B9b is an owner-builder, a private owner, and
    is dropped.
  - B9 values carry the firm's office address ("John J. Binet Co. (68
    Ramona)"), inverted names ("Berger, G. A"), "(day work)", "[illegible]",
    "(attr.)". `draft.py` strips or drops these.
  - B6 can open with a stable or an earlier building on the lot; the year is
    the first erection permit.
  - Condo splits: EAS may put the address on a successor lot; accept it.
  - Most Inner Mission North buildings are 1906-1913, so Building and
    Industrial News and B&EN often already credit them; `curate.py` declines
    where the page already names both people and trims to the new name
    otherwise.
- **Citation label:** name `State of California DPR 523 form for <address>,
  via SF Planning (<survey>)`; label `State of California DPR 523 form, via
  SF Planning`; query the form URL.
- **Coverage:** `parcel-forms-2026-11`: 235 findings (credits with a year
  and an address), 207 published on 223 pages.
- **Verified:** 2026-11-30 (32,065 APNs probed, 6,583 forms, 1,201 523B,
  235 findings, 207 published, 28 pages seeded where the roll dates the
  building within three years of the form, 23 declined as already on the
  page, 4 held, 1 unresolved. Not used: 523A forms; the 56 of them whose
  narrative names an architect are a possible small follow-up.)
- **Verified:** 2026-12-01 (follow-up `parcel-forms-ocr-2026-12`: 37 523B
  forms whose B9 OCR'd as "139a" or "89a" were invisible to `parse.py`; most
  are the Dogpatch National Register district forms, already credited on
  their pages. With the 523A narratives that name an architect or builder:
  6 published on 6 pages (Pissis at 1100 Market, Headman's Marquita Studios
  at 1115 Market, Alfred Olson's mirrored pair at 3059/3063 25th, Jacks &
  Irvine at 665 Harrison, the Cuneos at 28 Elgin Park). `pub_ocr.py`, env
  `DPR_PR2`. When re-parsing, match `[B1I8l]?39a|89a` as well as `B9a`.)
