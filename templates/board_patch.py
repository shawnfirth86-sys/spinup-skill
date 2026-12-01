import sys, hashlib, os, re, time
# Board patch for {{PROJECT}}. REPLACE THIS LINE: whose word, and what changes.
# Use: copy this file into the planner scratchpad with the Write tool (never a heredoc),
# fill EXP_MD5, EDITS and CP, then run the dry run and the real run chained:
#   python -I <this script> --dry && python -I <this script>
# Guards: md5 of the board you read, one match per anchor, LF only, no control bytes,
# no secret-shaped strings, new lines <= MAXLEN, one sentinel, backup before write.
DRY = "--dry" in sys.argv
M = r"{{MEMORY_DIR}}"
BOARD = os.path.join(M, "WORK_BOARD.md")
BACKUPS = os.path.join(M, "docs", "archive", "board-backups")
EXP_MD5 = "PASTE_THE_MD5_OF_THE_BOARD_YOU_JUST_READ"
MAXLEN = 84
SENTINEL = "    (end of checkpoint log)"
T = time.strftime("%H:%M")
D = time.strftime("%Y-%m-%d")

# (old, new) pairs. Each old string must match the board exactly once.
EDITS = [
    # ("- REPO: ... HEAD: abc12345.\n", "- REPO: ... HEAD: def67890.\n"),
]

# The new checkpoint entry: 4-space indent, every line ends with \n. "" = no entry.
CP = ""
# CP = (f"    {T} {D} Owner: \"<the owner's words, verbatim>\". <What changed>.\n"
#       "    <More, within MAXLEN characters per line>.\n")

SECRET = re.compile(r"AIza[0-9A-Za-z_\-]{20,}|ghp_[0-9A-Za-z]{20,}|github_pat_"
                    r"|sk-[A-Za-z0-9_\-]{20,}|xox[abprs]-|-----BEGIN [A-Z ]*PRIVATE KEY")


def md5b(b):
    return hashlib.md5(b).hexdigest()


def rep(s, a, b):
    n = s.count(a)
    assert n == 1, (n, a[:70])
    return s.replace(a, b)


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

if DRY:
    print("DRY_OK", len(s.encode("utf-8")), "bytes", s.count("\n"), "lines")
    sys.exit(0)

os.makedirs(BACKUPS, exist_ok=True)
BK = os.path.join(BACKUPS, "WORK_BOARD.before_%s.md" % time.strftime("%Y%m%d-%H%M%S"))
assert not os.path.exists(BK), BK
with open(BK, "wb") as f:
    f.write(raw)
assert md5b(open(BK, "rb").read()) == EXP_MD5, "backup md5"
with open(BOARD, "w", encoding="utf-8", newline="") as f:
    f.write(s)
back = open(BOARD, "rb").read()
assert back == s.encode("utf-8"), "read-back"
print("PATCH_OK", len(back), "bytes, new md5", md5b(back), "backup", os.path.basename(BK))
