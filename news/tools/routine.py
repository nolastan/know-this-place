#!/usr/bin/env python3
"""The whole news run, unattended, on this machine. Stdlib only (plus git and gh).

    python3 news/tools/routine.py run              # one full run, now
    python3 news/tools/routine.py run --no-push    # everything but the push and the PR
    python3 news/tools/routine.py install --hour 7 # a daily launchd agent (macOS)
    python3 news/tools/routine.py backfill --stop-at 06:30   # the archive backlog
    python3 news/tools/routine.py install --backlog          # ...nightly, 01:00 to 06:30
    python3 news/tools/routine.py backfill --continuous      # ...until you stop it
    python3 news/tools/routine.py stop                       # stop it after this window
    python3 news/tools/routine.py start [--daily]            # either, in the background
    python3 news/tools/routine.py status [--json] [--pr]     # what is running, and where
    python3 news/tools/routine.py uninstall [--backlog]

A run is the /news skill's ladder done by scripts, each stage its own process
and each model call its own request:

  1. branch   continue on the open news PR (branch `news/…` or title
              `news: <date>`), merging main in; else `news/<today>` off main.
              If that PR merges while the run is going, the run moves its
              work to a fresh `news/<today>-n` and opens a PR for it
  2. drain    extract any queue file a previous run left on disk
  3. poll     poll.py poll; commit + push the queue and cursors at once
  4. extract  extract_ollama.py on today's queue; commit + push the items
  5. publish  publish.py all: resolve, manifest, seed, entries, grid
  6. check    build_site.py, research check --index, research check,
              news check, validate.py
  7. clean    delete each drained queue (a queue keeps only items whose
              extraction failed), commit, push, open or update the PR

It refuses to start on a dirty working tree, never pushes to main, and returns
the checkout to the branch it found; when that is main, it fast-forwards main
to origin/main, so a merged change to these tools reaches the next launch (and
a continuous backlog restarts itself as the new version between passes).

The daily run (`install --hour 7`) and the continuous backlog share one lock.
A daily run that finds the backlog mid-window waits (up to --lock-wait, 6 hours)
and leaves a flag; the backlog finishes that window, starts no other, and lets
the daily run in before its next pass.
"""
from __future__ import annotations

import argparse
import fcntl
import json
import os
import plistlib
import re
import subprocess
import sys
import time
from datetime import date, datetime
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
NEWS = TOOLS.parent
REPO = NEWS.parent
STATE = REPO / ".cache" / "news-routine"
LABEL = "place.knowthis.news"
PREVIEW = "https://deploy-preview-{n}--knowthisplace.netlify.app{path}"
MERGEABLE_CONFLICTS = re.compile(r"^(corpus\.jsonl|.*/index\.md)$")

sys.path.insert(0, str(TOOLS))


class Stop(Exception):
    """A reason to end the run, said plainly."""


RUN_LOG = STATE / "routine.log"     # every run's own lines, whoever started it
RUN_LOG_MAX = 2_000_000


def log(msg: str) -> None:
    now = datetime.now()
    print(f"[{now.strftime('%H:%M:%S')}] {msg}", flush=True)
    # The same line, dated, in one file every run shares, so a status view
    # (`routine.py status`, the desktop app) can show what is happening
    # whether the run was started by launchd, by `start` or in a Terminal.
    try:
        STATE.mkdir(parents=True, exist_ok=True)
        if RUN_LOG.exists() and RUN_LOG.stat().st_size > RUN_LOG_MAX:
            RUN_LOG.replace(RUN_LOG.with_suffix(".log.1"))
        with open(RUN_LOG, "a", encoding="utf-8") as fh:
            fh.write(f"{now.strftime('%Y-%m-%d %H:%M:%S')} [{os.getpid()}] {msg}\n")
    except OSError:
        pass


def sh(*cmd: str, check: bool = True, capture: bool = False) -> subprocess.CompletedProcess:
    log("$ " + " ".join(cmd))
    proc = subprocess.run(cmd, cwd=REPO, text=True,
                          capture_output=capture)
    if check and proc.returncode != 0:
        raise Stop(f"`{' '.join(cmd)}` failed ({proc.returncode})"
                   + (f": {proc.stderr.strip()[-400:]}" if capture and proc.stderr else ""))
    return proc


def git(*a: str, **k) -> str:
    return sh("git", *a, capture=True, **k).stdout.strip()


def py(*a: str, check: bool = True) -> subprocess.CompletedProcess:
    return sh(sys.executable, *a, check=check)


# The paths a run writes and commits. Anything else in the tree (a tool's own
# settings directory, say) is not a run's business and does not stop one.
OWNED = ("news/", "research/", "san-francisco/", "corpus.jsonl", "index.html")


def dirty() -> list[str]:
    """Changes that would stop a run: anything tracked, or untracked under a
    path the run itself writes."""
    out = []
    for line in git("status", "--porcelain").splitlines():
        code, path = line[:2], line[3:]
        if code == "??" and not path.startswith(OWNED):
            continue
        out.append(line)
    return out


# --------------------------------------------------------------------------- #
# Branch and PR
# --------------------------------------------------------------------------- #

def open_news_pr() -> dict | None:
    """The open news PR, recognised by branch or title as the skill says."""
    out = sh("gh", "pr", "list", "--state", "open", "--base", "main", "--limit", "50",
             "--json", "number,title,headRefName,url,body", capture=True).stdout
    for pr in json.loads(out or "[]"):
        if pr["headRefName"].startswith("news/") or \
                re.match(r"^news: \d{4}-\d{2}-\d{2}", pr["title"]):
            return pr
    return None


def fetch(branch: str) -> None:
    """Fetch one branch into its remote-tracking ref. A plain `git fetch origin
    <branch>` only fills FETCH_HEAD in a single-branch clone (whose refspec
    names main alone), and the merge of origin/<branch> after it then fails."""
    sh("git", "fetch", "origin", f"+refs/heads/{branch}:refs/remotes/origin/{branch}")


def merge_main() -> None:
    """Merge origin/main in. The two generated files that can conflict are
    rebuilt, never hand-merged: take main's side; the build rewrites them."""
    if sh("git", "merge", "--no-edit", "origin/main", check=False).returncode == 0:
        return
    conflicted = git("diff", "--name-only", "--diff-filter=U").splitlines()
    other = [f for f in conflicted if not MERGEABLE_CONFLICTS.match(f)]
    if other:
        sh("git", "merge", "--abort", check=False)
        raise Stop("merging main conflicts in files a script should not resolve: "
                   + ", ".join(other))
    sh("git", "checkout", "--theirs", "--", *conflicted)
    sh("git", "add", "--", *conflicted)
    sh("git", "commit", "--no-edit")


