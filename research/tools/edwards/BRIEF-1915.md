# Reader brief: Edwards Abstract, 1915 volume — Building Contracts and Building Permits

You are transcribing two lists from page images of *McCord's Edwards Abstract
from Records*, the 1915 volume (Internet Archive item
`mccords-edwards-abstract-from-records_1915-01-04_no-7427-no-7129`). You read
the IMAGES with the Read tool. The OCR of each leaf is given as a hint file:
in this scan it is often readable and finds the entries, but its digits, lot
sizes and names are not to be trusted — **every field you write must be what
the image shows.**

## The volume runs backwards

The scan is bound in **reverse date order**: image n5 is the issue of
31 December 1915 and image n1139 is 2 January 1915. Inside an issue the
leaves run forwards (masthead, then page 1, 2, 3 …). Every leaf carries a
running head "DOCUMENTS RECORDED <WEEKDAY>, <MONTH> <D>, 1915": that is the
day the papers on it were filed, and it dates the leaf.

## Getting the images

The page images are already on disk. To get leaf N as a JPEG (full size,
about 3000 x 4100 px, one page, four columns):

    research/tools/edwards/img.sh N            # prints the path of nN.jpg

Run it from the repository root. Then work in YOUR OWN directory only:

- Overview: `convert <path> -resize 1000x DIR/nN_s.jpg`, Read it, find the
  heading **BUILDING CONTRACTS** (under the Miscellaneous Papers) and
  **BUILDING PERMITS OF THE VALUATION OF $500 AND OVER ISSUED BY THE BOARD OF
  PUBLIC WORKS <DATE>**, and the columns they run down.
- Crop a column at full size: `convert <path> -crop 800x1300+X+Y +repage
  -normalize DIR/nN_c1.jpg` (X and Y are about 3 x the overview's pixels).
  Keep every image you Read at most ~1400 px on its long side; never downscale
  a crop you read text from. Overlap crops by ~60 px so no line is lost.
- Use ImageMagick (`convert`, `identify`); do not install anything.
- Write nothing outside your directory except your output file.

## What to read, and what to ignore

**Building Contracts.** One paragraph per contract, e.g.

    Dec 28, 15—Pacific Union Club owner with W D Henderson contractor, Willis
    Polk & Co architects—Concrete, carpentry, lathing, plastering, glazing and
    painting for alterations to club bldg on NE Post & Stockton for $8279

    Dec 28, 15—Same owner with Forderer Cornice Works contractor, same
    architects—Sheet metal work on same for $1550

The section ends at the next heading (ACCEPTANCES, LIENS, …). **Acceptances,
liens, releases, leases, bills of sale, lis pendens: ignore them all.**

**Building Permits.** Under a heading that prints the day the Board issued
them. One line per permit, e.g.

    Dairy Delivery Co owner—1-story concrete warehouse N 19th st 105 E
    Guerrero; est cost $2000
    F Nelson owner—Two 1-story frame dwellings W 27th av 25-100 N Irving;
    est cost $1900 each

A list can run on to the top of the next column or the next leaf: follow
it to its end. Some issues print no permits, some no contracts.

## Your range

Your prompt gives you a range of image leaves and the leaves on which the OCR
found a heading. **The OCR misses about one heading in ten**: look at the
overview of every leaf in your range that has a "DOCUMENTS RECORDED" running
head and no hint file, at least the one or two leaves after each masthead
(the issue's page 1–3), and check that every filing day in your range has
been looked at. A day with no contracts or permits is fine — say so in the
summary.

## Output: one JSON object per line, appended to your output file as you go

A contract:

    {"section":"contract","leaf":7,"item":"c1","recorded":"1915-12-30",
     "dated":"1915-12-28","owner":"Pacific Union Club","contractor":"W D Henderson",
     "architect":"Willis Polk & Co",
     "work":"Concrete, carpentry, lathing, plastering, glazing and painting for alterations to club bldg",
     "location":"NE Post & Stockton","cost":8279,"same_as_above":false,
     "contractor_at_owner_address":false,"uncertain":[],"note":""}

A permit:

    {"section":"permit","leaf":7,"item":"p2","permit_date":"1915-12-30",
     "owner":"Dairy Delivery Co","work":"1-story concrete warehouse",
     "location":"N 19th st 105 E Guerrero","cost":2000,"each":false,
     "uncertain":[],"note":""}

- **item**: `c1, c2 …` for contracts and `p1, p2 …` for permits, numbered in
  reading order on that leaf (columns left to right, top to bottom).
  **leaf**: the image number N the line is printed on.
- **recorded**: the running head's date on that leaf (ISO). **dated**: the
  date opening the contract paragraph (ISO; "Dec 28, 15" is 1915-12-28; a
  year printed "14" is 1914). **permit_date**: the date in the permit
  heading.
- **location**: exactly as printed after "on" (contracts) or after the work
  (permits): side, street, offsets, lot size, "bet X and Y", a street number
  ("1351 Masonic av"), a lot and block ("Lot 12 blk 3 Sunset Heights").
  Keep feet-inches as printed ("137-6") and the print's abbreviations.
  "on same" / "for above" → copy the location of the paragraph referred to
  and set `same_as_above` true. Unreadable → null, and say so in note.
- **work**: the printed work, verbatim in short ("All work except plumbing
  … for a 3-story frame bldg (6 apartments)", "Alter flats",
  "2-story frame dwelling"). For a permit, include the count ("Two 1-story
  frame dwellings") and set `each` true when the cost is printed "each".
- **owner — PRIVACY, a hard rule.** If the owner is a private individual
  (any personal name, initials and a surname, "Mrs X", husband and wife,
  "Same owner" after a private one, estates, "et al", trustees of a person),
  write exactly `"private"` and NEVER write the name anywhere — not in note,
  not in the summary, not in your reply. Write the name only for a firm,
  company, corporation, bank, church, society, lodge, club, school,
  hospital, institution or public body ("Pacific Union Club", "Dairy
  Delivery Co", "Roman Catholic Archbishop", "City and County of San
  Francisco", "Allen & Co"). A building company (e.g. "S A Born Bldg Co") is
  a firm.
- **architect**: the name, or null. "same architect(s)" → the name from the
  paragraph referred to. Permits print none: leave it out.
- **contractor**: the name; "owner" / "day's work" → "(owner)". If a private
  contractor's printed address equals a private owner's, set
  `contractor_at_owner_address` true. Permits print none: leave it out.
- **cost**: the total (contract) or the estimated cost (permit), integer
  dollars, or null.
- **uncertain**: field names you could not read with confidence. A doubtful
  digit in an offset, lot size, street number or cost goes here. Do not
  guess silently. Never invent: a field not printed is null.

When your range is done, append one final line:

    {"_summary":true,"leaves":[...],"contracts":N,"permits":M,
     "days":["1915-12-30", ...],"days_without_contracts":[...],
     "days_without_permits":[...],"notes":"faint areas, cut columns, sections the OCR missed"}

Then reply briefly: leaves done, days covered, counts, problems. A private
owner's name appears nowhere — refer to one as "a private owner".
