#!/usr/bin/env python3
"""Write the sf-housing-inventory findings files from the hand transcription.

Every row below was read off the page image (rows.py and ocr_page.py only find
the page; the scans' own OCR drops cells). Sponsors that are a person's name
are left out at transcription, per the module's People rule.

    python3 research/tools/sf-housing-inventory/build_findings.py
Writes research/findings/sf-housing-inventory/<batch>.json, keeping any
resolution and publish already recorded for an id.
"""
import json, os

OUT = "research/findings/sf-housing-inventory"
TODAY = "2026-12-27"

REPORTS = {
    "1984": ("changesinsanfran1981sanf", "San Francisco Department of City Planning, Changes in the San Francisco Housing Inventory, 1983-1984 (July 1985)"),
    "1985": ("changesinsanfran1981sanf", "San Francisco Department of City Planning, Changes in the San Francisco Housing Inventory, 1985 (August 1986)"),
    "1986": ("changesinsanfran1981sanf", "San Francisco Department of City Planning, Changes in the San Francisco Housing Inventory, 1986 (June 1987)"),
    "1987": ("changesinsanfran1981sanf", "San Francisco Department of City Planning, Changes in the San Francisco Housing Inventory, 1987"),
    "1991": ("changesinsanfran1988sanf", "San Francisco Department of City Planning, Changes in the Housing Inventory, 1991, List 1"),
    "1994": ("changesinhousing1992sanf", "San Francisco Planning Department, Changes in the Housing Inventory for 1993 and 1994 (August 1995), Lists 1A and 1B"),
    "1997": ("housinginventory1997sanf", "San Francisco Planning Department, 1997 Housing Inventory (June 1998), Lists 1A and 1B"),
    "1998": ("housinginventory1997sanf", "San Francisco Planning Department, 1998 Housing Inventory (June 1999), Lists 1A and 1B"),
}
BATCH = {"changesinsanfran1981sanf": "vol-1981-1987", "changesinsanfran1988sanf": "vol-1988-1991",
         "changesinhousing1992sanf": "vol-1992-1996", "housinginventory1997sanf": "vol-1997-2000"}

# report, leaf, printed page, date, address as written, number, street, type, range, description, raw, extra
R = []
def r(report, leaf, page, date, addr, num, street, stype, desc, raw, rng=None, **extra):
    R.append(dict(report=report, leaf=leaf, page=page, date=date, addr=addr, num=num, street=street,
                  stype=stype, desc=desc, raw=raw, rng=rng, extra=extra))

# ---- 1983-84 report (prose), leaves 156-158
r("1984", 157, None, "1982", "945 Sacramento", "945", "SACRAMENTO", "ST",
  "Mei Lun Yuen, a 152-unit San Francisco Housing Authority rental development for elderly residents and families, was certified complete in 1982.",
  "the 152 unit Mei Lun Yuen elderly and family rental project at 945 Sacramento", name="Mei Lun Yuen", units=152)
r("1984", 157, None, "1984", "1055 Fillmore Street", "1055", "FILLMORE", "ST",
  "Bethel Terrace, 101 units of housing for elderly residents in a Redevelopment Agency project area, was certified complete in 1984.",
  "101 units of the Bethel Terrace elderly housing at 1055 Fillmore Street", name="Bethel Terrace", units=101)
r("1984", 156, None, "1984", "720 La Playa", "720", "LA PLAYA", "",
  "Completed in 1984 with 84 rental units under the federal Section 8 program.",
  "84 Section 8 rental units at 720 La Playa", units=84)
r("1984", 157, None, "1984", "720 Gough Street", "720", "GOUGH", "ST",
  "Completed in 1984 as the Enville condominiums, 52 units in a Redevelopment Agency project area.",
  "52 condominiums in the Enville Project at 720 Gough Street", name="Enville", units=52,
  conflict_note="The same report's summary gives 46 units at 720 Gough Street.")
for a, n, st, u in [("1255 California Street", "1255", "CALIFORNIA", 31), ("1830 Fillmore Street", "1830", "FILLMORE", 36),
                    ("1440 Broadway", "1440", "BROADWAY", 28), ("1353 Post Street", "1353", "POST", 35),
                    ("885 Franklin Street", "885", "FRANKLIN", 21), ("1425 Vallejo Street", "1425", "VALLEJO", 21)]:
    r("1984", 156, None, "1984", a, n, st, "" if st == "BROADWAY" else "ST",
      f"A {u}-unit residential building here was certified complete in 1984.",
      f"{u} units at {a}", units=u)
r("1984", 157, None, "1984", "1500 Steiner Street", "1500", "STEINER", "ST",
  "Completed in 1984 as 20 market-rate condominiums in a Redevelopment Agency project area.",
  "20 market rate condominiums at 1500 Steiner Street", units=20)
# ---- 1985 report, leaves 247, 250
for a, n, st, t, u in [("427 O'Farrell", "427", "OFARRELL", "ST", 101), ("1725 Fillmore", "1725", "FILLMORE", "ST", 51),
                       ("321 Clementina", "321", "CLEMENTINA", "ST", 91), ("1711 Oakdale Street", "1711", "OAKDALE", "AVE", 45)]:
    r("1985", 247, 5, "1985", a, n, st, t,
      f"Completed in 1985 as {u} units of publicly assisted housing for elderly residents.",
      f"Elderly projects completed included: {u} units at {a}", units=u)
r("1985", 247, 5, "1985", "350 Baker", "350", "BAKER", "ST",
  "Converted from institutional use into 150 units of housing for elderly residents, certified complete in 1985.",
  "150 elderly units at 350 Baker Street", units=150)
r("1985", 247, 5, "1985", "355 Buena Vista East", "355", "BUENA VISTA", "AVE",
  "Converted from institutional use into 136 condominiums, certified complete in 1985.",
  "136 condominium units at 355 Buena Vista East", units=136)
r("1985", 247, 5, "1985", "2040 Sutter Street", "2040", "SUTTER", "ST",
  "Completed in 1985 as 68 condominiums.", "68 condominiums at 2040 Sutter Street", units=68)
for a, n, st, t, u in [("823 Franklin Street", "823", "FRANKLIN", "ST", 85), ("1205 14tn Avenue", "1205", "14TH", "AVE", 15),
                       ("1200 Clayton Street", "1200", "CLAYTON", "ST", 13)]:
    r("1985", 247, 5, "1985", a, n, st, t,
      f"A {u}-unit residential building here was certified complete in 1985.", f"{u} units at {a}", units=u)
r("1985", 250, 7, "1985", "36 Hoff", "36", "HOFF", "ST",
  "Completed in 1985 as 28 units of publicly assisted housing.", "28 units at 36 Hoff", units=28)
r("1985", 250, 7, "1985", "798 Monterey Blvd.", "798", "MONTEREY", "BLVD",
  "Completed in 1985 as 12 units of publicly assisted housing.", "12 units at 798 Monterey Blvd.", units=12)
# ---- 1986 report, leaf 313
for a, n, st, t, u in [("54 McAllister", "54", "MCALLISTER", "ST", 100), ("90 Bartlett", "90", "BARTLETT", "ST", 50),
                       ("1945 Washington", "1945", "WASHINGTON", "ST", 42), ("159 Jackson Street", "159", "JACKSON", "ST", 24)]:
    r("1986", 313, 9, "1986", a, n, st, t,
      f"A {u}-unit residential project here was certified complete in 1986.",
      f"Major projects certified complete included ... {u} units at {a}", units=u)
