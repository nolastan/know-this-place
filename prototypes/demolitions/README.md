# Demolition news — prototype (demo only, don't merge)

Auto-written stories from San Francisco demolition permits. `build.py` pulls
every DBI demolition permit since 2018 (DataSF `i98e-djp9`, `permit_type=6`),
joins it to the address page for its block and lot, scores it from what that
page already knows, and writes a story for each filing since 2024 that scores
25 or more. See `index.html` for the scoring and the backtest.

    python3 prototypes/demolitions/build.py           # fetch fresh, then write
    python3 prototypes/demolitions/build.py --cached  # rewrite from data/

Nothing here is linked from the site, and every page is `noindex`.
