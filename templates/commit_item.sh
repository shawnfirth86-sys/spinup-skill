#!/usr/bin/env bash
# Commit one item from a private index. Run it as ONE command, as the last act of an item:
#   bash commit_item.sh <repo> <message file> <path> [<path> ...]
# Paths are exact files, relative to the repo root. Nothing else enters the commit.
# A lock lets only one worker commit at a time, so no commit can undo another one.
set -u
export GIT_LITERAL_PATHSPECS=1
[ $# -ge 3 ] || { echo "USAGE: commit_item.sh <repo> <message file> <path>..."; exit 2; }
MSG=$(realpath "$2") || exit 2
[ -s "$MSG" ] || { echo "NO_MESSAGE: $2"; exit 2; }
cd "$1" && cd "$(git rev-parse --show-toplevel)" || exit 2
shift 2
for p in "$@"; do
  case "$p" in
    .|./|/*|?:*|*..*|:*|*\**|*\?*) echo "BAD_PATH: name exact files: $p"; exit 2;;
  esac
  [ -d "$p" ] && { echo "BAD_PATH: a folder, name its files: $p"; exit 2; }
done

GITDIR=$(cd "$(git rev-parse --git-common-dir)" && pwd)
LOCK="$GITDIR/spinup-commit.lock"
n=0
until mkdir "$LOCK" 2>/dev/null; do
  n=$((n + 1))
  [ $n -ge 60 ] && { echo "LOCKED: $LOCK is held. Commit nothing, report it to the planner."; exit 3; }
  sleep 1
done
IDX="$LOCK/idx"
trap 'rm -f "$IDX" "$IDX.lock"; rmdir "$LOCK"' EXIT

H=$(git rev-parse HEAD) || exit 1
GIT_INDEX_FILE="$IDX" git read-tree "$H" || exit 1
GIT_INDEX_FILE="$IDX" git add -- "$@" || exit 1
if GIT_INDEX_FILE="$IDX" git diff --cached --quiet "$H" --; then
  echo "NO_CHANGE: these files are the same as HEAD"; exit 1
fi
if [ "$(git rev-parse HEAD)" != "$H" ]; then
  echo "HEAD_MOVED: nothing committed, run it again"; exit 1
fi
GIT_INDEX_FILE="$IDX" git commit -q -F "$MSG" || { echo "COMMIT_FAILED"; exit 1; }

# The shared index still holds the old files: bring only these paths up to date.
git reset -q HEAD -- "$@"
git diff --cached --quiet -- "$@" || { echo "INDEX_NOT_CLEAN: report it"; exit 1; }
[ "$(git rev-parse HEAD^)" = "$H" ] || { echo "PARENT_MOVED: report it, another commit crossed"; exit 1; }
echo "COMMIT_OK $(git rev-parse --short HEAD) files: $(git diff --name-only HEAD^ HEAD | wc -l)"
