"""One-off: put page photos cut to 4:3 back to their originals' own shape.

Reads every address/place photo from Wikimedia Commons, asks the Commons API
for the original's size, and where the committed file's shape differs from
the original's (it was cropped), downloads a 1280px rendition and writes
out/<page path>/photo.jpg scaled to a 1280px long side, JPEG q72, no EXIF,
plus report.json. Nothing in the repo is changed; the files are reviewed
before they are committed. Runs in Actions because the Commons API
rate-limits the cloud machine this was written on."""
import glob, io, json, os, sys, time, urllib.parse, urllib.request
from PIL import Image, ImageOps

UA = "know-this-place-photo-sync/1.0 (+https://github.com/nolastan/know-this-place)"
OUT = "tmp-uncrop/out"


def get(url, tries=5):
    for a in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60).read()
        except Exception as e:
            print("retry", url, e, flush=True)
            time.sleep(15 * (a + 1))
    raise RuntimeError(url)


rows = []
for f in sorted(glob.glob("san-francisco/**/data.json", recursive=True) + glob.glob("san-francisco/**/place.json", recursive=True)):
    p = json.load(open(f)).get("photo")
    if not isinstance(p, dict) or p.get("own") or p.get("contributed"):
        continue
    u = p.get("source_url") or ""
    if "commons.wikimedia.org/wiki/" not in u:
        continue
    t = urllib.parse.unquote(u.split("/wiki/", 1)[1]).replace("_", " ")
    rows.append({"f": f, "title": t, "w": p["width"], "h": p["height"], "cropped": bool(p.get("cropped"))})

info = {}
titles = sorted({r["title"] for r in rows})
for i in range(0, len(titles), 50):
    q = urllib.parse.urlencode({"action": "query", "format": "json", "formatversion": 2, "prop": "imageinfo",
                                "iiprop": "size|mime|url", "iiurlwidth": 1280, "redirects": 1,
                                "titles": "|".join(titles[i:i + 50])})
    d = json.loads(get("https://commons.wikimedia.org/w/api.php?" + q))
    norm = {n["to"]: n["from"] for n in d["query"].get("normalized", [])}
    redir = {n["to"]: n["from"] for n in d["query"].get("redirects", [])}
    for pg in d["query"]["pages"]:
        t = pg["title"]
        t = redir.get(t, t); t = norm.get(t, t)
        info[t] = pg.get("imageinfo", [None])[0]
    time.sleep(2)

report = []
for r in rows:
    ii = info.get(r["title"])
    rec = dict(r)
    if not ii:
        rec["status"] = "missing"; report.append(rec); continue
    W, H = ii["width"], ii["height"]
    rec.update(ow=W, oh=H, mime=ii.get("mime"))
    if abs(W * r["h"] - H * r["w"]) <= max(W, H) * max(r["w"], r["h"]) / 100:
        rec["status"] = "same-shape"; report.append(rec); continue
    url = ii.get("thumburl") or ii["url"]
    try:
        im = Image.open(io.BytesIO(get(url)))
        im = ImageOps.exif_transpose(im).convert("RGB")
    except Exception as e:
        rec["status"] = f"error {e}"; report.append(rec); continue
    s = min(1.0, 1280 / max(im.size))
    if s < 1:
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    d = os.path.join(OUT, os.path.dirname(r["f"]))
    os.makedirs(d, exist_ok=True)
    im.save(os.path.join(d, "photo.jpg"), "JPEG", quality=72, optimize=True, progressive=True)
    rec.update(status="uncropped", nw=im.width, nh=im.height, url=url)
    report.append(rec)
    print(rec["f"], W, H, "->", im.size, flush=True)
    time.sleep(2)

os.makedirs(OUT, exist_ok=True)
json.dump(report, open(os.path.join(OUT, "report.json"), "w"), indent=1)
from collections import Counter
print(Counter(x["status"] for x in report))