# ---- 1987 report, leaves 387 and 392
r("1987", 387, 10, "1987", "2000 Post", "2000", "POST", "ST",
  "Completed in 1987 as 304 rental apartments, 60 of them for low- and moderate-income households.",
  "Major rental projects included 304 units at 2000 Post", units=304, lower_income=60)
r("1987", 387, 10, "1987", "440 Turk Street", "440", "TURK", "ST",
  "Completed in 1987 by the San Francisco Housing Authority as 89 low-income rental units for elderly residents.",
  "89 elderly low income units at 440 Turk Street", units=89)
for a, n, st, t, u in [("1200 Van Ness", "1200", "VAN NESS", "AVE", 245), ("870 O'Farrell", "870", "OFARRELL", "ST", 190),
                       ("333 Bush", "333", "BUSH", "ST", 45), ("1700 California", "1700", "CALIFORNIA", "ST", 47)]:
    r("1987", 387, 10, "1987", a, n, st, t, f"Completed in 1987 as {u} condominiums.",
      f"Major condominium projects included {u} units at {a}", units=u)
# corners and names, 1983-86, no number
for rep, leaf, d, a, desc in [
    ("1984", 156, "1983", "Opera Plaza", "Opera Plaza's 450 units, in a Redevelopment Agency project area, were certified complete in 1983."),
    ("1984", 156, "1983", "Hunters Point Northridge Cooperative", "The 323-unit Northridge cooperative at Hunters Point was certified complete in 1983."),
    ("1984", 156, "1983", "Golden Gateway project at Davis Street", "52 units of the Golden Gateway project on Davis Street were certified complete in 1983."),
    ("1986", 313, "1986", "St. Francis Place", "St. Francis Place, 410 units, was certified complete in 1986."),
    ("1986", 313, "1986", "Mission Park", "Mission Park, 130 units, was certified complete in 1986.")]:
    r(rep, leaf, None, d, a, None, None, None, desc, a)

# ---- 1991 report, List 1, leaves 299-301 (pp. 37-39)
P = {"rep": "1991"}
r("1991", 299, 37, "1991", "201 Harrison Street", "201", "HARRISON", "ST",
  "Completed in 1991 as Baycrest Towers, 294 condominiums from studios to two-bedroom units, first offered at $150,000 to $409,000; 35 moderate-income rental units were included at market-rate prices.",
  "1. Baycrest Towers 201 Harrison Street | 1991 | 294 | 0 | 114 Studios 111 1 Bed 71 2 Bed | Condos | $150 to $172,000 ...", name="Baycrest Towers", units=294)
r("1991", 299, 37, "1991", "1123 Pierce Street", "1123", "PIERCE", "ST",
  "Completed in 1991 as Plaza West, 203 low-income family rental apartments of two to four bedrooms built by the San Francisco Housing Authority.",
  "2. Plaza West 1123 Pierce Street | 1991 | 203 | 203 | 78 2 Bed 114 3 Bed 11 4 Bed | Rental | $350 to $500 | San Francisco Housing Authority low income family rental units", name="Plaza West", units=203)
r("1991", 299, 37, "1991", "1450 Post Street", "1450", "POST", "ST",
  "Completed in 1991 as Carlisle Towers, 132 condominiums in a Redevelopment Agency project area, priced from $150,000 to $595,000.",
  "3. Carlisle Towers 1450 Post Street | 1991 | 132 | 0 | 14 Studios 91 1 Bed 17 2 Bed | Condos | $150 to $595,000 | San Francisco Redevelopment", name="Carlisle Towers", units=132)
r("1991", 299, 37, "1991", "350 Steward Street", "350", "STEUART", "ST",
  "Completed in 1991 as Hills Plaza, 67 market-rate condominiums of one to three bedrooms, priced from $260,000 to $1,080,000.",
  "4. Hills Plaza 350 Steward Street | 1991 | 67 | 0 | NA 1 Bed 2 Bed 3 Bed | Condos | $260 to $485,000 ... $445 to $1080000 | Market Rate", name="Hills Plaza", units=67, alias="STEWARD=STEUART")
r("1991", 299, 37, "1991", "1650 Jackson Street", "1650", "JACKSON", "ST",
  "Completed in 1991 as 69 market-rate condominiums, priced from $260,000 to $390,000.",
  "5. 1650 Jackson Street | 1991 | 69 | 0 | 1 Studio 36 1 Bed 32 2 Bed | Condos | $260 to $330,000 $350 to $390,000 | Market Rate", units=69)
r("1991", 299, 37, "1991", "1700 Van Ness Ave.", "1700", "VAN NESS", "AVE",
  "Completed in 1991 as 51 market-rate condominiums of one to three bedrooms, priced from $224,000 to $325,000.",
  "6. 1700 Van Ness Ave. | 1991 | 51 | 0 | 5 1 Bed 36 2 Bed 10 3 Bed | Condos | $224 to $254.000 ... $263 to $325,000 | Market Rate", units=51)
r("1991", 299, 37, "1991", "2155 Mission Street", "2155", "MISSION", "ST",
  "Completed in 1991 by a nonprofit sponsor as 48 low-income family rental apartments.",
  "7. 2155 Mission Street | 1991 | 48 | 48 | 4 Studios 12 1 Bed 24 2 Bed 8 3 Bed | Rental Family | Nonprofit Sponsor low income units", units=48)
r("1991", 300, 38, "1991", "550 South Van Ness", "550", "SOUTH VAN NESS", "AVE",
  "Completed in 1991 as 36 market-rate condominiums, priced from $110,000 to $140,000.",
  "8. 550 South Van Ness | 1991 | 36 | 0 | 32 1 Bed 4 2 Bed | Condos | $110 to $140,000 | Market Rate", units=36)
r("1991", 300, 38, "1991", "197 7th Street", "197", "07TH", "ST",
  "Completed in 1991 as 32 studio condominiums priced for moderate-income buyers, at $85,000 to $109,000.",
  "9. 197 7th Street | 1991 | 32 | 0 | 32 Studios | Condos | $85 to 109,000 | Moderate Income Market Rate", units=32)
r("1991", 300, 38, "1991", "1340 Clay Street", "1340", "CLAY", "ST",
  "Completed in 1991 as 30 market-rate condominiums.",
  "10. 1340 Clay Street | 1991 | 30 | 0 | 7 1 Bed 22 2 Bed | Condos | Market Rate", units=30)
r("1991", 300, 38, "1990", "639 Geary Street", "639", "GEARY", "ST",
  "Completed in 1990 as Geary Courtyard, 165 market-rate rental studios and one-bedroom apartments.",
  "14. Geary Courtyard 639 Geary Street | 1990 | 165 | | 126 Studios 39 1 Bed | Rental | Market rate units", name="Geary Courtyard", units=165)
r("1991", 300, 38, "1990", "601 4th Street", "601", "04TH", "ST",
  "Completed in 1990 as 85 market-rate live/work condominiums.",
  "16. 601 4th Street | 1990 | 85 | | 85 Studios | Condos | Market rate live/work units", units=85)
r("1991", 300, 38, "1990", "1483 Mason", "1483", "MASON", "ST",
  "Completed in 1990 as Pineview, 70 very-low-income rental units for elderly residents, built by a nonprofit sponsor.",
  "17. Pineview 1483 Mason | 1990 | 70 | 70 | 63 Studios | Rental Elderly | Nonprofit sponsor Very low income", name="Pineview", units=70)