def pr_state(number: int) -> str:
    """OPEN, MERGED or CLOSED, as GitHub has it now."""
    return sh("gh", "pr", "view", str(number), "--json", "state", "--jq", ".state",
              capture=True).stdout.strip()


def free_branch(today: str) -> str:
    """The first `news/<today>[-n]` that is neither on origin nor local."""
    head, n = f"news/{today}", 1
    while sh("git", "ls-remote", "--exit-code", "--heads", "origin", head,
             check=False, capture=True).returncode == 0 or \
            sh("git", "rev-parse", "--verify", "--quiet", f"refs/heads/{head}",
               check=False, capture=True).returncode == 0:
        n += 1
        head = f"news/{today}-{n}"
    return head


def still_open(where: dict, today: str, push: bool) -> None:
    """A backfill pass runs for hours on the branch it took at the start. If
    its PR is merged meanwhile, everything pushed after that lands on a merged
    branch that no PR will ever carry (PR #965 merged at 15:31 and the pass
    went on pushing to news/2026-12-11-5 until 17:16). So before each window
    and before the PR step, look: if the PR has merged, move the work to a new
    branch cut from HEAD, so the commits main lacks go with it; the next PR
    step opens a PR for it. A PR closed without merging stops the run: someone
    decided against that work, and a script should not carry it on."""
    pr = where.get("pr")
    if not (push and pr):
        return
    state = pr_state(pr["number"])
    if state == "OPEN":
        return
    if state != "MERGED":
        raise Stop(f"PR #{pr['number']} was closed without merging; the work since "
                   f"is committed on {where['branch']} for a human to look at")
    fetch("main")
    head = free_branch(today)
    sh("git", "checkout", "--no-track", "-b", head)
    merge_main()
    # Push it now. The commits it carries were made before the move, so no
    # later commit_push may come to push them, and `gh pr create` refuses a
    # head that is not on origin ("Head ref must be a branch", 18 Dec): the
    # pass stopped, and the next run cut a fresh branch from main, without them.
    push_branch(head)
    log(f"PR #{pr['number']} merged during this run; carrying on as {head}")
    where["branch"], where["pr"] = head, None


def prune_orphan_pages() -> None:
    """A branch switch deletes a page's data.json when the new branch lacks
    it, but leaves its rendered index.html, which is gitignored, so the next
    validate fails on a page nobody has (150 Greenwich, 12 Dec). A generated
    index.html in a directory with no tracked file of its own is such an
    orphan; the build rewrites every real page right after this, so removing
    one is safe."""
    tracked = {os.path.dirname(f) for f in
               git("ls-files", "--", "san-francisco").splitlines()}
    for f in git("ls-files", "--others", "--ignored", "--exclude-standard",
                 "--", "san-francisco").splitlines():
        if os.path.basename(f) == "index.html" and os.path.dirname(f) not in tracked:
            (REPO / f).unlink(missing_ok=True)
            try:
                (REPO / f).parent.rmdir()
            except OSError:
                pass
            log(f"removed {f}: no page on this branch")


def take_branch(today: str, push: bool, base: str = "origin/main") -> tuple[str, dict | None]:
    fetch("main")
    pr = open_news_pr() if push else None
    if pr:
        head = pr["headRefName"]
        fetch(head)
        if sh("git", "rev-parse", "--verify", "--quiet", f"refs/heads/{head}",
              check=False, capture=True).returncode == 0:
            sh("git", "checkout", head)
            sh("git", "merge", "--no-edit", f"origin/{head}")
        else:
            sh("git", "checkout", "-b", head, f"origin/{head}")
        log(f"continuing on PR #{pr['number']} ({head})")
    else:
        head, n = f"news/{today}", 1
        while True:
            on_remote = sh("git", "ls-remote", "--exit-code", "--heads", "origin", head,
                           check=False, capture=True).returncode == 0
            if on_remote and push:
                # A run that stopped before opening its PR left this branch with
                # read work on it. Carry on there rather than strand it.
                fetch(head)
                if sh("git", "merge-base", "--is-ancestor", f"origin/{head}", "origin/main",
                      check=False).returncode != 0:
                    sh("git", "checkout", "-B", head, f"origin/{head}")
                    log(f"continuing on {head}, which a stopped run left without a PR")
                    break
            elif not on_remote:
                if sh("git", "rev-parse", "--verify", "--quiet", f"refs/heads/{head}",
                      check=False, capture=True).returncode != 0:
                    sh("git", "checkout", "--no-track", "-b", head, base)
                    log(f"no news PR open; new branch {head}")
                    break
                if push and git("rev-list", "--count", f"origin/main..refs/heads/{head}") != "0":
                    # Only here: a run moved its work to this branch and stopped
                    # before pushing it. Carry on there and push it, rather than
                    # skip to a new name and leave the work behind.
                    sh("git", "checkout", head)
                    push_branch(head)
                    log(f"continuing on {head}, which a stopped run left unpushed")
                    break
            n += 1
            head = f"news/{today}-{n}"
    merge_main()
    prune_orphan_pages()
    return head, pr


def push_branch(branch: str) -> None:
    if branch in ("main", "master"):
        raise Stop("refusing to push to main")
    for attempt in range(4):
        if sh("git", "push", "-u", "origin", branch, check=False).returncode == 0:
            return
        time.sleep(2 ** (attempt + 1))
    raise Stop(f"push to {branch} failed four times")


def commit_push(msg: str, branch: str, push: bool) -> bool:
    sh("git", "add", "-A", "--", "news", "research", "san-francisco", "corpus.jsonl",
       "index.html", check=False)
    if sh("git", "diff", "--cached", "--quiet", check=False).returncode == 0:
        return False
    sh("git", "commit", "-m", msg)
    if push:
        push_branch(branch)
    return True


# --------------------------------------------------------------------------- #
# Queues, extraction, counts
# --------------------------------------------------------------------------- #

def queues() -> list[Path]:
    return sorted((NEWS / "queue").glob("*.json"))


def queue_items(q: Path) -> list[dict]:
    return json.loads(q.read_text(encoding="utf-8")).get("items", [])


MAX_ATTEMPTS = 3


