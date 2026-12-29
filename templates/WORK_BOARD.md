---
name: work-board
description: "Core doc 2 of 3 - {{PROJECT}} live state: HEAD, fleet, open items, parked calls, archive pointers, checkpoint log. Planner-owned; workers read, never write."
metadata:
  type: project
---

# WORK BOARD - {{PROJECT}} (planner-owned; workers read, never write)

Live state only. The rules are in MANDATE_CHARTER.md. States: [TODO], [WIP], [BLOCKED]
(names what unblocks it), [DONE] (gate passed + one number with its target). A row starts
with `- <no> [STATE]`; its more lines start with two spaces. The patch script needs this
form to move finished rows to the archive.

## LIVE STATE

- REPO: {{REPO}}. HEAD: (none recorded).
- BUILD/DEVICE: {{BUILD_RULES}}. Last build: none.
- FLEET (only {{OWNER}}'s word pins a role to a session id):
  Planner {{PLANNER_ID}}.
{{FLEET_LINES}}
- OTHER AGENTS: {{OTHER_AGENTS}}.
- NEVER TOUCH: {{NEVER_TOUCH}}.
- OWNER FILES (changed, not committed; workers never touch them): {{OWNER_FILES}}.
- PATCHES: {{SKILL_DIR}}/templates/board_patch.py, one run, no dry run.

## OPEN WORK (one line per row; full text of a closed row: its archive pointer)

(none yet - {{OWNER}}'s items land here verbatim as [TODO])

## AWAITING {{OWNER}} (parked calls, noted, never explored, per charter)

(none)

## ARCHIVE POINTERS (all moves verbatim, nothing ever deleted; docs/archive/INDEX.md is
the census with source md5s)

(none yet)

## CHECKPOINT LOG (newest entry just above the sentinel line; old ones -> archive)

    {{DATE}} Board created by /spinup for {{PROJECT}}.
    (end of checkpoint log)