r("1991", 301, 39, "1989", "300 Third Street @ Folsom", "300", "03RD", "ST",
  "Completed in 1989 as 233 market-rate condominiums in a Redevelopment Agency project area.",
  "21. 300 Third Street @ Folsom | 1989 | 233 | | 36 Studios 115 1 Bed 82 2-3 Bed | Condos | SFRA market rate unit", units=233, cross_street_name="FOLSOM")
r("1991", 301, 39, "1989", "10 Metro Place 737 Post Street", "737", "POST", "ST",
  "Completed in 1989 as Metro Place, 255 rental apartments, a third of them (84) for low-income households, built by a for-profit sponsor; rents began at $725 for a studio.",
  "22. 10 Metro Place 737 Post Street | 1989 | 255 | 84 | 148 Studios 66 1 Bed 41 2 Bed | Rental | $725 $955 $1,200 + | 33% low income units For-profit sponsor", name="Metro Place", units=255)
r("1991", 301, 39, "1989", "840 Post & Sutter", "840", "POST", "ST",
  "Completed in 1989 as 185 market-rate rental studios and one-bedroom apartments.",
  "23. 840 Post & Sutter | 1989 | 185 | | 40 Studios 120 1 bed | Rental | Market rate", units=185)
r("1991", 301, 39, "1989", "1755 Geary Blvd.", "1755", "GEARY", "BLVD",
  "Completed in 1989 as 156 rental apartments in a Redevelopment Agency project area, a fifth of them (31) for low-income households.",
  "24. 1755 Geary Blvd. | 1989 | 156 | 31 | 28 Studios 66 1 Bed 57 2 Bed 5 3 Bed | Rental | 20% low income units SFRA", units=156)
r("1991", 301, 39, "1989", "Poly High 701 Frederick", "701", "FREDERICK", "ST",
  "Completed in 1989 as Poly High, 114 family condominiums all sold to low- and moderate-income buyers at $99,000 to $147,000, built by a nonprofit sponsor.",
  "25. Poly High 701 Frederick | 1989 | 114 | 114 | 16 1 Bed 26 2 Bed 28 3 Bed | Condos Family | $99,000 to $147,000 | All low or moderate income units Nonprofit sponsor", name="Poly High", units=114)
r("1991", 301, 39, "1989", "Morgan Heights 600 Earl", "600", "EARL", "ST",
  "Completed in 1989 as Morgan Heights, 63 family condominiums for low- and moderate-income buyers, built by a nonprofit sponsor with the Redevelopment Agency.",
  "26. Morgan Heights 600 Earl | 1989 | 63 | 63 | 36 2 Bed 27 3 Bed | Condos Family | Low or moderate income Nonprofit sponsor/SFRA", name="Morgan Heights", units=63)
r("1991", 301, 39, "1989", "Coleridge Park 3333 Mission St", "3333", "MISSION", "ST",
  "Completed in 1989 as Coleridge Park, 49 very-low-income rental units for elderly residents, built by a nonprofit sponsor.",
  "27. Coleridge Park 3333 Mission St | 1989 | 49 | 49 | 2 Studios 43 1 Bed | Rental Elderly | Very low income units Nonprofit sponsor", name="Coleridge Park", units=49)
r("1991", 301, 39, "1989", "483 Valencia", "483", "VALENCIA", "ST",
  "Completed in 1989 as 20 very-low-income rental units, built by a nonprofit sponsor.",
  "28. 483 Valencia | 1989 | 20 | 20 | 1 1 Bed 2 2 Bed 17 3 Bed | Rental Elderly | Very low income units Nonprofit sponsor", units=20)
r("1991", 301, 39, "1989", "926 Fillmore", "926", "FILLMORE", "ST",
  "Completed in 1989 as 25 low-income rental units for people with disabilities, built by a nonprofit sponsor.",
  "29. 926 Fillmore | 1989 | 25 | 25 | 7 Studios 18 1 Bed | Rental-Hdcp | Low income units Nonprofit sponsor", units=25)
for leaf, page, d, a, desc in [
    (300, 38, "1991", "Fillmore Center Turk and Fillmore", "Fillmore Center, 1,113 rental apartments in a Redevelopment Agency project area, a fifth of them for low-income households, was completed in phases from 1989 to 1991."),
    (300, 38, "1990", "Bayside Village Brannan & Beale", "Bayside Village, 868 rental apartments in a Redevelopment Agency project area, a fifth of them for low-income households, was completed in phases from 1988 to 1990."),
    (300, 38, "1990", "Delancey Street 1st & Embarcadero", "Delancey Street's 177 units for its program residents were completed in 1990 with the Redevelopment Agency."),
    (300, 38, "1991", "Ocean Beach Estates Great Highway", "Ocean Beach Estates, 110 market-rate homes for sale, was completed in 1990-1991."),
    (300, 38, "1990", "Bayside Senior Broadway & Grant", "Bayside Senior, 31 very-low-income rental studios for elderly residents, was completed in 1990."),
    (300, 38, "1989", "South Beach Brannan & First St", "South Beach, 414 rental apartments in a Redevelopment Agency project area, was completed in phases from 1988 to 1989."),
    (300, 38, "1989", "Rincon Center Mission & Spear St", "Rincon Center's 320 rental apartments, with a fifth for low-income and a fifth for moderate-income households, were completed in 1989.")]:
    r("1991", leaf, page, d, a, None, None, None, desc, a)

# ---- 1993-94 report, Lists 1A and 1B, leaves 174-178 (pp. 42-46)
r("1994", 174, 42, "1994", "401 Main St. Portside", "401", "MAIN", "ST",
  "The first phase of Portside, 62 condominiums of one to three bedrooms, was completed in 1994 by the Emerald Fund; the whole project was to reach 240 units.",
  "401 Main St. Portside | Emerald Fund Group | 1994 | 62 | 0 | 26 1 bed 26 2 bed 10 3 bed | condo | 1st phase completed; total project to be 240 units", name="Portside", units=62, sponsor="Emerald Fund Group")
r("1994", 174, 42, "1994", "1388 Gough St. Post International", "1388", "GOUGH", "ST",
  "Completed in 1994 as Post International, 72 condominiums developed by SOCO Limited, priced from $290,000 to $625,000.",
  "1388 Gough St. Post International | SOCO Limited | 1994 | 72 | 0 | 4 studios 56 2 bed 8 3+ bed | condo | $290,000 to $625,000", name="Post International", units=72, sponsor="SOCO Limited")
r("1994", 174, 42, "1993", "4150 17th Street", "4150", "17TH", "ST",
  "Completed in 1993 as 33 two-bedroom condominiums.",
  "4150 17th Street | | 1993 | 33 | 0 | 33 2 bed | condo", units=33)
r("1994", 174, 42, "1992", "111 Chestnut", "111", "CHESTNUT", "ST",
  "Completed in 1992 by Lombard Plaza Partners as 102 condominiums, priced from $200,000 to $550,000.",
  "111 Chestnut | Lombard Plaza Partners | 1992 | 102 | 0 | 7 studios 38 1 bed 56 2 bed 1 3 bed | owner | $200-$300,000 $250-$550,000 $550,000", units=102, sponsor="Lombard Plaza Partners")
r("1994", 174, 42, "1992", "240 Lombard", "240", "LOMBARD", "ST",
  "Completed in 1992 by Lombard Plaza Partners as 118 rental studios and one-bedroom apartments, renting from $1,750 to $2,150.",
  "240 Lombard | Lombard Plaza Partners | 1992 | 118 | 0 | 16 studios 102 1 bed | rental | $1,750 - $2,150", units=118, sponsor="Lombard Plaza Partners")