def requeue(q: Path, failed: list[dict]) -> list[dict]:
    """Keep the items whose extraction failed queued, and give up on one after
    MAX_ATTEMPTS: it moves to the queue's `skipped` with the reason, which is
    the module's record that a story was considered, so no run pays for it
    again. Returns what is still queued; the file is deleted if nothing is."""
    data = json.loads(q.read_text(encoding="utf-8"))
    keep = []
    for item in failed:
        if item.pop("untried", False):   # the model was down, not this story
            keep.append(item)
            continue
        item["extract_attempts"] = (item.get("extract_attempts") or 0) + 1
        if item["extract_attempts"] >= MAX_ATTEMPTS:
            data.setdefault("skipped", []).append(
                {k: item[k] for k in ("feed", "title", "url") if k in item}
                | {"reason": f"extraction failed {MAX_ATTEMPTS} times (the local model "
                             "timed out or erred on every read)"})
            log(f"{q.name}: giving up on {item.get('title', item.get('url'))!r} "
                f"after {MAX_ATTEMPTS} failed reads")
        else:
            keep.append(item)
    data["items"] = keep
    q.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if not keep:
        q.unlink()
    return keep


def free_batch(today: str) -> str:  # noqa: D401 — `today` may be any base name
    """Today's batch name, suffixed if a batch of that name already exists —
    extract_ollama.py writes items/<feed>/<batch>.json and would overwrite it."""
    batch, n = today, 1
    while list((NEWS / "items").glob(f"*/{batch}.json")):
        n += 1
        batch = f"{today}-{n}"
    return batch


def extract(q: Path, today: str, args, base: str | None = None, *, branch: str,
            push: bool, queue: Path | None = None) -> tuple[str, list[dict]]:
    """Read a queue file into a new batch. If the model stops answering part
    way (extract_ollama.py exits 3), keep what was read, put the rest back on
    `queue` (default `q`) without spending their attempts, commit, and stop:
    every later story would only wait out its timeout too."""
    batch = free_batch(base or today)
    failed_out = STATE / f"failed-{batch}.json"
    STATE.mkdir(parents=True, exist_ok=True)
    rc = py("news/tools/extract_ollama.py", str(q.relative_to(REPO)), "--model", args.model,
            "--batch", batch, "--read-on", today, "--quiet", "--skip-check",
            "--failed-out", str(failed_out), check=False).returncode
    failed = json.loads(failed_out.read_text(encoding="utf-8")) if failed_out.exists() else []
    if rc == 3:
        requeue(queue or q, failed)
        commit_push(f"news: read part of {(queue or q).name} into {batch}; the model "
                    "stopped answering", branch, push)
        raise Stop(f"Ollama stopped answering part way through {(queue or q).name}; "
                   "what was read is committed and the rest stays queued. Restart "
                   "the Ollama app.")
    if rc != 0:
        raise Stop(f"`extract_ollama.py {q.name}` failed ({rc})")
    return batch, failed


def cursor_totals() -> tuple[int, int]:
    path = NEWS / "state" / "cursors.json"
    if not path.exists():
        return 0, 0
    feeds = json.loads(path.read_text(encoding="utf-8")).get("feeds", {})
    return (sum(c.get("considered") or 0 for c in feeds.values()),
            sum(c.get("queued") or 0 for c in feeds.values()))


def batch_findings(batches: list[str]) -> list[tuple[Path, dict]]:
    out = []
    for b in batches:
        for p in sorted((NEWS / "items").glob(f"*/{b}.json")):
            for f in json.loads(p.read_text(encoding="utf-8")).get("findings", []):
                out.append((p, f))
    return out


def examined(batches: list[str]) -> int:
    n = 0
    for b in batches:
        for p in (NEWS / "items").glob(f"*/{b}.json"):
            n += (json.loads(p.read_text(encoding="utf-8")).get("coverage") or {}) \
                .get("examined") or 0
    return n


# --------------------------------------------------------------------------- #
# The PR's words
# --------------------------------------------------------------------------- #

def page_label(path: str) -> str:
    try:
        rec = json.loads((REPO / path.strip("/") / "data.json").read_text(encoding="utf-8"))
        return rec["address"].split(",")[0]
    except (OSError, ValueError, KeyError):
        return path


def run_report(today: str, args, counts: dict, published: list[dict],
               held: list[dict], checks: dict, pr_number: int | None) -> str:
    lines = [f"<!-- news-routine {today} -->",
             f"## Local run, {today}",
             "",
             f"Run by `news/tools/routine.py` on this Mac with `{args.model}`.",
             "",
             "| considered | queued | read | found | seeded | published | pending |",
             "|---:|---:|---:|---:|---:|---:|---:|",
             "| " + " | ".join(str(counts[k]) for k in
                              ("considered", "queued", "read", "found", "seeded",
                               "published", "pending")) + " |",
             ""]
    if published:
        lines.append("**Published**")
        for f in published:
            lines.append(f"- {page_label(f['resolution']['path'])}: "
                         f"[{f['citation']['label']}]({f['citation']['url']})")
        lines.append("")
    if held:
        lines.append("**Pending, and what blocks each**")
        for f in held:
            lines.append(f"- {f['address_as_written']} — {f['publish']['note']}")
        lines.append("")
    if pr_number and published:
        lines.append("**On the deploy preview**")
        seen = []
        for f in published:
            path = f["resolution"]["path"]
            if path not in seen:
                seen.append(path)
        for path in seen[:6]:
            lines.append(f"- [{page_label(path)}]({PREVIEW.format(n=pr_number, path=path)})")
        lines.append("")
    lines.append("Checks: " + ", ".join(f"{k} {'✓' if ok else '✗'}" for k, ok in checks.items()))
    return "\n".join(lines) + "\n"


def title_for(today: str, published: list[dict], existing: str | None) -> str:
    labels = []
    for f in published:
        lab = page_label(f["resolution"]["path"])
        if lab not in labels:
            labels.append(lab)
    if existing:
        new = [x for x in labels if x not in existing]
        title = existing + (", " + ", ".join(new) if new else "")
    else:
        title = f"news: {today} — " + (", ".join(labels) if labels else "queue drained, nothing published")
    return title if len(title) <= 160 else title[:157].rstrip(", ") + "…"


def stamp_pr(url: str, batches: list[str]) -> None:
    """publish.pr on every finding this run published."""
    for b in batches:
        for p in sorted((NEWS / "items").glob(f"*/{b}.json")):
            doc = json.loads(p.read_text(encoding="utf-8"))
            changed = False
            for f in doc.get("findings", []):
                pub = f.get("publish") or {}
                if pub.get("status") == "published" and not pub.get("pr"):
                    pub["pr"] = url
                    changed = True
            if changed:
                p.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n",
                             encoding="utf-8")


