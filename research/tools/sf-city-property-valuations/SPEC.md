# Reader spec — Valuation of Real Property owned by the City and County of San Francisco, June 30, 1941 (block-order list)

Images: /tmp/claude-0/-home-user-know-this-place/2b505496-0a39-5793-9ae4-8c8ffe051fe2/scratchpad/ia/v1940/n<LEAF>.jpg  (only EVEN leaves carry print; odd leaves are blank versos — skip them).
Each page is a typed table: BLOCK | DESCRIPTION | DEPARTMENT | DATE BUILT | TYPE OF CONSTR. | SQ. FT. LAND AREA | ESTIMATED VALUE LAND | IMPROVEMENTS.
Faint mirror-image text bleeding through from the facing page is NOT part of the page; read only the dark, upright typing.

Open each image with the Read tool and transcribe EVERY row. If a row's text is small, you may crop/zoom with Python PIL (write any helper script only inside YOUR OWN directory, given below; the session scratchpad root and other readers' directories are off limits).

Write one JSON object per row, one per line, appended to YOUR output file `rows.jsonl` in your directory, as soon as each page is read; after each page append a marker line {"_leaf": <LEAF>, "_page": "<printed page number>", "_rows": <count>}.

Row fields:
- leaf (int), page (printed "Page N", string)
- blocks: list of strings, exactly as printed ("468-A", "3523"); a bracketed group "3265)\n3266)" is one row with several blocks
- description: verbatim, all lines joined with " / " (include parenthetical lines like "(Reconstr. 1934-35)", "(Ad. Imp. Val. $11,480)", "(Former Washington Grammar School)")
- department: as printed
- dates_built: list of strings exactly as printed, one per line ("1912","1938"); [] if blank
- constr: list of strings as printed, aligned with dates_built where possible; [] if blank
- land_area: string as printed ("75,625", "14.19 acres"); land_value, improvements: strings as printed or null
- doubt: null, or a short note of any character you could not read with certainty (never guess a digit silently; write it with "?" e.g. "19?8" and explain)

Privacy: if a row names a private individual (e.g. "Leased to John Smith"), replace the person's name with "[person]". Firms and institutions ("Wm. L. Hughson Co., Inc.", "Standard Oil Co.") stay as printed.

When done, reply with: leaves read, rows written, and any page you could not read. Do not summarise the content.