r("1994", 174, 42, "1992", "1100 Eddy St.", "1100", "EDDY", "ST",
  "Completed in 1992 by U-2 Investments with the Redevelopment Agency as 69 owner-occupied homes of two and three bedrooms.",
  "1100 Eddy St. | U-2 Investments SFRA | 1992 | 69 | 0 | 49 2 bed 20 3 bed | owner", units=69, sponsor="U-2 Investments")
r("1994", 174, 42, "1992", "South Gardens 180 7th St.", "180", "07TH", "ST",
  "Completed in 1992 by Urban Homes as South Gardens, 28 condominiums first sold at $123,500 for one bedroom and $189,500 for two.",
  "South Gardens 180 7th St. | Urban Homes | 1992 | 28 | 0 | 16 1 bed 12 2 bed | owner | $123,500 $189,500", name="South Gardens", units=28, sponsor="Urban Homes")
r("1994", 174, 42, "1992", "Future Perfect 3-51 Bowman Ct.", "3", "BOWMAN", "CT",
  "Completed in 1992 as Future Perfect, 62 two-bedroom homes for moderate-income families, with the Redevelopment Agency.",
  "Future Perfect 3-51 Bowman Ct. | Future Perfect SFRA | 1992 | 62 | 0 | 62 2 bed | owner/ family | $178-$180 (moderate income)", rng="3-51", name="Future Perfect", units=62)
r("1994", 175, 43, "1992", "Silver-Univ. Height 633 Cambridge", "633", "CAMBRIDGE", "ST",
  "Completed in 1992 by Bridmont Associates as Silver-University Heights, 55 houses of three to five bedrooms, five of them for lower-income buyers.",
  "Silver-Univ. Height 633 Cambridge | Bridmont Associates | 1992 | 55 | 5 | 5 3 bed 30 4 bed 20 5 bed | owner | $225-$265 $380-$410", name="Silver-University Heights", units=55, sponsor="Bridmont Associates")
r("1994", 175, 43, "1992", "443 Fulton St.", "443", "FULTON", "ST",
  "Completed in 1992 by Urban Frontier Development Corp. as 22 two-bedroom condominiums, five of them inclusionary affordable units; prices ran from $230,000 to $280,000.",
  "443 Fulton St. | Urban Frontier Dev. Corp. | 1992 | 22 | 5 | 22 2 bed | owner | $230 to $280,000", units=22, sponsor="Urban Frontier Dev. Corp.")
r("1994", 175, 43, "1992", "1438 Filbert St.", "1438", "FILBERT", "ST",
  "Completed in 1992 as 12 condominiums of one and two bedrooms.",
  "1438 Filbert St. | | 1992 | 12 | | 5 1 bed 7 2 bed | owner", units=12)
r("1997", 55, 45, "1992", "271 Shipley St.", "271", "SHIPLEY", "ST",
  "Completed in 1992 as 20 owner-occupied townhomes, mostly studios.",
  "271 Shipley St. | [sponsors named] | 20 | 0 | 12 studios 2 1 bed 6 2 bed | owner/ town-homes", units=20, raw_note="sponsors are individuals and are left out")
# 1B
for leaf, page, d, a, n, st, t, desc, raw, kw in [
  (177, 45, "1994", "201 Turk St.", "201", "TURK", "ST", "Completed in 1994 by the Chinese Community Housing Corporation and A.F. Evans as 175 affordable rental apartments for families and elderly residents.",
   "201 Turk St. | Chinese Community Housing Corp./ A.F. Evans Corp. | 1994 | 175 | 12 studios 81 1 bed 45 2 bed 37 3 bed | rental/ family/ elderly 20", dict(units=175, sponsor="Chinese Community Housing Corp./A.F. Evans Corp.")),
  (177, 45, "1994", "333 Fell St.", "333", "FELL", "ST", "Completed in 1994 by BRIDGE Housing as 82 affordable rental apartments for families and elderly residents.",
   "333 Fell St. | BRIDGE Housing Corp. | 1994 | 82 | 4 studios 20 1 bed 24 2 bed 34 3 bed | rental/ family/ elderly", dict(units=82, sponsor="BRIDGE Housing Corp.")),
  (177, 45, "1994", "241 6th St. Knox Hotel", "241", "06TH", "ST", "Reopened in 1994 as the Knox Hotel, 140 single-room-occupancy units of affordable housing developed by the Tenants and Owners Development Corporation.",
   "241 6th St. Knox Hotel | Tenants & Owners Dev. Corp. | 1994 | 140 | 140 SRO's | rental/ nr Homeless | 140 @ 35% M.I.", dict(name="Knox Hotel", units=140, sponsor="TODCO")),
  (177, 45, "1994", "701 Natoma St. Canon Kip", "701", "NATOMA", "ST", "Completed in 1994 as Canon Kip, 104 single-room-occupancy units for formerly homeless people, developed by Episcopal Community Services.",
   "701 Natoma St. Canon Kip | Episcopal Community Services | 1994 | 104 | 104 SRO's | rental/ homeless | 104 @ 25% M.I.", dict(name="Canon Kip", units=104, sponsor="Episcopal Community Services")),
  (177, 45, "1994", "1303 Larkin St.", "1303", "LARKIN", "ST", "Completed in 1994 by the Chinese Community Housing Corporation as 63 affordable rental units for elderly residents, most of them single rooms.",
   "1303 Larkin St. | Chinese Community Housing Corp. | 1994 | 63 | 59 SRO's 4 1 bed | rental/ elderly", dict(units=63, sponsor="Chinese Community Housing Corp.")),
  (177, 45, "1994", "440 Valencia Plaza del Sol", "440", "VALENCIA", "ST", "Completed in 1994 as Plaza del Sol, 59 affordable family apartments of two to four bedrooms, developed by the Mission Housing Development Corporation.",
   "440 Valencia Plaza del Sol | Mission Housing Development Corp. | 1994 | 59 | 25 2 bed 29 3 bed 5 4 bed | rental/ family", dict(name="Plaza del Sol", units=59, sponsor="Mission Housing Development Corp.")),
  (177, 45, "1994", "1333 Bush St.", "1333", "BUSH", "ST", "Completed in 1994 by On Lok as 42 affordable rental studios for elderly residents.",
   "1333 Bush St. | On Lok Services | 1994 | 42 | 42 studios | rental/ elderly | 42 @ 50% M.I.", dict(units=42, sponsor="On Lok Services")),
  (177, 45, "1994", "1028 Howard St.", "1028", "HOWARD", "ST", "Completed in 1994 by Mercy Charities Housing as 30 affordable family apartments.",
   "1028 Howard St. | Mercy Charities Housing | 1994 | 30 | 5 1 bed 11 2 bed 14 3 bed | rental/ family | 30 @ 50% M.I.", dict(units=30, sponsor="Mercy Charities Housing")),
  (178, 46, "1994", "518 Minna St.", "518", "MINNA", "ST", "Completed in 1994 by Asian Inc. as 24 affordable family apartments of two and three bedrooms.",
   "518 Minna St. | Asian Inc. | 1994 | 24 | 12 2 bed 12 3 bed | rental/ family", dict(units=24, sponsor="Asian Inc.")),
  (178, 46, "1994", "1000 Market St.", "1000", "MARKET", "ST", "Reopened in 1994 as 59 single-room-occupancy units for formerly homeless people, developed by the Community Housing Partnership.",
   "1000 Market St. | Community Housing Partnership | 1994 | 59 | 59 SRO's | rental/ homeless | 59 @ 35% M.I.", dict(units=59, sponsor="Community Housing Partnership")),
  (178, 46, "1993", "111 Jones", "111", "JONES", "ST", "Completed in 1993 by Mercy Charities Housing as 108 affordable rental apartments for families and elderly residents.",
   "111 Jones | Mercy Charities Housing | 1993 | 108 | 8 studios 64 1 bed 16 2 bed 20 3 bed | rental/ families/ elderly 40", dict(units=108, sponsor="Mercy Charities Housing")),
  (178, 46, "1992", "Del Carlo Court 3330 Army St.", "3330", "CESAR CHAVEZ", "ST", "Completed in 1992 as Del Carlo Court, 25 very-low-income family apartments developed by the Mission Housing Development Corporation, when the street was still Army Street.",
   "Del Carlo Court 3330 Army St. | Mission Housing Development Corp. | 1992 | 25 | 2 1 bed 14 2 bed 5 3 bed 4 4 bed | rental/ family | very low income", dict(name="Del Carlo Court", units=25, sponsor="Mission Housing Development Corp.", alias="ARMY=CESAR CHAVEZ")),
  (178, 46, "1992", "Padre Francisco Palou 3400 16th St.", "3400", "16TH", "ST", "Completed in 1992 as Padre Francisco Palou, 18 affordable family apartments developed by Catholic Charities.",
   "Padre Francisco Palou 3400 16th St. | Catholic Charities Housing Corp. | 1992 | 18 | 10 2 bed 6 3 bed 2 4 bed | rental/ family", dict(name="Padre Francisco Palou", units=18, sponsor="Catholic Charities Housing Corp.")),
  (178, 46, "1992", "1272 S. Van Ness", "1272", "SOUTH VAN NESS", "AVE", "Completed in 1992 by Progress Apartments as 12 very-low-income rental units for a special-needs population.",
   "1272 S. Van Ness | Progress Apts., Inc. | 1992 | 12 | 11 studios 1 1 bed | rental/ sp population | very low income", dict(units=12, sponsor="Progress Apts., Inc.")),
]:
    r("1994", leaf, page, d, a, n, st, t, desc, raw, **kw)
