# Reader spec — Valuation of Real Property owned by the City and County of San Francisco

One spec for every edition that prints a DATE BUILT column (1934, 1937,
1940-41; the editions of 1932-33 and 1943 on print none). The brief that
hands a reader this file names the edition, the image directory and the
leaves to read.

Images: `<image dir>/n<LEAF>.jpg` (only the leaves you are given; odd leaves
are usually blank versos).

Each page is a typed table. The 1941 block-order list has the columns
BLOCK | DESCRIPTION | DEPARTMENT | DATE BUILT | TYPE OF CONSTR. | SQ. FT. LAND AREA | ESTIMATED VALUE LAND | IMPROVEMENTS.
The 1934, 1937 and 1940 editions are arranged by department: the department
is printed once in the page header ("DEPARTMENT: BOARD OF EDUCATION", "FIRE",
"PUBLIC UTILITIES (Water Department)") and there is no department column.
Some pages (parks, recreation, Hetch Hetchy) print no DATE BUILT column at all:
transcribe their rows anyway, with `dates_built: []`.
Faint mirror-image text bleeding through from the facing page is NOT part of
the page; read only the dark, upright typing.

Open each image with the Read tool and transcribe EVERY row. If a row's text is
small, you may crop/zoom with Python PIL (write any helper script only inside
YOUR OWN directory, given in your brief; other readers' directories are off
limits).

Write one JSON object per row, one per line, appended to YOUR output file
`rows.jsonl` in your directory, as soon as each page is read; after each page
append a marker line `{"_leaf": <LEAF>, "_page": "<printed page number>", "_rows": <count>}`.
A page with no table (a title page, a summary of totals) gets only its marker,
with `_rows: 0`.

Row fields:
- leaf (int), page (printed "Page N", string)
- blocks: list of strings, exactly as printed ("468-A", "3523"); a bracketed
  group "3265)\n3266)" is one row with several blocks; [] if none printed
- description: verbatim, all lines joined with " / " (include parenthetical
  lines like "(Reconstr. 1934-35)", "(Ad. Imp. Val. $11,480)", "(Former
  Washington Grammar School)", and any street address printed in it)
- department: the department column if the page has one, otherwise the page
  header's department, as printed
- dates_built: list of strings exactly as printed, one per line ("1912","1938"); [] if blank
- constr: list of strings as printed, aligned with dates_built where possible; [] if blank
- land_area: string as printed ("75,625", "14.19 acres") or null;
  land_value, improvements: strings as printed or null
- doubt: null, or a short note of any character you could not read with
  certainty (never guess a digit silently; write it with "?" e.g. "19?8" and
  explain). Note handwritten additions or corrections here too.

Privacy: if a row names a private individual (e.g. "Leased to John Smith"),
replace the person's name with "[person]". Firms and institutions ("Wm. L.
Hughson Co., Inc.", "Standard Oil Co.") stay as printed.

When done, reply with: leaves read, rows written, and any page you could not
read. Do not summarise the content.
