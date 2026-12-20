# Reader brief: Edwards Abstract, the 1917 volume — building contracts and building permits

You are transcribing two lists from page images of *McCord's Edwards Abstract
from Records*, a daily San Francisco legal sheet, Internet Archive item
`mccords-edwards-abstract-from-records_1918-01-02_no-7731-no-8030` (the issues
of 1917). You read the IMAGES with the Read tool. The OCR of these pages is
unusable for content; it was used only to find which leaves carry the lists.

This brief serves later volumes too (1918 onward print the same two lists):
the prompt gives you the item, the image directory and your leaf range.

## The images

- Page image N is `IMG/nN.jpg` (about 3020 x 4190 px, four columns). IMG is
  given in your prompt. Never download anything.
- Overview: `python3 research/tools/edwards/crop.py IMG WORK N` writes
  `WORK/nN_s.jpg` (1000 px wide). Read it to find the lists.
- Crops: `python3 research/tools/edwards/crop.py IMG WORK N COL Y0 Y1` writes
  full-size pieces of column COL (1–4) between overview rows Y0 and Y1
  (`WORK/nN_cCOL_1.jpg`, `_2`, …). Read text ONLY from these full-size crops,
  never from the overview. Run from the repository root. WORK is your own
  directory; write nothing anywhere else except your output file. **Not the
  session scratchpad**, whatever your own instructions say about it: every
  reader shares it, and in the 1917 run one reader's helper script, saved
  there, appended another reader's lines to the wrong output file. Keep any
  helper script in WORK, and have it name your output file explicitly.

## Where the lists are

Every page carries a running head "DOCUMENTS RECORDED <WEEKDAY>, <DATE>, TO 5
P. M." — that is the issue date. An issue is about four leaves. Under
**MISCELLANEOUS PAPERS** (usually on the issue's third or fourth leaf):

1. **BUILDING CONTRACTS** — usually heading the first column. Each contract is
   a paragraph:

       Dec 29, 16—Market Street Realty Co owner with Morrison & Co
       contractors, Alfred H Jacobs architect—Sheet metal work for a class A
       theater bldg on SE 4th & Market S 170 x E 100 for $7200

       Dec 29, 16—Same owner with Pacific Fire Extinguisher Co contractor,
       same architect—Automatic sprinkler system on same for $2500

2. **BUILDING PERMITS of the valuation of $500 and over issued by the Board
   of Public Works <DATE>** — often at the foot of the last column, and it may
   run on to the top of the next leaf or across the tops of the columns.
   Each permit is one entry:

       Fred McKay owner—1-story frame dwelling E 35th av 225 N Anza; est cost $1850
       Board of Trustees of the Leland Stanford University owner—5-story
       concrete hospital S Clay 200 E Webster; est cost $300,000

   Some days print the permits of two dates, each under its own dated
   sub-heading: use the date printed over each entry.

Ignore every other section: acceptances, releases of contract, liens,
mortgages, leases, deeds, lis pendens. A "RELEASE OF BUILDING CONTRACT" is
not a contract.

**The OCR misses lists.** The leaves listed for you are where the OCR saw a
heading; it misses about one issue in ten. **Look at the overview of every
leaf in your range that carries "MISCELLANEOUS PAPERS"**, and make sure every
issue in your range (Monday–Saturday; no issue on Sundays and some holidays)
gave you its contracts and its permits — or say in your summary that an issue
printed none. A list that reaches the foot of a column runs on at the top of
the next column or the next leaf.

**Your range.** Transcribe every list whose heading is printed on a leaf in
your range, following it on to later leaves even past your range's end. Do
not transcribe a list continued from a leaf before your range's first leaf:
that belongs to the reader before you (but do check the top of your first
leaf and say in your summary what continues there).

## Output: one JSON object per line, appended to your output file as you go

Contract:

    {"record":"contract","leaf":24,"item":1,"issue_date":"1917-01-09",
     "dated":"1916-12-29","owner":"Market Street Realty Co",
     "contractor":"Morrison & Co","architect":"Alfred H Jacobs",
     "work":"Sheet metal work for a class A theater bldg",
     "location":"SE 4th & Market S 170 x E 100","cost":7200,
     "same_as_above":false,"correction":false,"uncertain":[],"note":""}

Permit:

    {"record":"permit","leaf":24,"item":5,"issue_date":"1917-01-09",
     "dated":"1917-01-09","owner":"private",
     "work":"1-story frame dwelling","location":"E 35th av 225 N Anza",
     "cost":1850,"uncertain":[],"note":""}

- `item`: 1, 2, 3 … in reading order on that leaf (both lists share the
  count). `leaf`: the image number N the entry is printed on.
- `dated`: a contract's opening date (ISO; "16" is 1916, "17" is 1917). A
  permit's date is the one in its heading or sub-heading.
- `location`: exactly as printed (side, street, offsets, lot size, "bet X and
  Y", "No 1453", "1453 Grant av"); feet-inches as printed ("137-6"). For "on
  same" / "for same" contracts, copy the location of the paragraph referred to
  and set `same_as_above` true; likewise copy the architect for "same
  architect".
- `work`: the printed work in short, verbatim ("All work except plumbing for
  a 2-story frame bldg", "Alterations for hotel").
- `contractor`: the name; "owner" or "day work" → "(owner)".
- `architect`: the name, or null.
- `cost`: the contract price or the estimated cost, an integer of dollars.
- `correction`: true for a paragraph that corrects an earlier one ("Correction
  —"); say what it corrects in `note`.
- `uncertain`: the field names you could not read with confidence. A doubtful
  digit in an offset, a lot size, a street number or a cost goes here. Never
  guess silently. If a field is not printed, null.

## Owners — a hard rule

If the owner is a private individual (any personal name, "Mrs X", husband and
wife, "Same owner" after a private one, an estate, "et al", a trustee of a
person), write exactly `"private"` and NEVER write the name anywhere — not in
`note`, not in your summary, not in your reply. Write the name only for a
firm, company, corporation, bank, church, society, lodge, school, hospital,
hotel company, institution or public body. A contractor or architect is
always written: they are named in their trade.

When your range is done, append one final line:

    {"_summary":true,"leaves":[first,last],"contracts":N,"permits":M,
     "issues":["1917-01-09", …],"no_list":["1917-02-12 permits", …],
     "notes":"continuations, faint or lost areas, misprints"}

Then reply in a few lines: the issue dates covered, the counts, anything you
could not read. Refer to a private owner only as "a private owner".
