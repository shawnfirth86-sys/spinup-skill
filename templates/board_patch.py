import sys, hashlib, os, re, time
# Board patch. REPLACE THIS LINE: whose word, and what changes.
# Use: copy this file into the planner scratchpad, fill EXP_MD5, EDITS and CP, then run
# it ONE time (no dry run: every check comes before the first write):
#   python -I -X utf8 <this script> "<memory dir>"
# Guards: md5 of the board you read, one match per anchor, LF only, no control bytes,
# no secret-shaped strings, new lines <= MAXLEN, one sentinel, backup before write.
EXP_MD5 = "PASTE_THE_MD5_OF_THE_BOARD_YOU_JUST_READ"

# (old, new) pairs. Each old string must match the board exactly once.
EDITS = [
    # ("- REPO: ... HEAD: abc12345.\n", "- REPO: ... HEAD: def67890.\n"),
]

# The new checkpoint entry: 4-space indent, every line ends with \n. "" = no entry.
T = time.strftime("%H:%M")
D = time.strftime("%Y-%m-%d")
CP = ""
# CP = (f"    {T} {D} Owner: \"<the owner's words, verbatim>\". <What changed>.\n"
#       "    <More, within MAXLEN characters per line>.\n")

# True at each build and at each SIZE_WARNING: moves every [DONE] row and all but the
# newest KEEP log entries, verbatim, to one file in docs/archive/ with an INDEX row.
ROTATE = False
KEEP = 10

MAXLEN = 84
LIMIT = 100000  # bytes: the three core docs + MEMORY.md
SENTINEL = "    (end of checkpoint log)"
SECRET = re.compile(r"AIza[0-9A-Za-z_\-]{20,}|ghp_[0-9A-Za-z]{20,}|github_pat_"
                    r"|sk-[A-Za-z0-9_\-]{20,}|xox[abprs]-|-----BEGIN [A-Z ]*PRIVATE KEY")

if len(sys.argv) != 2 or not os.path.isfile(os.path.join(sys.argv[1], "WORK_BOARD.md")):
    print('USAGE: python -I -X utf8 <this script> "<memory dir>" (no WORK_BOARD.md there)')
    sys.exit(2)
M = sys.argv[1]
BOARD = os.path.join(M, "WORK_BOARD.md")
ARCH = os.path.join(M, "docs", "archive")
INDEX = os.path.join(ARCH, "INDEX.md")
BACKUPS = os.path.join(ARCH, "board-backups")
STAMP = time.strftime("%Y%m%d-%H%M%S")


def md5b(b):
    return hashlib.md5(b).hexdigest()


def rep(s, a, b):
    n = s.count(a)
    assert n == 1, (n, a[:70])
    return s.replace(a, b)


def put(path, b, mode="wb"):
    with open(path, mode) as f:
        f.write(b)


def rotate(s):
    """Return (new board, archived text, count of rows, count of log entries)."""
    lines = s.split("\n")
    a = next(i for i, x in enumerate(lines) if x.startswith("## OPEN WORK"))
    b = next(i for i in range(a + 1, len(lines)) if lines[i].startswith("## "))
    c = next(i for i, x in enumerate(lines) if x.startswith("## CHECKPOINT LOG"))
    e = lines.index(SENTINEL)
    assert a < b <= c < e, "board sections out of order"
    # A row starts with "- " and owns the indented lines below it.
    keep, rows, done = [], [], False
    for x in lines[a + 1:b]:
        if x.startswith("- "):
            done = re.match(r"- \S+ \[DONE\]", x) is not None
        elif not x.startswith("  "):
            done = False
        (rows if done else keep).append(x)
    # A log entry starts with an optional time and a date; lines below belong to it.
    starts = [i for i in range(c + 1, e)
              if re.match(r"    (\d\d:\d\d )?\d{4}-\d\d-\d\d ", lines[i])]
    log = []
    cut = c + 1
    if len(starts) > KEEP:
        cut = starts[-KEEP]
        log = lines[starts[0]:cut]
        head = lines[c + 1:starts[0]]
    else:
        head = []
    new = lines[:a + 1] + keep + lines[b:c + 1] + head + lines[cut:]
    n_rows = sum(1 for x in rows if x.startswith("- "))
    text = "## DONE ROWS\n\n" + "\n".join(rows) + "\n\n## CHECKPOINT LOG\n\n" + "\n".join(log) + "\n"
    return "\n".join(new), text, n_rows, max(0, len(starts) - KEEP)


raw = open(BOARD, "rb").read()
if md5b(raw) != EXP_MD5:
    print("BOARD_CHANGED: re-read it, nothing written", md5b(raw))
    sys.exit(1)
assert raw.count(b"\r") == 0, "CR bytes on the board"
s = raw.decode("utf-8")
old_lines = set(s.split("\n"))

for a, b in EDITS:
    s = rep(s, a, b)
if CP:
    assert CP.endswith("\n"), "CP must end with a newline"
    s = rep(s, SENTINEL, CP + SENTINEL)

assert s.count(SENTINEL) == 1, "sentinel"
assert re.search(r"[\x00-\x09\x0b-\x1f\x7f]", s) is None, "control byte or tab"
assert SECRET.search(s) is None, "secret-shaped string"
for ln in s.split("\n"):
    if ln not in old_lines:
        assert len(ln) <= MAXLEN, (len(ln), ln)

moved, n_rows, n_log = None, 0, 0
if ROTATE:
    s2, text, n_rows, n_log = rotate(s)
    if n_rows or n_log:
        s, moved = s2, text.encode("utf-8")
        AF = os.path.join(ARCH, "board-rotation-%s.md" % STAMP)
        assert os.path.isfile(INDEX), "no docs/archive/INDEX.md"
        assert not os.path.exists(AF), AF
        idx = open(INDEX, "rb").read()

os.makedirs(BACKUPS, exist_ok=True)
BK = os.path.join(BACKUPS, "WORK_BOARD.before_%s.md" % STAMP)
assert not os.path.exists(BK), BK
put(BK, raw)
assert md5b(open(BK, "rb").read()) == EXP_MD5, "backup md5"
if moved:
    put(AF, moved)
    assert open(AF, "rb").read() == moved, "archive read-back"
    row = "- %s | %s | from WORK_BOARD.md: %d done rows, %d log entries | md5 %s | rotation\n" % (
        os.path.basename(AF), D, n_rows, n_log, md5b(moved))
    put(INDEX, (b"" if idx.endswith(b"\n") else b"\n") + row.encode("utf-8"), "ab")
put(BOARD, s.encode("utf-8"))
back = open(BOARD, "rb").read()
assert back == s.encode("utf-8"), "read-back"
print("PATCH_OK", len(back), "bytes, new md5", md5b(back), "backup", os.path.basename(BK))
if moved:
    print("ROTATED", n_rows, "done rows and", n_log, "log entries to", os.path.basename(AF))
live = 0
for f in ("MANDATE_CHARTER.md", "WORK_BOARD.md", "ORIENTATION.md", "MEMORY.md"):
    p = os.path.join(M, f)
    live += os.path.getsize(p) if os.path.isfile(p) else 0
if live > LIMIT:
    print("SIZE_WARNING: live memory is", live, "bytes, the limit is", LIMIT,
          "- set ROTATE = True in the next patch")