r("1994", 178, 46, "1992", "Steam Boat Point Townsend & Emb.", None, None, None,
  "Steamboat Point, 108 affordable family apartments developed by BRIDGE Housing with the Redevelopment Agency, was completed in 1992.",
  "Steam Boat Point Townsend & Emb. | South Beach Family Ass., BRIDGE, SFRA | 1992 | 108")

# ---- 1997 report, Lists 1A and 1B, leaves 52-60 (pp. 42-50); 1993-1997 completions
LW = "live/work"
for leaf, page, d, a, n, st, t, rng, desc, raw, kw in [
  (52, 42, "1997", "25 Lucerne (727 Brannan)", "25", "LUCERNE", "ST", None, "Completed in 1997 as 20 live/work units for sale.", "25 Lucerne (727 Brannan) | 20 | ** | 20 Live/ work | Owner", dict(units=20, address_note_as_recorded="727 BRANNAN ST")),
  (52, 42, "1997", "1 Clarence Place", "1", "CLARENCE", "PL", None, "Completed in 1997 as 18 live/work units for sale.", "1 Clarence Place | 18 | 0 | 18 Live/ work | Owner", dict(units=18)),
  (52, 42, "1997", "358 12th Street", "358", "12TH", "ST", None, "Completed in 1997 as 16 rental live/work units, two of them at below-market rents.", "358 12th Street | 16 | 2 | 16 Live/ work | Rental", dict(units=16)),
  (52, 42, "1997", "49 Zoe", "49", "ZOE", "ST", None, "Completed in 1997 by Zoe Associates as 16 live/work units, first sold at $193,750 to $250,000.", "49 Zoe | Zoe Associates | 16 | 0 | 16 Live/ work | Owner | $193,750-$250,000", dict(units=16, sponsor="Zoe Associates")),
  (52, 42, "1997", "342 Hayes", "342", "HAYES", "ST", None, "Completed in 1997 as 14 one-bedroom condominiums, one of them an inclusionary affordable unit.", "342 Hayes | 14 | 1 | 14 1 bed | Owner", dict(units=14)),
  (52, 42, "1997", "3520 Balboa", "3520", "BALBOA", "ST", None, "Completed in 1997 as 12 two-bedroom rental apartments.", "3520 Balboa | 12 | 0 | 12 2 bed | Rental", dict(units=12)),
  (52, 42, "1997", "2011 3rd Street", "2011", "03RD", "ST", None, "Completed in 1997 as 12 live/work units, first sold at $235,000 to $395,000.", "2011 3rd Street | 12 | 0 | 12 Live/ work | Owner | $235,000-$395,000", dict(units=12)),
  (52, 42, "1997", "139 Welsh", "139", "WELSH", "ST", None, "Completed in 1997 as 12 live/work units, first sold at $250,000 to $410,000.", "139 Welsh | 12 | 0 | 12 Live/ work | Owner | $250,000-$410,000", dict(units=12)),
  (52, 42, "1997", "340 6th Street", "340", "06TH", "ST", None, "Completed in 1997 as 10 live/work units for sale.", "340 6th Street | BVFB | 10 | 0 | 10 Live/ work | Owner", dict(units=10)),
  (53, 43, "1996", "350 Arkansas & 390 Arkansas", "350", "ARKANSAS", "ST", None, "Completed in 1996 as 35 condominiums of two and three bedrooms, priced from $176,000 to $338,500.", "350 Arkansas & 390 Arkansas | 18th Street Associates, [individual] | 35 | 0 | 25 2 bed 10 3 bed | owner/ condo | $176,000 - $338,500", dict(units=35, address_note_as_recorded="390 ARKANSAS ST")),
  (53, 43, "1996", "81 Lansing St.", "81", "LANSING", "ST", None, "Completed in 1996 by the Lansing Group as 33 condominiums, three of them inclusionary affordable units; prices ran from $156,000 to $319,000.", "81 Lansing St. | The Lansing Group | 33 | 3 | 32 1 bed 1 2 bed | owner/ condo | $156,000 - $319,000", dict(units=33, sponsor="The Lansing Group")),
  (53, 43, "1996", "1601 18th St.", "1601", "18TH", "ST", None, "Completed in 1996 as 30 condominiums, seven of them inclusionary affordable units; prices ran from $140,000 to $345,000.", "1601 18th St. | 18th Street Associates, [individual] | 30 | 7 | 2 studio 15 1 bed 13 2 bed | owner/ condo | $140,000 - $345,000", dict(units=30)),
  (53, 43, "1996", "346 1st St.", "346", "01ST", "ST", None, "Completed in 1996 as 29 condominiums of one and two bedrooms, priced from $171,000 to $420,000.", "346 1st St. | 346 1st Street LP | 29 | 0 | 17 1 bed 12 2 bed | owner/ condo | $171,000 - $420,000", dict(units=29)),
  (53, 43, "1996", "645 Haight St.", "645", "HAIGHT", "ST", None, "Completed in 1996 as 20 condominiums, three of them inclusionary affordable units; prices ran from $105,000 to $229,000.", "645 Haight St. | 20 | 3 | 1 studio 12 1 bed 7 2 bed | owner/ condo | $105,000 - $229,000", dict(units=20)),
  (53, 43, "1996", "125 Gilbert St.", "125", "GILBERT", "ST", None, "Completed in 1996 as 16 live/work units, first sold at $201,000 to $346,000.", "125 Gilbert St. | 16 | 0 | 16 live-work | owner | $201,000 - $346,000", dict(units=16)),
  (53, 43, "1996", "76 Brady St.", "76", "BRADY", "ST", None, "Completed in 1996 by Toarup Construction as 16 live/work units, first sold at $229,000 to $315,000.", "76 Brady St. | Toarup Construction Co. | 16 | 0 | 16 live-work | owner | $229,000 - $315,000", dict(units=16, sponsor="Toarup Construction Co.")),
  (53, 43, "1996", "610 Illinois", "610", "ILLINOIS", "ST", None, "Completed in 1996 as 15 live/work units, first sold at $205,000 to $317,000.", "610 Illinois | 15 | 0 | 15 live-work | owner | $205,000 - $317,000", dict(units=15)),
  (53, 43, "1996", "41 Boardman", "41", "BOARDMAN", "PL", None, "Completed in 1996 as 14 live/work units, one of them an inclusionary affordable unit; prices ran from $153,000 to $261,000.", "41 Boardman | 14 | 1 | 14 live-work | owner | $153,000 - $261,000", dict(units=14)),
  (53, 43, "1996", "298 Portola", "298", "PORTOLA", "DR", None, "Completed in 1996 by COMAC Investments as 12 condominiums, priced from $159,000 to $261,500.", "298 Portola | COMAC Investments | 12 | 0 | 6 1 bed 6 2 bed | owner/ condo | $159,000 - $261,500", dict(units=12, sponsor="COMAC Investments")),
  (54, 44, "1996", "68 McCoppin", "68", "MCCOPPIN", "ST", None, "Completed in 1996 by Marshmallow Corp. as 12 live/work units, first sold at $140,000 to $230,000.", "68 McCoppin | Marshmallow Corp. | 12 | 1 | 12 live-work | owner | $140,000 - $230,000", dict(units=12, sponsor="Marshmallow Corp.")),
  (54, 44, "1996", "2027 Market", "2027", "MARKET", "ST", None, "Completed in 1996 as 12 condominiums, priced from $170,000 to $275,000.", "2027 Market | 2027 Partnership | 12 | 0 | 2 1 bed 10 2 bed | owner/ condo | $170,000 - $275,000", dict(units=12)),
  (54, 44, "1996", "225 Pierce", "225", "PIERCE", "ST", None, "Completed in 1996 as 11 condominiums, priced from $150,000 to $250,000.", "225 Pierce | 11 | 0 | 4 1 bed 6 2 bed 1 3 bed | owner/ condo | $150,000 - $250,000", dict(units=11)),
  (54, 44, "1995", "600-650 Chestnut St.", "600", "CHESTNUT", "ST", "600-650", "Completed in 1995 by BA Properties as 80 condominiums priced from $165,000 to $350,000; a last phase of 37 units was to follow.", "600-650 Chestnut St. | BA Properties Inc. | 80 | 0 | 3 1 bed 54 2 bed 23 3 bed | condo | $165,000 to $350,000 a last phase will have 37 units w. 4 aff. units", dict(units=80, sponsor="BA Properties Inc.")),
  (58, 48, "1997", "Yerba Buena Commons: 401 3rd St.", "401", "03RD", "ST", None, "Completed in 1997 as Yerba Buena Commons, 257 affordable single-room-occupancy units, with the Redevelopment Agency.", "Yerba Buena Commons: 401 3rd St. | AMB Properties II/SFRA | 257 | 257 SRO | rental | 257 @ 31%-50% of M.I.", dict(name="Yerba Buena Commons", units=257)),
  (58, 48, "1997", "101 Valencia: 135 Valencia/1320 Stevenson/1246 Stevenson", "135", "VALENCIA", "ST", None, "Completed in 1997 as 101 Valencia, 72 homes for moderate-income buyers, developed by the Housing Development and Neighborhood Preservation Corporation.", "101 Valencia: 135 Valencia/1320 Stevenson/1246 Stevenson | HDNP | 72 | ... | owner", dict(name="101 Valencia", units=72, sponsor="HDNP")),
  (58, 48, "1997", "Goodwill Housing: 479 Natoma", "479", "NATOMA", "ST", None, "Completed in 1997 by Asian Inc. with the Redevelopment Agency as Goodwill Housing, 30 affordable family apartments of two to four bedrooms.", "Goodwill Housing: 479 Natoma | Asian Inc./SFRA | 30 | 15 2 bed 13 3 bed 2 4 bed | rental/ family", dict(name="Goodwill Housing", units=30, sponsor="Asian Inc.")),
  (58, 48, "1997", "Bell Mews: 1302-1350 Divisadero/1990-1996 Ellis", "1302", "DIVISADERO", "ST", "1302-1350", "Completed in 1997 as Bell Mews, 10 homes for moderate-income first-time buyers, with the Redevelopment Agency.", "Bell Mews: 1302-1350 Divisadero/1990-1996 Ellis | SFHDC/SFRA | 10 | ... | first-time home-buyers", dict(name="Bell Mews", units=10, address_note_as_recorded="1990 ELLIS ST")),
  (58, 48, "1996", "Fillmore Marketplace: 1400 Eddy St.", "1400", "EDDY", "ST", None, "Completed in 1996 by the Redevelopment Agency as Fillmore Marketplace, 120 affordable family apartments.", "Fillmore Marketplace: 1400 Eddy St. | SFRA | 120 | 29 1 bed 29 2 bed 62 3 bed | rental/ family", dict(name="Fillmore Marketplace", units=120)),
  (58, 48, "1996", "Market Heights: 211 Putnam, 291 Putnam & 1000 Tompkins", "211", "PUTNAM", "ST", None, "Completed in 1996 as Market Heights, 46 affordable family apartments developed by the Bernal Heights Housing Corporation.", "Market Heights: 211 Putnam, 291 Putnam & 1000 Tompkins | BHHC | 46 | ... | rental/ family", dict(name="Market Heights", units=46, sponsor="Bernal Heights Housing Corporation", address_note_as_recorded="1000 TOMPKINS AVE")),
  (59, 49, "1996", "587 Natoma", "587", "NATOMA", "ST", None, "Completed in 1996 by the Housing Development and Neighborhood Preservation Corporation with the Redevelopment Agency as 29 affordable family apartments.", "587 Natoma | HDNP/SFRA | 29 | 4 1 bed 9 2 bed 12 3 bed 3 4 bed 1 5 bed | rental/ families", dict(units=29, sponsor="HDNP")),
  (59, 49, "1996", "1096 Eddy St.", "1096", "EDDY", "ST", None, "Completed in 1996 by Housing for Independent People with the Redevelopment Agency as 21 affordable one-bedroom apartments for people with mental disabilities.", "1096 Eddy St. | Housing for Independent People/SFRA | 21 | 21 1 bed | rental/ mentally disabled", dict(units=21, sponsor="Housing for Independent People")),
  (59, 49, "1996", "1290 Potrero", "1290", "POTRERO", "AVE", None, "Completed in 1996 by Mission Housing with the Redevelopment Agency as 20 affordable family apartments.", "1290 Potrero | Mission Housing/SFRA | 20 | rental/ families | Units @ 80% of M.I.", dict(units=20, sponsor="Mission Housing")),
  (59, 49, "1995", "555 Ellis St.", "555", "ELLIS", "ST", None, "Completed in 1995 by Asian Neighborhood Design as 38 affordable rental units for single people and families.", "555 Ellis St. | Asian Neighborhood Design | 38 | 3 studios 6 st.+loft 10 2 bed 19 3 bed | rental/ single per. families", dict(units=38, sponsor="Asian Neighborhood Design")),
  (59, 49, "1995", "1695 18th St.", "1695", "18TH", "ST", None, "Completed in 1995 as ART ARK, 29 live/work units for artists: five affordable rentals and 24 for sale, 18 of them at affordable prices.", "1695 18th St. | [individual]/ ART ARK | 29 | 29 live-work | 5 rental/ 24 owner for artists", dict(name="ART ARK", units=29)),
  (60, 50, "1995", "1035 Folsom St.", "1035", "FOLSOM", "ST", None, "Completed in 1995 by Mercy Charities Housing as 50 affordable family apartments.", "1035 Folsom St. | Mercy Charities Housing | 50 | 3 1 bed 13 2 bed 28 3 bed 4 4 bed | rental/ family", dict(units=50, sponsor="Mercy Charities Housing")),
  (60, 50, "1995", "1101 Howard St.", "1101", "HOWARD", "ST", None, "Completed in 1995 by the Howard Street Association as 34 affordable family apartments.", "1101 Howard St. | Howard Street Association | 34 | 6 1 bed 14 2 bed 14 3 bed | rental/ family", dict(units=34, sponsor="Howard Street Association")),
]:
    r("1997", leaf, page, d, a, n, st, t, desc, raw, rng=rng, **kw)
