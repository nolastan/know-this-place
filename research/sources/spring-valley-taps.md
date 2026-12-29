# spring-valley-taps — Spring Valley Water Company tap records (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `spring-valley-taps-<item id>-n<leaf>`, e.g. `spring-valley-taps-taprecords04spri-n553`.
>
> - **Kind:** handwritten ledgers (scanned, Internet Archive) · **Tier:** primary · **Status:** open
> - **Search-invisibility:** high — handwriting; the OCR text layer is noise, and nothing indexes the entries.
> - **Coverage:** Noe Street (vol. 4, n553-n565) and Liberty Street (vol. 4, n121-n125) read; everything else unread.
> - **Local corpus:** none; leaf images fetched on demand into the scratchpad.
>
> Update this dossier at the end of every pass — the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** the Spring Valley Water Company's "Service Pipe Record", the
  logbooks of every new water connection (tap) it made in San Francisco, 1861
  into the 1930s, kept street by street. Left-hand leaf: date, applicant's
  name, water number, street number, location (from about 1890 a block face
  and offset, "W/S 32 N 15th"), then stop-cock and pipe sizes. Right-hand
  leaf: direction of the tap. SFPL's own description: the date a connection
  was first made for a structure, which "may reflect the beginning of
  construction, the beginning of occupancy, or the date water was provided to
  an existing structure". It is the standard house-history source for a
  pre-1906 building's age, and the city's own landmark reports cite it.
- **Where:** Internet Archive, SFPL collection `sanfranciscopubliclibrary`:
  `springvalleywate01unse` (vol. 1, Abbey to Custer), `springvalleywate02unse`
  (vol. 2, Daisy to Fulton), `springvalleywate03unse` (vol. 3, Galvez to
  Kramer Place), `taprecords04spri` (vol. 4, Lafayette Place to Oxford),
  `taprecords05spri` (vol. 5, "P" to Ryan), `springvalleywate06unse` and
  `_06unse_0` (vol. 6, Sabin Place to 23rd Avenue, and 6x, Alameda to
  Wallace), `springvalleywate07unse` and `_07unse_0` (vol. 7, Ulloa to Zoe,
  and 7x, A to Z 1916-1926), `springvalleywate08unse` to `10unse` (A to Z,
  1923-1937). About 820 leaves each. A page cites
  `https://archive.org/details/<id>/page/n<leaf>/mode/1up`.
- **How to get at it:** `research/tools/spring-valley-taps/`.
  `hdr.py <id> <from> <to> <step> out.jpg` stacks the header strip of every
  `step`th leaf (`page/n<leaf>_w600.jpg`, small) so a street's leaves can be
  found by eye — the street name is handwritten in the header of the
  **odd** (left-hand) leaves; even leaves are the direction-of-tap pages.
  Streets are only roughly alphabetical (Mission Street turns up in four
  places in vol. 4), so sample every 20 leaves, then every 2. `cols.py <id>
  <leaf>` crops the date and street-number columns side by side at full
  resolution in three strips, which is what makes the digits readable. The
  transcription is a TSV, one row per tap (no names); `build.py` turns it
  into findings, `place.py` places them (the EAS join, then the tests below),
  `publish.py` writes the pages. Leaf images are the full scans
  (`page/n<leaf>.jpg`, ~2500x3500); there is no rate trouble at one a second.
- **What is actually usable:** a dated first connection at a street number,
  which on a pre-1906 house is the nearest thing to a construction date the
  record holds. Noe Street, vol. 4 n553: "Apr 1 83 ... 262-6"; n559:
  "Apr 25/01 ... 460-2". From the 1890s the location column gives a block
  face and offset, which is the cross-street check where a number is in doubt
  (not yet used).
- **Cautions:**
  - **The ledger was renumbered in place.** In the 1880s section of a street
    the clerk struck the old number through and wrote the new one above it
    (Noe: 126-32 over 118-30, 151-5 over 153-7). The upper number is the one
    taken. Entries from about 1895 on carry one number, already the modern one.
  - **Prove a street's numbers before taking them**, and write the proof into
    `STREET_EVIDENCE` in `place.py`: a row of parcels the roll dates to the
    tap year at exactly the tapped numbers, a corrected number on a parcel the
    roll dates to the tap, or a contract another source printed at the same
    number within months. Without an entry there, `place.py` leaves the
    street's findings unresolved.
  - **The tap may be for an earlier building.** Where the roll's year built is
    more than three years after the tap (and is not 1900), the tap served a
    building since replaced, and the finding is rejected. The roll's 1900 is
    its placeholder: a tap years earlier is published, and the gap goes in the
    page's `unknowns` as a stated conflict, never as a corrected date.
  - **Two taps the same day on one parcel are one event** (375 and 377 Noe,
    5 May 1905): `publish.py` writes one timeline entry naming both numbers.
  - Day digits are often ambiguous where the year and month are not: date to
    the month then. A ditto mark means the day, month or year above.
  - Struck-through whole lines are cancelled entries; skip them. "Retap" notes
    in the location column are later re-connections, not first ones.
  - Entries run out of number order once the original compilation ends (about
    1892 on Noe) and continue by date; "Over" at a leaf's foot continues on a
    later leaf for the same street (not yet followed for Noe).
- **People:** every row names the applicant — an owner, a builder, a
  developer — and none is transcribed: they are private people at a street
  number, which is exactly what the privacy limits keep off a page. A builder
  firm is in principle fair game, but it cannot be told from an owner in this
  column, so the column is left alone.
- **Citation label:** source name "Spring Valley Water Company tap records,
  Noe Street, leaf n553", label "Spring Valley Water Company tap records, San
  Francisco Public Library (Internet Archive)", query the leaf URL above.
- **Coverage:** vol. 4 Noe Street, leaves n553-n565 (1878 to July 1907), and
  Liberty Street, n121-n125 (1870 to August 1909). Not read: the "Over"
  continuation of Noe after July 1907 and of Liberty on "page 1298"; every
  other street. **Where to go next:** the 5,359 pages whose roll year is
  before 1906 and whose timeline has nothing before 1906 (a `corpus.jsonl`
  query: `year` < 1906 and `earliest` missing or >= 1906). The densest are in
  the Mission and Castro: Shotwell (117), Hampshire (110), 18th (108), 24th,
  Capp, York, Folsom, Bryant, Florida, Treat, Castro, Sanchez, Hartford, 17th.
  One street of 7 leaves is about an hour's reading.
- **Verified:** 2026-12-29 (promoted from the SFPL collection sweep. Noe
  Street, 7 leaves: 223 taps, 67 published on 66 pages, 51 rejected as
  earlier than the standing building, 71 held for a page, 34 with no EAS
  record, on several parcels, rear or illegible. Liberty Street, 3 leaves:
  102 taps, 44 published on 44 pages, 12 rejected, 16 unresolved on unproven
  blocks, 30 other. Learned: the ledger's corrected numbers and its post-1895
  numbers are today's on Noe and on Liberty below 200 and in the 500 block
  (proof in `place.py`), but **Liberty's 400 block was renumbered in
  1907-09**, so a street's proof covers only the blocks it was made on;
  `resolve_eas.py`'s guard refuses every pre-1910 number, rightly, so
  placement is `place.py`'s per-block evidence and per-parcel roll test. A
  page that already records a new-building contract after the tap (510 Noe,
  1893 tap, 1901 flats contract) is rejected; a lettered or half number
  (121A, 15½) is a rear house and stays unresolved.)
