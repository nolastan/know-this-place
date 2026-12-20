---
name: research
description: Work inside this repo's research module (research/) — the pipeline that finds address-level facts in search-invisible sources and gets them onto pages. Invoked as /research with no argument to pick up the most valuable open research work autonomously, or /research <request> to do a specific piece of research work. Use this skill whenever the task touches research/ — sources, dossiers, SOURCES.md, findings JSON, manifests, prospecting or triaging leads, acquiring or OCRing a corpus, extracting facts from an archive, resolving a historic address to a parcel, publishing findings onto a page, or auditing what shipped — even when the user doesn't say "research".
---

# Research module

`research/` is where this project **finds** things to say about San Francisco
addresses. The rest of the repo **presents** them. This skill is the door into
that module.

The module's own documents are the authority. There are three:

1. **[research/AGENTS.md](../../../research/AGENTS.md)** — the rulebook: the
   goal, the search-invisibility bias, the evidence bar, the statuses. Short on
   purpose; read it whole.
2. **[research/RUNBOOK.md](../../../research/RUNBOOK.md)** — the procedure, step
   by step. Read the step you're on when you're about to do the work.
3. **[research/LESSONS.md](../../../research/LESSONS.md)** — the traps that have
   already cost a session or a correction. **Grep it, never read it whole** —
   search for what you're about to do (`--overlap`, `condominium`, `privacy
   filter`, `renumber`, `pdftotext`, `manifest`) before the step, and again when
   a step surprises you.

Plus the root [AGENTS.md](../../../AGENTS.md), whose privacy limits and evidence
rules bind here without exception — read it if you may touch a page under
`san-francisco/`, along with [REFERENCE.md](../../../REFERENCE.md) for the
`data.json` schema.

Then get the current state:

```bash
python3 research/tools/check.py --stats   # the dashboard: read, found, resolved, published, open
python3 research/tools/check.py           # register ↔ dossiers, findings ↔ schema
```

and skim `research/SOURCES.md` — the register plus the leads table. A lead's
triage note, if it has one, is in `research/TRIAGE.md`.

## Do a whole run

**The unit of work is a run: one source taken from raw material to published
pages and closed books, in one session.** Not a stage, not a handoff. The
runbook's "Sizing a run" section is the part to take literally — **if the batch
you picked would finish in a fraction of the session, take the next batch too.**
A session that ends with two documents read, resolved, published and audited is
the target; a session that ends with one stage done and an issue filed is the
failure mode this module was rebuilt to stop.

Say which run you picked and why in a line or two, then do it end to end.

### `/research` with no request — choose the work yourself

Work down the ladder in
[RUNBOOK.md → Picking the run](../../../research/RUNBOOK.md#picking-the-run) and
take the first thing that has something in it: an open publish loop, an open
issue naming a specific document, the next batch a dossier names, an unaudited
first batch, a prospecting run, or a fix to the module itself.

Before a read that will take more than an hour, check `origin/main`'s dossier
for a `**Claimed (date):**` line on the batch, and land your own claim line on
`main` first. Another session may be reading the same source, and neither sees
the other until a PR opens. The runbook section above gives the steps.

### `/research <request>` — the request belongs to this module

Treat it as research work rather than a generic coding task. Requests rarely
name their step: "Can we get anything on the Sunset before 1930?" is a
prospecting run; "Here's a PDF, pull the addresses out" is a mining run starting
at step 2; "Does 1311 Alabama check out?" is step 3 or step 5. Find the step in
the runbook, then keep going to the end of the chain — a request that names one
step is not a request to stop after it.

A request that arrives as raw material — a dataset, a scan, a dump, a batch of
OCR — means reading **"Mining a corpus for address-level facts"** in
`research/AGENTS.md` first, and taking its instruction literally: do the pass,
don't relitigate it, report the yield as counts, and don't open with a caveat
about how thin the material was.

## The three things that go wrong

Everything else is in the module docs. These are worth carrying in your head:

- **Low yield is the design.** Four citable facts out of a scanned book is a
  win. Never treat a thin harvest as evidence that the input was wrong, the
  request confused, or the effort misspent — and never make up the difference by
  stretching a weak match. Scarcity raises the evidence bar; it never lowers it.
- **The address is where the mistakes live.** 1909 renumbering, renamed streets,
  and South Van Ness (renumbered *and* renamed, by a per-block-face offset that
  makes subtracting a constant wrong by a whole block). No EAS record means no
  page. `unresolved` is a good outcome; a guess is not.
- **People are the hard limit, and it is narrower than it sounds.** Buildings,
  contractors, architects, named firms. Never *current* or *private*
  residents, occupants or owners — at extraction time, not later, and not at
  publication either; the size of a corpus is never a reason to loosen this.
  But a **notable past occupant a published source already covers**, plainly
  no longer there, is always taken and always published: the rule exists so
  this site can't be used to look somebody up, not to withhold the documented
  dead. Never leave one for a human to decide.

## Leave the module better than you found it

This is a **self-improving skill**, and that is not decoration — it is the
second deliverable of every run, alongside the facts. See
[AGENTS.md → This module improves itself](../../../research/AGENTS.md#this-module-improves-itself).

- **Record what you learned** — source-specific in the dossier's cautions and
  `Verified:` line, cross-cutting in [LESSONS.md](../../../research/LESSONS.md).
  A trap you hit and didn't write down gets paid for again.
- **Fix the gap you tripped over**, in the same PR as the work. A missing schema
  field, a check `check.py` should have caught, a runbook step that doesn't match
  what runs actually do.
- **Restructure when the structure is wrong**, and prefer making the module
  *smaller*. Every rule, file and status is a cost paid by every future run.

## Tools

```bash
python3 research/tools/check.py [--stats]           # run before every commit
python3 research/tools/check.py --report <findings-file> --pr N   # the PR body's counts and preview links
python3 research/tools/check.py --overlap <findings-file>  # facts the pages already carry
python3 research/tools/check.py --landed <findings-file>   # published entries that changed nothing
python3 research/tools/check.py --index             # rebuild findings/INDEX.md (derived)
python3 research/tools/check.py --peek <findings-file>     # what a batch is, without reading it
python3 research/tools/check.py --find "1377 Fulton"       # matching entries, corpus-wide
python3 research/tools/resolve_eas.py fetch|report|apply <findings-file>
python3 research/tools/corner.py BUSH MASON --year 1912   # a record that gives a corner, not a number
python3 research/tools/corner.py --batch corners.jsonl    # a batch of them: lot-area matches and measured frontages
python3 research/tools/corner.py --retest <findings-file>  # re-test a batch's corner placements on the street network
python3 research/tools/corner.py 05TH BALBOA --along S   # each lot's span from the node: check an offset by eye
python3 scripts/validate.py                         # any run that touched a page
python3 scripts/seed_pages.py seed-list --manifest research/manifests/<f>.json
```

`report` before `apply`, and read every conflict it prints — the tool does the
lookups, you do the judgement.

**Never open a findings file.** They run to megabytes and the largest is past
what a context window holds, so reading one to reach a handful of entries costs
the session and returns nothing. `research/findings/INDEX.md` says what every
batch covers; `--peek`, `--find` and `jq` get entries out. Regenerate the index
with `--index` in the same commit as any findings change — `check.py` fails
while it is stale.

## Before you stop

The runbook's [Close the books](../../../research/RUNBOOK.md#6-close-the-books)
is the checklist. In short: every finding carries its decision (including
`publish` on every resolved entry — **mark them in the same commit that edits
the pages**), the dossier's coverage note and `Verified:` line say what was read
and what was learned, the register says the truth in counts, `check.py` and
`validate.py` are clean, and the PR body carries the run's counts: read N, found
M, resolved K, published J.

**The PR body opens with the counts and a few deploy-preview links**, which
`check.py --report <findings-file> --pr <N>` prints ready to paste:

```bash
python3 research/tools/check.py --report research/findings/<id>/<batch>.json --pr <N>
```

No per-neighborhood table. Link three to six representative pages on
`https://deploy-preview-<N>--knowthisplace.netlify.app<page path>`, never every
page: a reviewer opens a few, and they show what the batch did better than a
150-file diff.

**Most of the body is about what was added and updated.** Below the links, name
the buildings and what each page gained: new pages, credits, dated events,
notable past residents, corrected dates, stated conflicts. What didn't land gets
one line: the counts and their largest reason. The per-reason detail belongs in
the findings file, the dossier and the follow-up issue.

**Put anything a human has to decide, follow up or weigh in a GitHub alert**,
one per item. Use `[!NOTE]` for a follow-up that's already filed and `[!TIP]`
for an optional next step. Use `[!IMPORTANT]` for a decision someone has to
make. Use `[!WARNING]` for a published fact that may be wrong. Use `[!CAUTION]`
for a risk that's expensive to undo: a possible current resident, licensing, or
a source id change. Don't use alerts for anything else. See
[The PR body](../../../research/RUNBOOK.md#the-pr-body).

Report what you did the same way: counts, plainly. Zero findings, reported
honestly with its coverage recorded, is a completed run — it tells the next
agent the haystack was searched there, and that is worth almost as much as a
hit.
