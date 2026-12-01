---
name: work-board
description: "Core doc 2 of 3 - {{PROJECT}} live state: HEAD, fleet, open items, parked calls, archive pointers, checkpoint log. Planner-owned; workers read, never write."
metadata:
  type: project
---

# WORK BOARD - {{PROJECT}} (planner-owned; workers read, never write)

Rules: four states [TODO]/[WIP]/[BLOCKED]/[DONE]. [DONE] = gate passed + one number
printed with its target. [BLOCKED] names what unblocks it. Workers report 1-sentence
summaries carrying number+target, plus the single decisive line when one exists - never
dumps; the planner may spot-check a surprising claim against the run folder by pointer.
Repo isolation is by pathspec, assigned by the planner. Worker memos (WORKER_n.md) live
in each worker's own scratchpad; each worker touches only its own.
Priority (2026-09-03): ship functions over testing. No issue is explored or fixed unless
it is critical to the function - everything else is noted and left. ALL testing is
{{OWNER}}'s, by hand; agents run no test passes. Loop: the planner cycles the list -
assign, verify, next - until every item is finished, then builds on {{OWNER}}'s word.

HOUSEKEEPING SWEEP ON EVERY [DONE] (2026-09-05, verbatim: "Okay I need you to do a
housekeeping sweep every time an item gets marked done"): the moment an item goes
[DONE], the planner sweeps - the item's closed narrative moves to docs/archive/ (INDEX
row added), the live board keeps a one-line [DONE] row plus pointer, LIVE STATE is
refreshed to current truth, MEMORY.md rows touching the item are trimmed of stale
counts. The sweep is part of marking done, not a separate item.

## LIVE STATE

- REPO: {{REPO}}. HEAD: (none recorded). Pushes: only on {{OWNER}}'s word, one word per
  push.
- BUILD/DEVICE: {{BUILD_RULES}}. Last build: none.
- FLEET (only {{OWNER}}'s word pins a role to a session id):
  Planner {{PLANNER_ID}}.
{{FLEET_LINES}}
- OTHER AGENTS: {{OTHER_AGENTS}}.
- NEVER TOUCH: {{NEVER_TOUCH}}.
- PATCHES: board edits by the board_patch.py pattern (spinup skill templates folder);
  pre-patch copies go to docs/archive/board-backups/.

## OPEN WORK (one line per row; full text of a closed row: its archive pointer)

(none yet - {{OWNER}}'s items land here verbatim as [TODO])

## AWAITING {{OWNER}} (parked calls, noted, never explored, per charter)

(none)

## Standing rules digest -> MANDATE_CHARTER.md (verbatim, dated)

## ARCHIVE POINTERS (all moves verbatim, nothing ever deleted; docs/archive/INDEX.md is
the census with source md5s)

(none yet)

## CHECKPOINT LOG (append-only; newest entry just above the sentinel line)

    {{DATE}} Board created by /spinup for {{PROJECT}}.
    (end of checkpoint log)