for leaf, page, d, a, desc in [
  (59, 49, "1996", "Kiska & Ingalls Rds, Candlestick View", "Candlestick View, 38 homes for first-time buyers developed by the Housing Conservation and Development Corporation with the Redevelopment Agency, was completed in 1996."),
  (59, 49, "1996", "Hudson Ave. & Whitney Young Circle, Garnett Terrace", "Garnett Terrace, 28 detached houses for first-time buyers, was completed in 1996 with the Redevelopment Agency."),
  (59, 49, "1996", "La Salle & Whitney Young Circle/Las Villas", "Las Villas, 27 detached houses for first-time buyers, was completed in 1996 with the Redevelopment Agency.")]:
    r("1997", leaf, page, d, a, None, None, None, desc, a)

# ---- 1998 report, leaves 134, 135, 139 (pp. 46, 47, 51); 1998 completions
for leaf, page, d, a, n, st, t, rng, desc, raw, kw in [
  (134, 46, "1998", "1550 Sutter St. (Coventry Park)", "1550", "SUTTER", "ST", None, "Completed in 1998 by A.F. Evans as Coventry Park, 169 rental apartments, almost all studios; 34 were inclusionary affordable units renting at $634.", "1550 Sutter St. (Coventry Park) | A.F. Evans Company | 169 | 34 | 168 Studios | Rental | Affordable = $634", dict(name="Coventry Park", units=169, sponsor="A.F. Evans Company")),
  (134, 46, "1998", "301 Bryant/500 Delancey", "301", "BRYANT", "ST", None, "Completed in 1998 by Rincon Point Development as 38 lofts and two-bedroom homes for sale, seven of them affordable; market-rate units sold for $250,000 to $650,000.", "301 Bryant/500 Delancey | Rincon Point Development | 38 | 7 | 10 Loft 28 2 bed | Owner | Market rate units= $250,000-$650,000 Affordable units= $100,000-$215,000", dict(units=38, sponsor="Rincon Point Development", address_note_as_recorded="500 DELANCEY ST")),
  (134, 46, "1998", "3600 Fillmore St.", "3600", "FILLMORE", "ST", None, "Completed in 1998 by Pietro Partners as 33 rental apartments.", "3600 Fillmore St. | Pietro Partners | 33 | 0 | 6 1 bed 27 2 bed | Rental", dict(units=33, sponsor="Pietro Partners")),
  (134, 46, "1998", "1444 Green St.", "1444", "GREEN", "ST", None, "Completed in 1998 by Arundel Green Partners as 33 one- and two-bedroom units; the developer paid an in-lieu affordable-housing fee.", "1444 Green St. | Arundel Green Partners | 33 | In-lieu fee paid | 14 1 bed 19 2 bed", dict(units=33, sponsor="Arundel Green Partners")),
  (134, 46, "1998", "635-655 Tennessee", "635", "TENNESSEE", "ST", "635-655", "Completed in 1998 by OSA Associates as 32 live/work units.", "635-655 Tennessee | OSA Associates | 32 | 0 | 32 Live/ work", dict(units=32, sponsor="OSA Associates")),
  (134, 46, "1998", "5810 Mission St.", "5810", "MISSION", "ST", None, "Completed in 1998 as 27 condominiums, three of them inclusionary affordable units.", "5810 Mission St. | 27 | 3 | 12 1 bed 15 2 bed | Owner", dict(units=27)),
  (134, 46, "1998", "88 Guy Place", "88", "GUY", "PL", None, "Completed in 1998 as 17 rental live/work units, renting from $1,700 to $3,150.", "88 Guy Place | [individual]/ LWX Corporation | 17 | 0 | 17 Live/ work | Rental | $1,700-$3,150", dict(units=17)),
  (134, 46, "1998", "1625 Pacific Ave.", "1625", "PACIFIC", "AVE", None, "Completed in 1998 as 15 rental apartments.", "1625 Pacific Ave. | 15 | 0 | 5 1 bed 10 2 bed | Rental", dict(units=15)),
  (134, 46, "1998", "4801 Geary Blvd.", "4801", "GEARY", "BLVD", None, "Completed in 1998 by Queensway Holdings as 14 rental apartments, renting from $1,900 to $2,200.", "4801 Geary Blvd. | Queensway Holdings | 14 | 0 | 13 2 bed 1 3 bed | Rental | $1,900-$2,200", dict(units=14, sponsor="Queensway Holdings")),
  (135, 47, "1998", "646 Minna St.", "646", "MINNA", "ST", None, "Completed in 1998 as 12 live/work units.", "646 Minna St. | Minna St. Association | 12 | 0 | 12 Live/ work", dict(units=12)),
  (135, 47, "1998", "755 Tennessee", "755", "TENNESSEE", "ST", None, "Completed in 1998 as 12 live/work units, first sold at $315,000 to $425,000.", "755 Tennessee | 12 | 0 | 12 Live/ work | Owner | $315,000-$425,000", dict(units=12)),
  (135, 47, "1998", "677-679 Arguello", "677", "ARGUELLO", "BLVD", "677-679", "Completed in 1998 by the Willard Company as 10 condominiums, priced from $280,000 to $400,000.", "677-679 Arguello | Willard Company | 10 | 0 | 1 1 bed 7 2 bed 2 3 bed | Owner | $280,000-$400,000", dict(units=10, sponsor="Willard Company")),
  (135, 47, "1998", "6838 Geary Blvd.", "6838", "GEARY", "BLVD", None, "Completed in 1998 as 10 two-bedroom rental apartments.", "6838 Geary Blvd. | 10 | 0 | 10 2 bed | Rental", dict(units=10)),
  (135, 47, "1998", "1099 Mississippi", "1099", "MISSISSIPPI", "ST", None, "Completed in 1998 as 10 three-bedroom homes for sale, one of them an inclusionary affordable unit.", "1099 Mississippi | 10 | 1 | 10 3 bed | Owner", dict(units=10)),
  (135, 47, "1998", "2080 3rd St.", "2080", "03RD", "ST", None, "Completed in 1998 as 10 live/work units, first sold at $260,000 to $320,000.", "2080 3rd St. | 10 | 0 | 10 Live/ work | Owner | $260,000-$320,000", dict(units=10)),
  (139, 51, "1998", "Hayes Valley North (695 Buchanan/650 Fell/751 Hayes/645 Linden/650 Linden/500 Webster/550 Webster)", "695", "BUCHANAN", "ST", None, "Completed in 1998 by the San Francisco Housing Authority as part of Hayes Valley North, 85 family apartments on seven sites, 51 of them public housing.", "Hayes Valley North (695 Buchanan/650 Fell/751 Hayes/...) | SFHA | 85 | 48 2 bed 31 3 bed 6 4 bed | Rental/ families | 51 public housing units 34 @ 40%-60% of M.I.", dict(name="Hayes Valley North", units=85)),
  (139, 51, "1998", "670-672 Valencia St.", "670", "VALENCIA", "ST", "670-672", "Completed in 1998 by the Mission Housing Development Corporation as 50 affordable rental units for seniors.", "670-672 Valencia St. | MHDC | 50 | 24 Studio 26 1 bed | Rental/ seniors | 50 @ below 50% of M.I.", dict(units=50, sponsor="Mission Housing Development Corp.")),
  (139, 51, "1998", "Juan Pifarre/1010 South Van Ness", "1010", "SOUTH VAN NESS", "AVE", None, "Completed in 1998 as Juan Pifarre, 30 affordable family apartments developed by the Mission Housing Development Corporation.", "Juan Pifarre/1010 South Van Ness | MHDC | 30 | 10 2 bed 13 3 bed 7 4 bed | Rental/ families", dict(name="Juan Pifarre", units=30, sponsor="Mission Housing Development Corp.")),
  (139, 51, "1998", "Leland Apartments/980 Howard St.", "980", "HOWARD", "ST", None, "Completed in 1998 as the Leland Apartments, 24 affordable two-bedroom rental apartments developed by the Tenants and Owners Development Corporation.", "Leland Apartments/980 Howard St. | TODCO | 24 | 24 2 bed | Rental | 24 @ 31%-50% of M.I.", dict(name="Leland Apartments", units=24, sponsor="TODCO")),
]:
    r("1998", leaf, page, d, a, n, st, t, desc, raw, rng=rng, **kw)

