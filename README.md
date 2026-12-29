# spinup

A Claude Code skill. It sets up a session as the planner of a planner-and-workers system
for one project: three core memory docs (mandate charter, work board, orientation), a
pinned fleet of worker sessions, verbatim item lists looped until empty, a housekeeping
sweep on every done item, md5-guarded board patches, and one build per batch on the
owner's word.

## Install

Clone this repo into your Claude Code skills folder. The folder name must be `spinup`.

```
git clone https://github.com/<owner>/spinup-skill.git ~/.claude/skills/spinup
```

Windows PowerShell:

```
git clone https://github.com/<owner>/spinup-skill.git "$env:USERPROFILE\.claude\skills\spinup"
```

Then type `/spinup` in a new Claude Code session.

## Files

- `SKILL.md` - the skill steps and rules.
- `templates/` - the memory doc templates, the worker brief, the optional build and device
  rules, the board patch script and the commit script for workers.