# --------------------------------------------------------------------------- #
# The run
# --------------------------------------------------------------------------- #

STOP_FILE = STATE / "stop"          # `routine.py stop` asks a backlog run to stop
WAITING_FILE = STATE / "daily-waiting"  # a daily run waiting asks the backlog to yield
WINDOW_FILE = STATE / "window.json"     # the backlog window being walked, for `status`
PROCS = STATE / "procs"                 # <pid>.json for each live run, for `status`


def take_lock(wait_minutes: int, daily: bool = False):
    """One run at a time. The daily run waits for a backlog run to reach its
    stopping point rather than giving up on the day; while it waits it leaves
    WAITING_FILE, and a backlog run starts no new window while that is there."""
    STATE.mkdir(parents=True, exist_ok=True)
    lock = open(STATE / "lock", "w")
    deadline = time.time() + wait_minutes * 60
    try:
        while True:
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
                return lock
            except OSError:
                if time.time() >= deadline:
                    raise Stop("another routine run holds the lock")
                if daily:
                    WAITING_FILE.touch()
                log("another run holds the lock; waiting")
                time.sleep(60)
    finally:
        if daily:
            WAITING_FILE.unlink(missing_ok=True)


# --------------------------------------------------------------------------- #
# The backlog: one archive window at a time, newest first
# --------------------------------------------------------------------------- #

# Where the addresses are, best first (PIPELINE.md → Backfill). A feed not named
# here comes after these, in register order.
YIELD = ["sfyimby", "the-registry", "mission-local", "sf-standard", "the-voice-sf",
         "sf-examiner", "sf-examiner-social", "sf-chronicle"]


def first_polled(fid: str) -> date | None:
    """The first day the daily run read this feed: its earliest dated items file.
    (The checkout may be shallow, so git history cannot say.) The daily poll's
    first run reached two weeks behind that; the backlog is everything before."""
    days = sorted(p.stem for p in (NEWS / "items" / fid).glob("*.json")
                  if re.fullmatch(r"\d{4}-\d{2}-\d{2}", p.stem))
    return date.fromisoformat(days[0]) if days else None


def next_window(fid: str, cursor: dict, floor: date, today: date) -> tuple[str, str] | None:
    """The calendar month just behind everything this feed has been read to."""
    from datetime import timedelta
    wins = (cursor.get("backfill") or {}).get("windows") or []
    if wins:
        earliest = min(wins, key=lambda w: w["from"])
        if earliest.get("listed") == 0:
            return None                     # the archive ran out there
        end = date.fromisoformat(earliest["from"]) - timedelta(days=1)
    else:
        end = (first_polled(fid) or today) - timedelta(days=15)
    since = end.replace(day=1)
    if (end - since).days < 7:              # a stub of a month: take the 31 days instead
        since = end - timedelta(days=30)
    if end < floor:
        return None
    return since.isoformat(), end.isoformat()


def pick_window(only: list[str], floor: date, today: date) -> tuple[str, str, str] | None:
    feeds = json.loads((NEWS / "feeds.json").read_text(encoding="utf-8"))["feeds"]
    path = NEWS / "state" / "cursors.json"
    cursors = json.loads(path.read_text(encoding="utf-8")).get("feeds", {}) \
        if path.exists() else {}
    order = {fid: i for i, fid in enumerate(YIELD)}
    best = None
    for i, feed in enumerate(feeds):
        fid = feed["id"]
        if not feed.get("backfill") or feed.get("access") != "open" or \
                (only and fid not in only):
            continue
        w = next_window(fid, cursors.get(fid) or {}, floor, today)
        if not w:
            continue
        # Newest window first, so the timeline fills backwards evenly; between
        # feeds at the same month, the higher-yield one.
        key = (w[1][:7], -order.get(fid, len(YIELD) + i))
        if best is None or key > best[0]:
            best = (key, fid, *w)
    return best[1:] if best else None


def stop_time(hhmm: str | None) -> datetime | None:
    if not hhmm:
        return None
    from datetime import timedelta
    h, m = (int(x) for x in hhmm.split(":"))
    now = datetime.now()
    t = now.replace(hour=h, minute=m, second=0, microsecond=0)
    return t if t > now else t + timedelta(days=1)


def backlog(args, today: str, where: dict, push: bool, batches: list[str],
            leftover: dict) -> None:
    """Window after window: list, screen, commit, read, publish, commit, drain —
    the whole of one before the next is listed, as PIPELINE.md → "Batch it" asks."""
    stop = stop_time(args.stop_at)
    floor = date.fromisoformat(args.floor)
    done = 0
    while done < args.windows:
        if stop and datetime.now() >= stop:
            log(f"stopping: it is past {args.stop_at}")
            break
        if STOP_FILE.exists():
            log("stopping: asked to by `routine.py stop`")
            break
        if WAITING_FILE.exists():
            log("stopping this pass: the daily run is waiting for the lock")
            break
        still_open(where, today, push)
        branch = where["branch"]
        w = pick_window(args.feed, floor, date.fromisoformat(today))
        if not w:
            log("backlog: no window left to walk for these feeds")
            break
        fid, since, until = w
        WINDOW_FILE.write_text(json.dumps({
            "feed": fid, "since": since, "until": until, "pid": os.getpid(),
            "started": datetime.now().isoformat(timespec="seconds")}), encoding="utf-8")
        rc = py("news/tools/poll.py", "backfill", "--since", since, "--until", until,
                "--feed", fid, check=False).returncode
        if rc != 0:
            raise Stop(f"poll.py backfill refused {fid} {since}..{until} ({rc})")
        commit_push(f"news: backfill {fid} {since}..{until} — queue and cursor",
                    branch, push)
        q = NEWS / "queue" / f"backfill-{since}-to-{until}.json"
        if q.exists() and queue_items(q):
            batch, failed = extract(q, today, args, base=f"backfill-{since[:7]}",
                                    branch=branch, push=push)
            batches.append(batch)
            commit_push(f"news: backfill {fid} {since[:7]} read into {batch}", branch, push)
            py("news/tools/publish.py", "all", batch, "--on", today, "--model", args.model,
               "--host", args.host)
            failed = requeue(q, failed)     # handled here, so not in `leftover`
            # This commit is pushed hours before step 6's full build, and CI
            # fails on a stale corpus.jsonl or research findings INDEX.md:
            # keep both current with what was just published (PR #976 went
            # red on each in turn).
            py("scripts/build_corpus_index.py", check=False)
            py("research/tools/check.py", "--index", check=False)
            commit_push(f"news: backfill {fid} {since[:7]} published", branch, push)
            if failed:
                log(f"{q.name}: {len(failed)} item(s) failed extraction; the next window "
                    "waits until they are read")
                break
        elif q.exists():
            q.unlink()
            commit_push(f"news: backfill {fid} {since[:7]} — nothing queued", branch, push)
        done += 1