def main():
    batches = {}
    for i, x in enumerate(R):
        item, label = REPORTS[x["report"]]
        b = BATCH[item]
        batches.setdefault(b, []).append(x)
    for b, rows in batches.items():
        path = f"{OUT}/{b}.json"
        old = {}
        if os.path.exists(path):
            for f in json.load(open(path))["findings"]:
                old[f["id"]] = f
        out = []
        for n, x in enumerate(rows, 1):
            item, label = REPORTS[x["report"]]
            fid = f"{b}-{n:04d}"
            loc = f"{x['report']} report" + (f", p. {x['page']}" if x["page"] else "") + f" (scan leaf {x['leaf']})"
            extra = {k: v for k, v in x["extra"].items() if k not in ("raw_note", "conflict_note", "alias")}
            extra["record_date"] = x["report"]
            if x["rng"]:
                extra["address_range_as_recorded"] = x["rng"]
            if "alias" in x["extra"]:
                extra["street_alias"] = x["extra"]["alias"]
            f = {"id": fid, "date": x["date"], "date_precision": "year",
                 "kind": "construction", "address_as_written": x["addr"]}
            if x["num"]:
                f["street_number"] = x["num"]; f["street_name"] = x["street"]
                if x["stype"]:
                    f["street_type"] = x["stype"]
            f["description"] = x["desc"]
            f["extra"] = extra
            f["citation"] = {"label": label, "url": f"https://archive.org/details/{item}/page/n{x['leaf'] - 1}",
                             "corpus_path": f"research/corpora/sf-housing-inventory/{item}.xml", "locator": loc}
            f["raw"] = {"text": x["raw"]}
            if "raw_note" in x["extra"]:
                f["raw"]["note"] = x["extra"]["raw_note"]
            if "[individual]" in x["raw"]:
                f["raw"]["note"] = "a sponsor who is a private individual is replaced by [individual]"
            f["confidence"] = "high"
            if "conflict_note" in x["extra"]:
                f["conflict"] = x["extra"]["conflict_note"]
            if fid in old and old[fid].get("address_as_written") == x["addr"]:
                f["resolution"] = old[fid]["resolution"]
                if "publish" in old[fid]:
                    f["publish"] = old[fid]["publish"]
            elif not x["num"]:
                f["resolution"] = {"status": "unresolved", "note": "The record locates the project by name or corner only, with no street number.", "checked_on": TODAY}
            else:
                f["resolution"] = {"status": "unresolved", "note": "not yet resolved", "checked_on": TODAY}
            out.append(f)
        doc_cov = dict(COVER[b]); doc_cov["mentions"] = len(out)
        doc = {"source_id": "sf-housing-inventory", "batch": b, "read_on": TODAY,
               "coverage": doc_cov, "findings": out}
        json.dump(doc, open(path, "w"), indent=1, ensure_ascii=False)
        open(path, "a").write("\n")
        print(path, len(out))

