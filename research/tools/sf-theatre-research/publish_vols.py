"""Publish the resolved findings of vols-2-20-1938-1942 onto their pages (2026-12-25).

Run once from the repo root; it refuses to add an entry twice. Then render
each touched page with scripts/seed_pages.py render <path>.
"""
import json
from pathlib import Path

R = "2026-12-25"
SRC = {
 "sf-theatre-research-opera": {"id": "sf-theatre-research-opera",
   "name": "The History of Opera in San Francisco, San Francisco Theatre Research vol. 7 (WPA, 1938) (San Francisco Public Library scan, Internet Archive sanfranciscothea19397sanf)",
   "label": "WPA San Francisco Theatre Research, Opera, 1938",
   "query": "https://archive.org/details/sanfranciscothea19397sanf", "retrieved": R},
 "sf-theatre-research-french-german": {"id": "sf-theatre-research-french-german",
   "name": "The French Theatre in San Francisco; The German Theatre in San Francisco, San Francisco Theatre Research vol. 9 (WPA, 1938) (San Francisco Public Library scan, Internet Archive sanfranciscothea19389sanf)",
   "label": "WPA San Francisco Theatre Research, French and German theatre, 1938",
   "query": "https://archive.org/details/sanfranciscothea19389sanf", "retrieved": R},
 "sf-theatre-research-italian": {"id": "sf-theatre-research-italian",
   "name": "The Italian Theatre in San Francisco, San Francisco Theatre Research vol. 10 (WPA, 1939) (San Francisco Public Library scan, Internet Archive sanfranciscothea193910sanf)",
   "label": "WPA San Francisco Theatre Research, Italian theatre, 1939",
   "query": "https://archive.org/details/sanfranciscothea193910sanf", "retrieved": R},
 "building-engineering-news-1920-09-01-n221": {"id": "building-engineering-news-1920-09-01-n221",
   "name": "Building and Engineering News, 1 September 1920",
   "label": "Building and Engineering News, San Francisco Public Library (Internet Archive)",
   "query": "https://archive.org/details/buildingengineer2010cont/page/n221/mode/1up", "retrieved": R},
 "edwards-abstract-1908-n201": {"id": "edwards-abstract-1908-n201",
   "name": "McCord's Edwards Abstract from Records, July-December 1908 volume, building contracts (San Francisco Public Library scan, page image n201)",
   "title": "Building contracts, page image n201",
   "query": "https://archive.org/details/mccords-edwards-abstract-from-records_1908-12-31_no-5169-no-5320/page/n201/mode/1up", "retrieved": R},
}