def run(args) -> int:
    today = args.on or date.today().isoformat()
    push = not args.no_push
    lock = take_lock(args.lock_wait, daily=args.command == "run")  # noqa: F841 — held until run() returns

    from llm import generates, reachable  # noqa: E402
    why = reachable(args.host, args.model) or generates(args.host, args.model)
    if why:
        raise Stop(why)
    if dirty():
        raise Stop("the working tree has uncommitted changes; a scheduled run will "
                   "not carry someone's work across a branch switch. Commit or stash "
                   "them, then run again.")
    start_branch = git("rev-parse", "--abbrev-ref", "HEAD")
    branch, pr = start_branch, None
    batches: list[str] = []
    leftover: dict[Path, list[dict]] = {}
    try:
        # Inside the try, so a run stopped here still returns the checkout to
        # the branch it found: a checkout left on an old news branch runs that
        # branch's older routine.py at the next launch.
        branch, pr = take_branch(today, push, args.base)
        where = {"branch": branch, "pr": pr}
        considered0, queued0 = cursor_totals()
        # 2. A queue on disk is work a previous run did not finish.
        # It is finished here — read, published, and drained — before anything
        # else, because poll.py refuses a new backfill window while a backfill
        # queue still has items, and publishing reads the queue's titles.
        drained: list[str] = []
        for q in queues():
            if not queue_items(q):
                continue
            batch, failed = extract(q, today, args, branch=branch, push=push)
            batches.append(batch)
            drained.append(batch)
            commit_push(f"news: read {q.name} into batch {batch}", branch, push)
            py("news/tools/publish.py", "all", batch, "--on", today, "--model", args.model,
               "--host", args.host)
            requeue(q, failed)
            commit_push(f"news: {q.name} published and drained", branch, push)
        # 3. Poll, and keep the stories before anything else can lose them.
        if args.command == "backfill":
            # A drained queue can keep an item whose read failed (it gets
            # MAX_ATTEMPTS runs). poll.py refuses a new window while it waits,
            # so wait with it and finish this run normally rather than stop.
            waiting = [q.name for q in queues()
                       if q.name.startswith("backfill-") and queue_items(q)]
            if waiting:
                log(f"backlog: {', '.join(waiting)} still has item(s) a read failed "
                    "on; no new window until a later run reads or gives up on them")
            else:
                backlog(args, today, where, push, batches, leftover)
        elif not args.no_poll:
            fresh = NEWS / "queue" / f"{today}.json"
            had = {i["url"] for i in queue_items(fresh)} if fresh.exists() else set()
            py("news/tools/poll.py", "poll")
            commit_push(f"news: queue and cursors for {today}", branch, push)
            if fresh.exists():
                new = [i for i in queue_items(fresh) if i["url"] not in had]
                if new:
                    if had:   # appended to a queue already read above: read only the new
                        data = json.loads(fresh.read_text(encoding="utf-8"))
                        part = STATE / f"queue-{today}-new.json"
                        part.write_text(json.dumps({**data, "items": new}, indent=2,
                                                   ensure_ascii=False) + "\n", encoding="utf-8")
                        batch, failed = extract(part, today, args, branch=branch,
                                                push=push, queue=fresh)
                        leftover[fresh] = leftover.get(fresh, []) + failed
                    else:
                        batch, failed = extract(fresh, today, args, branch=branch,
                                                push=push)
                        leftover[fresh] = failed
                    batches.append(batch)
                    commit_push(f"news: read {fresh.name} into batch {batch}", branch, push)
        considered1, queued1 = cursor_totals()
        still_open(where, today, push)
        branch, pr = where["branch"], where["pr"]

        # 5. Resolve, seed, publish, grid — pending findings anywhere included.
        work = batches or [free_batch(today)]
        todo = [b for b in work if b not in drained] if args.command == "run" else []
        if args.command == "run" and not todo:
            todo = [free_batch(today)]       # still clears pending findings anywhere
        for i, b in enumerate(todo):
            cmd = ["news/tools/publish.py", "all", b, "--on", today, "--model", args.model,
                   "--host", args.host]
            if i == 0:
                cmd.append("--all-pending")
            py(*cmd)

        # 6. Rebuild after the last edit, then every check CI runs.
        checks = {}
        checks["build"] = py("scripts/build_site.py", check=False).returncode == 0
        checks["research index"] = py("research/tools/check.py", "--index",
                                      check=False).returncode == 0
        checks["research"] = py("research/tools/check.py", check=False).returncode == 0
        checks["news"] = py("news/tools/check.py", check=False).returncode == 0
        checks["validate"] = py("scripts/validate.py", check=False).returncode == 0

        # 7. A drained queue is deleted; one with failures keeps only those.
        for q, failed in leftover.items():
            if not q.exists():
                continue
            if requeue(q, failed):
                log(f"{q.name}: item(s) failed extraction and stay queued")
            else:
                log(f"{q.name}: drained, deleted")

        found = batch_findings(batches)
        allf = [f for _p, f in found]
        published = [f for f in allf if (f.get("publish") or {}).get("status") == "published"]
        held = [f for f in allf if (f.get("publish") or {}).get("status") in (None, "pending")]
        seeded = 0
        for b in work:
            sp = STATE / f"seed-{b}.json"
            if sp.exists():
                seeded += len(json.loads(sp.read_text(encoding="utf-8")).get("created", []))
        counts = {"considered": considered1 - considered0, "queued": queued1 - queued0,
                  "read": examined(batches), "found": len(allf), "seeded": seeded,
                  "published": len(published), "pending": len(held)}
        log("counts: " + ", ".join(f"{k} {v}" for k, v in counts.items()))
        failing = [k for k, ok in checks.items() if not ok]
        still_open(where, today, push)      # the checks take minutes
        branch, pr = where["branch"], where["pr"]
        commit_push(f"news: {today} — publish {len(published)}, pending {len(held)}"
                    + (f" (checks failing: {', '.join(failing)})" if failing else ""),
                    branch, push)

        if push and (published or held or counts["read"] or pr):
            if pr:
                number, url = pr["number"], pr["url"]
            else:
                body = run_report(today, args, counts, published, held, checks, None)
                push_branch(branch)     # a branch with nothing new this run was never pushed
                url = sh("gh", "pr", "create", "--base", "main", "--head", branch,
                         "--title", title_for(today, published, None), "--body", body,
                         capture=True).stdout.strip().splitlines()[-1]
                number = int(url.rstrip("/").rsplit("/", 1)[-1])
                pr = {"number": number, "url": url, "body": "", "title": None}
            report = run_report(today, args, counts, published, held, checks, number)
            body = (pr.get("body") or "").rstrip()
            body = (body + "\n\n" + report) if body else report
            sh("gh", "pr", "edit", str(number), "--body", body,
               "--title", title_for(today, published, pr.get("title")))
            stamp_pr(url, batches)
            commit_push("news: link this run's findings to their PR", branch, push)
            log(f"PR: {url}")
        if failing:
            raise Stop(f"checks failing: {', '.join(failing)} — the work is committed on "
                       f"{branch} for a human to look at")
        return 0
    finally:
        if not dirty() and start_branch != "HEAD" and \
                git("rev-parse", "--abbrev-ref", "HEAD", check=False) != start_branch:
            sh("git", "checkout", start_branch, check=False)
        # Nothing else ever updates this checkout's main, so a merged fix to
        # these tools would never reach the next launch. Fast-forward only:
        # a main with local commits is left as it is.
        if start_branch == "main" and not dirty() and \
                git("rev-parse", "--abbrev-ref", "HEAD", check=False) == "main":
            sh("git", "merge", "--ff-only", "--quiet", "origin/main", check=False)