COVER = {
 "vol-1981-1987": {"unit": "reports", "examined": 4, "mentions": 52,
   "remaining": "The 1981-82 report in the volume names no completed project by address; the district tables are not read.",
   "note": "Internet Archive changesinsanfran1981sanf (450 leaves): the 1983-84, 1985, 1986 and 1987 reports' prose on major projects certified complete, read whole from the scan's text. Projects named only by place (Opera Plaza, Northridge, St. Francis Place, Mission Park) are recorded unresolved."},
 "vol-1988-1991": {"unit": "reports", "examined": 4, "mentions": 29,
   "remaining": "None for completions: the 1991 report's List 1 repeats every completion in the 1988, 1989 and 1990 lists and is the one cited. Lists 2-5 (under construction, approved, under review) are not facts about a finished building and are not taken.",
   "note": "Internet Archive changesinsanfran1988sanf: List 1 of the 1988 (leaf 40-41), 1989 (116-118), 1990 (207-208) and 1991 (299-301) reports read from the page images; the 1991 list (29 projects completed 1988-1991) is the one transcribed. Its pages are printed landscape and the scan's own text reads them as noise."},
 "vol-1992-1996": {"unit": "reports", "examined": 1, "mentions": 49,
   "remaining": "The 1992 report's list (leaves 51-54) and the 1995 and 1996 reports' lists (leaves 295-310, 405-448) are covered by the cumulative 1994 and 1997 lists and were not transcribed separately.",
   "note": "Internet Archive changesinhousing1992sanf: the 1993-94 report's Lists 1A and 1B (leaves 174-179, pp. 42-47), market-rate and affordable projects completed 1990-1994, read from the page images. Completions of 1990-1991 already in the 1991 report are not repeated."},
 "vol-1997-2000": {"unit": "reports", "examined": 2, "mentions": 82,
   "remaining": "The 1999 and 2000 reports' Lists 1A/1B (leaves 215-222, 294-302) and List 5A, live/work projects completed 1987-1999 (leaves 157-159, 236-237), are not yet transcribed; their ruled tables need reading from the page images.",
   "note": "Internet Archive housinginventory1997sanf: the 1997 report's Lists 1A and 1B (leaves 52-60, pp. 42-50) and the 1998 report's (leaves 134-142, pp. 46-54) read from the page images. Rows repeated from earlier reports are taken once, from the earliest report read."},
}

if __name__ == "__main__":
    main()