TIMELINE = {
 "san-francisco/russian-hill/washington-street/1725/data.json": [
  ("1936-12-02", "occupancy", "The Teatro Italiano, San Francisco's Italian-language art theatre, took the Greenroom Playhouse, in the building then standing here, for its 1936-37 season, opening on 2 December 1936 with Goldoni's Gli Innamorati and fixing its programme at six plays a season.", "sf-theatre-research-italian")],
 "san-francisco/chinatown/green-street/678/data.json": [
  ("1938-01-22", "event", "The Teatro Italiano staged Testoni's Il Nostro Prossimo here on 22 January 1938, a special performance in the Casa degl'Italiani to benefit the Doposcuola G. Martini, an Italian after-school.", "sf-theatre-research-italian"),
  ("1938", "occupancy", "With North Beach's Italian playhouses lost to cinema and burlesque, the actor Oreste Seragnoli's Compagnia Comico-Drammatica Italiana, the neighbourhood's popular Italian-language company, was by 1938 playing to a steady audience in the Fugazi Hall auditorium.", "sf-theatre-research-italian")],
 "san-francisco/nob-hill/van-ness-avenue/1300/data.json": [
  ("1937-04", "event", "Oreste Seragnoli's Italian-language company played the Scottish Rite auditorium here in April 1937 with Aldo Aldi's three-act satire Il Negus alla Lega delle Nazioni, and came back on 22 May 1938 with Bellotti's new drama Il Figlio del Peccato.", "sf-theatre-research-italian")],
 "san-francisco/mission/mariposa-street/2424/data.json": [
  ("1937-09", "event", "Oreste Seragnoli's Italian-language company performed in the Verdi Club auditorium in September 1937, with Pilotto's Il Buon Cappellano and Bini's La Balia per Forza.", "sf-theatre-research-italian")],
 "san-francisco/tenderloin/polk-street/601/data.json": [
  ("1938", "occupancy", "In 1938 the city's five German singing societies, some 1,000 singers under Frederick Schiller, rehearsed in California Hall four nights a week, and one German lodge or another held a festival, masked ball, folk dance or concert in the hall every week.", "sf-theatre-research-french-german")],
 "san-francisco/nob-hill/sutter-street/601/data.json": [
  ("1934", "occupancy", "The Teatro Italiano, Mimi Aguglia's company, moved out of North Beach to the Community Playhouse here (609 Sutter) for its 1934-35 season, selling subscriptions to six plays rather than playing at popular prices.", "sf-theatre-research-italian")],
 "san-francisco/nob-hill/washington-and-hyde-mini-park/place.json": [
  ("1908-08-24", "building contract", "James H. Hjul contracted to put up a two-storey and basement frame house on this lot, at $5,250, to the design of Wright, Rushforth & Cahill; the house no longer stands.", "edwards-abstract-1908-n201"),
  ("1920-09-01", "alteration", "Additions and alterations turned the house then standing here into a dwelling and music studio, at $1,250, to the design of Fabre and Thayer.", "building-engineering-news-1920-09-01-n221"),
  ("1921", "occupancy", "The house then on this lot became the home of André Ferrier, a French actor and producer who had come to San Francisco with a stranded Paris opera company in 1911. In its basement he built, largely by hand, the Théâtre d'Art Français, later the Gaîté Française, with stage, auditorium, dressing rooms and workshop; in 1938 it was the only French theatre in the United States with a building of its own.", "sf-theatre-research-french-german")],
}
RESIDENTS = {
 "san-francisco/nob-hill/hyde-street/2111/data.json": [
  {"name": "William H. 'Doc' Leahy (1863–1936)", "period": "until 1936",
   "detail": "William H. 'Doc' Leahy, manager of the Tivoli Opera House from 1893, who built two Tivolis, brought Tetrazzini to San Francisco and gave the first American Pagliacci, lived here and died at home on 28 May 1936.",
   "source": "sf-theatre-research-opera"}],
}

def indent_of(text):
    """Keep each file's own indentation, so the diff is the entries alone."""
    line = text.split("\n", 2)[1]
    return len(line) - len(line.lstrip(" ")) or 2


def add_source(d, sid):
    if not any(s["id"] == sid for s in d["sources"]):
        d["sources"].append(SRC[sid])

for path, rows in TIMELINE.items():
    p = Path(path); t = p.read_text(); d = json.loads(t)
    hr = d.setdefault("historical_record", [])
    for date, kind, desc, sid in rows:
        if any(e.get("description") == desc for e in hr):
            continue
        hr.append({"date": date, "kind": kind, "description": desc, "source": sid})
        add_source(d, sid)
    p.write_text(json.dumps(d, indent=indent_of(t), ensure_ascii=False) + ("\n" if t.endswith("\n") else ""))
for path, rows in RESIDENTS.items():
    p = Path(path); t = p.read_text(); d = json.loads(t)
    nr = d.setdefault("notable_residents", [])
    for r in rows:
        if not any(x.get("name") == r["name"] for x in nr):
            nr.append(r); add_source(d, r["source"])
    p.write_text(json.dumps(d, indent=indent_of(t), ensure_ascii=False) + ("\n" if t.endswith("\n") else ""))