# --------------------------------------------------------------------------- #
# Scheduling (macOS launchd)
# --------------------------------------------------------------------------- #

def continuous(args) -> int:
    """Backlog passes, one after another, until `routine.py stop` or Ctrl-C.

    Each pass is a whole `backfill` run (so every window lands on the one open
    news PR), and the lock is let go between passes so a daily run that is
    waiting gets in. A pass that stops (Ollama down, a conflict, a failing
    check) is logged and retried after a pause rather than ending the loop;
    when no window is left the loop sleeps and looks again."""
    args.lock_wait = 24 * 60            # wait out a daily run instead of giving up
    log("continuous backlog: `python3 news/tools/routine.py stop` (or Ctrl-C) ends it")
    me = Path(__file__).resolve()
    born = me.read_bytes()
    passes = 0
    while not STOP_FILE.exists():
        passes += 1
        log(f"--- pass {passes} ---")
        try:
            run(args)
            idle = not any(q.name.startswith("backfill-") and queue_items(q)
                           for q in queues()) and \
                pick_window(args.feed, date.fromisoformat(args.floor), date.today()) is None
            pause = 30 * 60 if idle else 90
            if idle:
                log("no window left to walk; looking again in 30 minutes")
        except Stop as exc:
            log(f"pass {passes} STOPPED: {exc}; trying again in 10 minutes")
            if args.notify:
                notify("Know This Place news — pass stopped", str(exc)[:200])
            pause = 10 * 60
        # Longer than a waiting daily run's 60-second retry, so it gets the lock.
        deadline = time.time() + pause
        while time.time() < deadline and not STOP_FILE.exists():
            time.sleep(5)
        # The pass fast-forwarded main; if that changed this file, carry on as
        # the new version rather than run old code until someone restarts it.
        if not STOP_FILE.exists() and me.exists() and me.read_bytes() != born:
            log("routine.py changed on main; restarting as the new version")
            os.execv(sys.executable, [sys.executable, str(me), *sys.argv[1:]])
    STOP_FILE.unlink(missing_ok=True)
    log(f"continuous backlog stopped after {passes} pass(es)")
    return 0


def stop_cmd(args) -> int:
    STATE.mkdir(parents=True, exist_ok=True)
    if args.cancel:
        STOP_FILE.unlink(missing_ok=True)
        print("stop request withdrawn: the backlog run keeps going")
        return 0
    STOP_FILE.touch()
    print("asked the backlog run to stop: it finishes the window it is on, "
          "opens or updates its PR, and exits")
    return 0


# --------------------------------------------------------------------------- #
# Background start and status (for people, and for the desktop app, news/app/runner.html)
# --------------------------------------------------------------------------- #

def alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def register_proc(args) -> None:
    """Note this run in PROCS so `status` can name it, and drop the note at exit."""
    import atexit
    PROCS.mkdir(parents=True, exist_ok=True)
    mode = "run" if args.command == "run" else \
        ("continuous" if getattr(args, "continuous", False) else "backfill")
    me = PROCS / f"{os.getpid()}.json"
    me.write_text(json.dumps({
        "pid": os.getpid(), "mode": mode, "argv": sys.argv[1:],
        "started": datetime.now().isoformat(timespec="seconds")}), encoding="utf-8")
    atexit.register(lambda: me.unlink(missing_ok=True))


def live_procs() -> list[dict]:
    out = []
    for p in sorted(PROCS.glob("*.json")) if PROCS.exists() else []:
        try:
            rec = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if alive(int(rec.get("pid", 0))):
            out.append(rec)
        else:
            p.unlink(missing_ok=True)       # a run killed before its atexit ran
    return out


def start_cmd(args) -> int:
    """Start the continuous backlog (or, with --daily, one daily run) as a
    process of its own, detached from whatever started it, so it outlives the
    Terminal or app window. Its output goes to a log file in ~/Library/Logs."""
    mode = "run" if args.daily else "continuous"
    for rec in live_procs():
        if rec["mode"] == mode or (mode == "continuous" and rec["mode"] == "backfill"):
            print(f"already running: {rec['mode']} (pid {rec['pid']}, since {rec['started']})")
            return 0
    if mode == "continuous":
        STOP_FILE.unlink(missing_ok=True)
    cmd = [modern_python(), str(Path(__file__).resolve())]
    cmd += ["run"] if args.daily else ["backfill", "--continuous"]
    cmd += ["--notify"]
    logs = Path.home() / "Library" / "Logs" / (
        "know-this-place-news" + ("" if args.daily else "-continuous") + ".log")
    logs.parent.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ)
    env["PATH"] = ":".join(["/opt/homebrew/bin", "/usr/local/bin",
                            str(Path.home() / ".local/bin"), env.get("PATH", "/usr/bin:/bin")])
    with open(logs, "a", encoding="utf-8") as out:
        proc = subprocess.Popen(cmd, cwd=REPO, env=env, stdin=subprocess.DEVNULL,
                                stdout=out, stderr=subprocess.STDOUT,
                                start_new_session=True)
    print(f"started {'the daily run' if args.daily else 'the continuous backlog'} "
          f"(pid {proc.pid}); log {logs}")
    return 0


