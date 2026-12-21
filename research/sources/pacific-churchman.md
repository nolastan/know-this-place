# pacific-churchman — *The Pacific Churchman*, Episcopal Diocese of California, 1910-1969 (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `pacific-churchman-<YYYY-MM>`, e.g. `pacific-churchman-1932-11`.
>
> - **Kind:** journal OCR · **Tier:** primary · **Status:** done
> - **Search-invisibility:** high: a diocesan monthly read only as Internet Archive OCR, with no index to its building news.
> - **Coverage:** all 496 items read through a screen (1910-1969): 216 candidate facts, 33 placed on 13 pages (1 seeded).
> - **Local corpus:** `research/corpora/pacific-churchman/` (gitignored: the `_djvu.txt` files)
>
> Update this dossier at the end of every pass: the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** the monthly (at times semi-monthly, with summer double issues) of
  the Episcopal Diocese of California, published from the diocesan offices in
  San Francisco. Parish news from the whole diocese — San Francisco, the East
  Bay, Marin, the Peninsula, San Jose — with the bishop's diary, convention
  reports, the Woman's Auxiliary, anniversary histories of parishes, and
  advertisements. Its San Francisco building news: cornerstones,
  ground-breakings, dedications and consecrations of churches, chapels,
  parish houses and rectories; remodellings; moves of missions; Grace
  Cathedral's construction from 1910 to its completion; the architect now and
  then (Lewis P. Hobart, Arnold Constable).
- **Where:** Internet Archive, identifiers `per_pacific-church-news_*`
  (`the-pacific-churchman_<yyyy-mm>_<vol>_<no>` and, from 1951,
  `pacific-churchman_<yyyy-mm>_<vol>_<no>`; 1922-29 issues carry
  `aug-1922-feb-1929_` before the date; double issues are named by their
  months, `august-september-1958_93_15`). 496 items: 489 issues and seven
  annual indexes (1929-35). The 1910s are thin (41 items), the 1960s stop in
  1961-62. Cite `https://archive.org/details/<id>/page/n<leaf>`.
- **How to get at it:** list the items with `advancedsearch.php?q=identifier:per_pacific-church-news*`
  and download each `<id>_djvu.txt` (about 54 MB in all; two parallel
  fetchers at a second apiece take ten minutes). Screen with
  `research/tools/pacific-churchman/screen.py TXT_DIR` (467 windows in the
  2026-12-21 run), read the windows, and find each quote's leaf from the
  item's `_hocr_searchtext.txt.gz` and `_hocr_pageindex.json.gz` (the
  `djvu.txt` has no page breaks). `build_findings.py` writes the batch from
  the readers' facts and the hand decisions in its tables.
- **What is actually usable:** dated events at a parish's *own surviving
  building* — a dedication, a ground-breaking, a parish house finished — and
  the occasional architect. Example (November 1932, St. James' fortieth
  anniversary history): "On February 10, 1924, members of St. James had the
  pleasure of attending the dedication services by Bishop Nichols of the
  present church". Anniversary histories are the densest windows, and they
  are where the predecessors live too.
- **Cautions:**
  - **Most of what it says is about buildings that moved or are gone.**
    Episcopal parishes moved after 1906 and again in the 1920s (Trinity four
    times, Incarnation three, St. Cyprian's twice, Good Samaritan from Second
    and Folsom to Potrero Avenue, Canon Kip from Second Street to Eighth and
    Natoma). Ask whether the building the sentence describes is the one on
    the parcel today; LESSONS.md, "When a finding names an institution".
  - **Places are corners and names, rarely numbers.** "Twenty-ninth Avenue
    and Noriega", "Ocean Avenue and San Fernando Way", "Pierce and Clay".
    `corner.py` plus the church-class parcel at the corner settles them; the
    numbers it does print can be wrong — "2770 Lyon street" for the Old
    Ladies' Home at 2770 Lombard, "1746 29th Avenue" for the Incarnation,
    which EAS files on the 1938 house next door.
  - **Same names in several cities.** St. Paul's, Trinity, St. James,
    St. Luke's, St. Peter's, Christ Church, All Saints and Holy Innocents
    (Corte Madera has one) all exist elsewhere in the diocese. Take a window
    only where it places the building in San Francisco.
  - **Future tense.** Calendars and announcements ("will be laid at noon,
    October 14 next") are plans; take the event from a later report, or
    say on the page that it was set for that date.
  - **Retrospectives disagree with contemporary reports.** A 1960 history
    gives 1932 for Canon Kip's move that the April 1942 issue reports as
    happening that month; a 1939 history gives 1911 for Gibbs Hall, which
    the page dates 1912. Both went into `unknowns`, not adjudicated.
- **People:** clergy, wardens, donors, parishioners and the officers'
  home addresses printed in every masthead and auxiliary list. All left out —
  the home addresses are exactly the private-resident trap. Architects,
  builders and artists are taken; a bishop is named only where a building is
  his memorial (Bishop Nichols, d. 1924).
- **Citation label:** "The Pacific Churchman, November 1932 (vol. 69, no. 4)"
  with the item URL at the leaf.
- **Coverage:** every item read through the screen. Not re-read: windows the
  screen's name list misses (a mission it does not name, a church called only
  "the parish"). The 183 facts not placed are in the findings file with their
  reasons: predecessor sites, rectories (private houses), other cities,
  repeats of what the pages say, announcements, undated sums.
- **Verified:** 2026-12-21 (whole run, 496 items → 467 screen windows → 216
  candidate facts from three readers to one spec → 33 resolved and published
  on 13 pages, St. Cyprian's at 2097 Turk seeded with its held Legacy
  Business fact taken up; 2 of the 33 are conflicts in `unknowns`. New on
  the pages: the Incarnation's 1958 ground-breaking and 1959 dedication with
  Arnold Constable as architect; St. Cyprian's 1960 ground-breaking to
  Francis Arnold Constable's design; Grace Cathedral's 1910 cornerstone, 1914
  crypt, 1929 apse ground-breaking, 1942 wartime ramp, de Rosen's 1946
  Nativity mural and the 1961 move of the Wayside Chapel; St. James' 1924
  dedication and 1952 parish house; St. Mary the Virgin's 1947-48 parish house
  and 1958 Ellsworth Johnson altar; Good Samaritan's 1924 Hobart church;
  Christ Church's 1952 move to Pierce and Clay. **Learned:** a diocesan paper
  locates by parish name and corner, so the church-class parcel at the corner
  is the placement and the roll year the check; and the anniversary
  histories that make the best windows are mostly about earlier sites.)
