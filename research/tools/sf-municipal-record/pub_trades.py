#!/usr/bin/env python3
"""Put the resolved trade permits on their pages and mark them published.

    python3 research/tools/sf-municipal-record/pub_trades.py research/findings/sf-municipal-record/trades-1910-1925.json <PR>

One `historical_record` entry per resolved finding, and the issue's source
entry on the page if it is not there yet. Re-running skips an entry the page
already carries.
"""
import json, os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import pagejson  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
LABEL = ("Municipal Record, weekly of the City and County of San Francisco, "
         "San Francisco Public Library (Internet Archive)")
RETRIEVED = "2026-12-26"


def main():
    path, pr = sys.argv[1], sys.argv[2]
    d = json.load(open(path))
    pages = []
    for f in d["findings"]:
        res = f["resolution"]
        if res.get("status") != "resolved":
            continue
        page = os.path.join(REPO, res["path"].strip("/"), "data.json")
        data, fmt = pagejson.load(page)
        sid = f"sf-municipal-record-{f['date']}"
        hr = data.setdefault("historical_record", [])
        entry = {"date": f["date"], "kind": "occupancy", "description": f["description"], "source": sid}
        if not any(e.get("source") == sid and e.get("description") == f["description"] for e in hr):
            hr.append(entry)
        if not any(s.get("id") == sid for s in data.setdefault("sources", [])):
            data["sources"].append({"id": sid, "name": f["citation"]["label"], "label": LABEL,
                                    "query": f["citation"]["url"], "retrieved": RETRIEVED})
        pagejson.save(page, data, fmt)
        f["publish"] = {"status": "published", "pr": str(pr)}
        pages.append(res["path"].strip("/"))
    for f in d["findings"]:
        if f["resolution"].get("status") == "resolved" and "publish" not in f:
            f["publish"] = {"status": "pending"}
    json.dump(d, open(path, "w"), indent=1, ensure_ascii=False)
    open(path, "a").write("\n")
    print("\n".join(sorted(set(pages))))


if __name__ == "__main__":
    main()