def schedule(backlog: bool) -> dict | None:
    path = plist_for(backlog)
    if not path.exists():
        return None
    try:
        with open(path, "rb") as fh:
            pl = plistlib.load(fh)
    except Exception:  # noqa: BLE001 — a broken plist is just "unknown"
        return {"installed": True}
    at = pl.get("StartCalendarInterval") or {}
    return {"installed": True, "hour": at.get("Hour"), "minute": at.get("Minute", 0),
            "log": pl.get("StandardOutPath")}


def tail(path: Path, n: int) -> list[str]:
    if not path.exists():
        return []
    with open(path, "rb") as fh:
        fh.seek(0, 2)
        size = fh.tell()
        fh.seek(max(0, size - 64 * 1024))
        lines = fh.read().decode("utf-8", "replace").splitlines()
    return lines[-n:]


def status_info(with_pr: bool, lines: int) -> dict:
    procs = live_procs()
    window = None
    if WINDOW_FILE.exists():
        try:
            window = json.loads(WINDOW_FILE.read_text(encoding="utf-8"))
        except ValueError:
            window = None
    if window and not any(p["pid"] == window.get("pid") for p in procs):
        window["current"] = False
    elif window:
        window["current"] = True
    lock_held = False
    lock_path = STATE / "lock"
    if lock_path.exists():
        with open(lock_path) as fh:
            try:
                fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
                fcntl.flock(fh, fcntl.LOCK_UN)
            except OSError:
                lock_held = True
    info = {
        "repo": str(REPO),
        "running": bool(procs),
        "working": lock_held,           # a pass is under way (not between passes)
        "procs": procs,
        "window": window,
        "stop_requested": STOP_FILE.exists(),
        "daily_waiting": WAITING_FILE.exists(),
        "branch": subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=REPO,
                                 capture_output=True, text=True).stdout.strip(),
        "schedule": {"daily": schedule(False), "backlog": schedule(True)},
        "log": str(RUN_LOG),
        "tail": tail(RUN_LOG, lines),
    }
    from llm import reachable  # noqa: E402
    info["ollama"] = reachable()        # None when it answers and has the model
    if with_pr:
        try:
            pr = open_news_pr_quiet()
        except Exception as exc:  # noqa: BLE001 — gh missing, offline, signed out
            pr = {"error": str(exc)[:200]}
        info["pr"] = pr
    return info


def open_news_pr_quiet() -> dict | None:
    """open_news_pr() without the log line (status is read every few seconds)."""
    proc = subprocess.run(["gh", "pr", "list", "--state", "open", "--base", "main",
                           "--limit", "50", "--json", "number,title,headRefName,url"],
                          cwd=REPO, capture_output=True, text=True, timeout=20)
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip() or f"gh exited {proc.returncode}")
    for pr in json.loads(proc.stdout or "[]"):
        if pr["headRefName"].startswith("news/") or \
                re.match(r"^news: \d{4}-\d{2}-\d{2}", pr["title"]):
            n = pr["number"]
            return {**pr, "preview": PREVIEW.format(n=n, path="/")}
    return None


def status_cmd(args) -> int:
    info = status_info(args.pr, args.lines)
    if args.json:
        print(json.dumps(info, indent=1))
        return 0
    if not info["procs"]:
        print("not running")
    for p in info["procs"]:
        print(f"running: {p['mode']} (pid {p['pid']}, since {p['started']})"
              + ("" if info["working"] else " — between passes"))
    w = info["window"]
    if w and w.get("current"):
        print(f"window: {w['feed']} {w['since']}..{w['until']} (since {w['started']})")
    if info["stop_requested"]:
        print("stop requested: it ends after this window")
    if info["ollama"]:
        print(f"ollama: {info['ollama']}")
    if info["daily_waiting"]:
        print("the daily run is waiting for the backlog to yield")
    for k, s in info["schedule"].items():
        if s:
            print(f"schedule: {k} at {s.get('hour', '?'):02}:{s.get('minute', 0):02}"
                  if isinstance(s.get("hour"), int) else f"schedule: {k} installed")
    if "pr" in info:
        pr = info["pr"]
        print(f"news PR: #{pr['number']} {pr['title']} {pr['url']}" if pr and "number" in pr
              else f"news PR: {pr['error']}" if pr else "news PR: none open")
    for line in info["tail"]:
        print("  " + line)
    return 0


def modern_python() -> str:
    """A Python ≥ 3.10 — validate.py needs one, and macOS ships 3.9."""
    if sys.version_info >= (3, 10):
        return sys.executable
    for cmd in (["uv", "python", "find", ">=3.10"],
                [str(Path.home() / ".local/bin/uv"), "python", "find", ">=3.10"]):
        try:
            out = subprocess.run(cmd, capture_output=True, text=True).stdout.strip()
        except OSError:
            continue
        if out:
            return out
    for name in ("python3.13", "python3.12", "python3.11", "python3.10"):
        for d in ("/opt/homebrew/bin", "/usr/local/bin"):
            if Path(d, name).exists():
                return str(Path(d, name))
    raise Stop("no Python 3.10 or newer found; install one (e.g. `uv python install 3.13`)")


def trust_store() -> None:
    """Give a Python from uv or python.org the Mac's own trust store.

    Those builds carry OpenSSL 3 and no CA bundle; even pointed at
    /etc/ssl/cert.pem they fail DataSF's chain, while the system's LibreSSL
    passes. The keychains' roots, exported once a run, verify it."""
    if os.environ.get("SSL_CERT_FILE") or sys.platform != "darwin":
        return
    bundle = STATE / "ca-bundle.pem"
    STATE.mkdir(parents=True, exist_ok=True)
    pem = ""
    for kc in ("/System/Library/Keychains/SystemRootCertificates.keychain",
               "/Library/Keychains/System.keychain"):
        pem += subprocess.run(["security", "find-certificate", "-a", "-p", kc],
                              capture_output=True, text=True).stdout
    if "BEGIN CERTIFICATE" in pem:
        bundle.write_text(pem, encoding="utf-8")
        os.environ["SSL_CERT_FILE"] = str(bundle)


def plist_for(backlog: bool) -> Path:
    label = LABEL + ("-backlog" if backlog else "")
    return Path.home() / "Library" / "LaunchAgents" / f"{label}.plist"


def install(args) -> int:
    """A daily run at --hour, or with --backlog a nightly backlog run that stops
    at --stop-at so the daily run finds the lock free."""
    label = LABEL + ("-backlog" if args.backlog else "")
    logs = Path.home() / "Library" / "Logs" / (
        "know-this-place-news" + ("-backlog" if args.backlog else "") + ".log")
    cmd = ["backfill", "--stop-at", args.stop_at] if args.backlog else ["run"]
    plist = {
        "Label": label,
        "ProgramArguments": [modern_python(), str(Path(__file__).resolve()), *cmd,
                             "--model", args.model, "--notify"],
        "WorkingDirectory": str(REPO),
        "StartCalendarInterval": {"Hour": args.hour, "Minute": args.minute},
        "StandardOutPath": str(logs),
        "StandardErrorPath": str(logs),
        "EnvironmentVariables": {
            "PATH": "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin:"
                    + str(Path.home() / ".local/bin")},
    }
    path = plist_for(args.backlog)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "wb") as fh:
        plistlib.dump(plist, fh)
    uid = os.getuid()
    subprocess.run(["launchctl", "bootout", f"gui/{uid}", str(path)], capture_output=True)
    subprocess.run(["launchctl", "bootstrap", f"gui/{uid}", str(path)], check=True)
    print(f"installed {path}: daily at {args.hour:02d}:{args.minute:02d}"
          + (f", stopping by {args.stop_at}" if args.backlog else "") + f", log {logs}")
    print(f"run it now with: launchctl kickstart gui/{uid}/{label}")
    return 0


def uninstall(args) -> int:
    path = plist_for(args.backlog)
    subprocess.run(["launchctl", "bootout", f"gui/{os.getuid()}", str(path)],
                   capture_output=True)
    if path.exists():
        path.unlink()
    print(f"removed {path}")
    return 0


def notify(title: str, msg: str) -> None:
    try:
        subprocess.run(["osascript", "-e",
                        f"display notification {json.dumps(msg)} with title {json.dumps(title)}"],
                       capture_output=True)
    except OSError:
        pass                                # not a Mac: no notifications


def main() -> int:
    from llm import DEFAULT_HOST, DEFAULT_MODEL  # noqa: E402
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="command", required=True)
    for name, desc in (("run", "one full daily run"),
                       ("backfill", "walk the archive backlog, one month of one feed "
                                    "at a time, newest first")):
        p = sub.add_parser(name, help=desc)
        p.add_argument("--model", default=DEFAULT_MODEL)
        p.add_argument("--host", default=DEFAULT_HOST)
        p.add_argument("--on", default=None, help="the run's date (default today)")
        p.add_argument("--no-push", action="store_true",
                       help="commit locally; no push, no PR (and no open-PR lookup)")
        p.add_argument("--notify", action="store_true", help="macOS notification at the end")
        p.add_argument("--base", default="origin/main",
                       help="where a new news branch starts when no news PR is open")
        # A daily run waits out the backlog window in progress. An sf-chronicle
        # month takes about 2.5 hours plus the checks, so 3 hours was too close.
        p.add_argument("--lock-wait", type=int, default=360 if name == "run" else 0,
                       help="minutes to wait for another run to finish")
        if name == "run":
            p.add_argument("--no-poll", action="store_true", help="skip polling the feeds")
        else:
            p.add_argument("--feed", action="append", default=[],
                           help="only this feed (repeatable); default every routed feed")
            p.add_argument("--windows", type=int, default=1000,
                           help="stop after this many windows")
            p.add_argument("--stop-at", default=None, metavar="HH:MM",
                           help="start no new window after this local time")
            p.add_argument("--floor", default="2021-01-01",
                           help="walk no window ending before this date")
            p.add_argument("--continuous", action="store_true",
                           help="keep going, pass after pass, until `routine.py stop` "
                                "or Ctrl-C; a waiting daily run gets in between windows")
    p = sub.add_parser("stop", help="ask a running backlog run to stop after its window")
    p.add_argument("--cancel", action="store_true", help="withdraw a stop request")
    p = sub.add_parser("start", help="start the continuous backlog in the background")
    p.add_argument("--daily", action="store_true",
                   help="start one daily run in the background instead")
    p = sub.add_parser("status", help="what is running, its window, the log's last lines")
    p.add_argument("--json", action="store_true")
    p.add_argument("--pr", action="store_true", help="also look up the open news PR (gh)")
    p.add_argument("--lines", type=int, default=15, help="log lines to show")
    for name in ("install", "uninstall"):
        p = sub.add_parser(name, help=f"{name} the launchd schedule")
        p.add_argument("--backlog", action="store_true",
                       help="the nightly backlog run rather than the daily one")
        if name == "install":
            p.add_argument("--hour", type=int, default=None,
                           help="default 7 for the daily run, 1 for the backlog")
            p.add_argument("--minute", type=int, default=0)
            p.add_argument("--stop-at", default="06:30",
                           help="backlog only: start no window after this time")
            p.add_argument("--model", default=DEFAULT_MODEL)
    args = ap.parse_args()

    if args.command == "install" and args.hour is None:
        args.hour = 1 if args.backlog else 7
    working = args.command in ("run", "backfill")
    if working:
        trust_store()
    if working and sys.version_info < (3, 10):
        os.execv(modern_python(), [modern_python(), *sys.argv])
    if working:
        register_proc(args)
    try:
        if args.command == "backfill":
            STOP_FILE.unlink(missing_ok=True)   # an old stop request is not for this run
        if args.command == "backfill" and args.continuous:
            code = continuous(args)
        else:
            code = {"run": run, "backfill": run, "install": install, "uninstall": uninstall,
                    "stop": stop_cmd, "start": start_cmd,
                    "status": status_cmd}[args.command](args)
        if working and args.notify:
            notify("Know This Place news", "Run finished.")
        return code
    except KeyboardInterrupt:
        log("interrupted")
        return 130
    except Stop as exc:
        log(f"STOPPED: {exc}")
        if getattr(args, "notify", False):
            notify("Know This Place news — stopped", str(exc)[:200])
        return 1


if __name__ == "__main__":
    sys.exit(main())
