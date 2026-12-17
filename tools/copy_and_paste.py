#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Generate and check the copy-and-paste parts, and check the pinned start prompt.

How to release: see RELEASING.md. In short: python3 tools/copy_and_paste.py, commit,
python3 tools/copy_and_paste.py --pin, commit. The GitHub Actions workflow runs
--check and --check-pin on every pull request and every push to main.
"""
import hashlib, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "copy-and-paste"
MAX_CHARS = 12000
RAW = "https://raw.githubusercontent.com/polyagentous/polyagentous/"
PASTE_1 = "references/fixed-wordings/paste-1-start-prompt.md"
RELEASES = "RELEASES.md"
RELEASES_URL = RAW + "main/" + RELEASES
COMPARE = "https://api.github.com/repos/polyagentous/polyagentous/compare/main..."
REPO = "https://github.com/polyagentous/polyagentous"
LANDING = "https://polyagentous.github.io"
EXACT = {REPO, RAW.rstrip("/"), "https://github.com", "https://creativecommons.org", LANDING, LANDING + "/",
         LANDING + "/logo-light.svg", LANDING + "/logo-dark.svg", LANDING + "/diagram.svg"}
ALLOWED = (RAW, REPO + "/", COMPARE.rstrip("."), "https://creativecommons.org/", "http://creativecommons.org/", "https://wiki.creativecommons.org/",
           "https://opensource.org/", "https://docs.github.com/")
END_LINE = re.compile(r"^End of (\S+): (\d+) lines\.$")
CHECKSUM_RULE = ("SHA-256 of the lines between the start and end markers, each with trailing whitespace removed, "
                 "joined with line feeds, no final line feed, blank lines at the start and end ignored, "
                 "encoded as UTF-8 without Unicode normalisation")


ORDER = ["journey/part-1", "journey/part-2", "journey/part-3", "journey/part-4", "journey/afterwards",
         "fixed-wordings/paste-1", "fixed-wordings/paste-2", "fixed-wordings/paste-3", "fixed-wordings/ping",
         "fixed-wordings/final-lines", "pack/", "safety/"]


def sources():
    """Every reference and template file, found mechanically, in a fixed order."""
    def key(p):
        rel = p.relative_to(ROOT / "references").as_posix()
        rank = next((i for i, o in enumerate(ORDER) if rel.startswith(o)), len(ORDER))
        return (rank, rel)
    refs = sorted((ROOT / "references").rglob("*.md"), key=key)
    files = ["SKILL.md"] + [p.relative_to(ROOT).as_posix() for p in refs]
    files += sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / "templates").rglob("*.md"))
    return files


def check_skill_map():
    """Every reference and template is named in SKILL.md, and every path SKILL.md names exists."""
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    missing = [f for f in sources()[1:] if
               (f[len("references/"):] if f.startswith("references/") else f[len("templates/"):-3]) not in skill]
    named = re.findall(r"\b((?:journey|fixed-wordings|pack|safety)/[\w.-]+\.md)", skill)
    absent = [n for n in named if not (ROOT / "references" / n).exists()]
    listed = re.search(r"^Templates:.*?\.md: (.*)$", skill, re.M)
    if not listed:
        sys.exit("SKILL.md has no template list.")
    for name in re.findall(r"([0-9a-z][\w-]*)(?: \([^)]*\))?(?:,|\.$)", listed.group(1).replace("and ", "")):
        if not (ROOT / "templates" / (name + ".md")).exists():
            absent.append("templates/%s.md" % name)
    if missing or absent:
        sys.exit("SKILL.md load map out of step. Not named: %s. Named but absent: %s." % (missing, absent))


def end_marks(fix=False):
    """Every skill file ends with "End of [path]: [N] lines.", N counting every line."""
    bad = []
    for f in sources():
        p = ROOT / f
        lines = p.read_text(encoding="utf-8").rstrip("\n").split("\n")
        body = lines[:-1] if END_LINE.match(lines[-1]) else lines
        while body and not body[-1].strip():
            body.pop()
        want = body + ["", "End of %s: %d lines." % (f, len(body) + 2)]
        if lines != want:
            bad.append(f)
            if fix:
                p.write_text("\n".join(want) + "\n", encoding="utf-8")
    return bad


def checksum(lines):
    lines = [l.rstrip() for l in lines]
    while lines and not lines[0]:
        lines.pop(0)
    while lines and not lines[-1]:
        lines.pop()
    return hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()


def skill_date():
    m = re.search(r'^\s+date: "([^"]+)"\s*$', (ROOT / "SKILL.md").read_text(encoding="utf-8"), re.M)
    if not m:
        sys.exit("SKILL.md has no metadata date")
    return m.group(1)


def build():
    lines = []
    for f in sources():
        lines.append("----- FILE: %s -----" % f)
        lines += [l.rstrip() for l in (ROOT / f).read_text(encoding="utf-8").rstrip("\n").split("\n")]
        lines.append("----- END OF FILE: %s -----" % f)
        lines.append("")
    chunks, cur, size = [], [], 0
    for line in lines:
        if cur and size + len(line) + 1 > MAX_CHARS:
            chunks.append(cur)
            cur, size = [], 0
        cur.append(line)
        size += len(line) + 1
    if cur:
        chunks.append(cur)
    chunks = [c[next(i for i, l in enumerate(c) if l):len(c) - next(i for i, l in enumerate(reversed(c)) if l)] for c in chunks]
    n, date, files, sums = len(chunks), skill_date(), {}, []
    for i, chunk in enumerate(chunks, 1):
        s = checksum(chunk)
        sums.append(s)
        files["part-%d-of-%d.txt" % (i, n)] = "\n".join([
            "POLYAGENTOUS SKILL, PART %d OF %d" % (i, n),
            "Skill date: %s. Lines between the markers: %d." % (date, len(chunk)),
            "Checksum: %s (%s)." % (s, CHECKSUM_RULE),
            "===== START OF PART %d OF %d =====" % (i, n),
            *chunk,
            "===== END OF PART %d OF %d =====" % (i, n),
        ]) + "\n"
    rows = "\n".join("| [Part %d of %d](%s) | %s |" % (i, n, name, s)
                     for i, (name, s) in enumerate(zip(files, sums), 1))
    files["README.md"] = (
        "# Copy-and-paste parts\n\n"
        "Purpose: the whole skill in numbered parts, for an AI that can't open links.\n\n"
        "Only take these parts from the official repository, github.com/polyagentous/polyagentous, opened yourself, never through a link someone sent you. You can also start from the friendly front door, polyagentous.github.io, which links to that official source. "
        "A fake copy can compute its own checksums, so a matching checksum proves the paste is complete, not that it's official.\n\n"
        "How to use them:\n\n"
        "1. Open each part below, copy everything in it, and paste it into your AI, in order, each part as its own message.\n"
        "2. Then paste the start prompt from the [main page](../README.md).\n\n"
        "Each part says its number, the skill date, how many lines it holds and its own checksum, and ends with an end marker. "
        "Your AI checks these before it starts and computes each checksum with a tool, or stops. This route makes a snapshot only.\n\n"
        "The checksum is the %s. The same checksums are listed below.\n\n"
        "Skill date: %s.\n\n"
        "| Part | SHA-256 checksum |\n| --- | --- |\n%s\n\n"
        "These parts are generated from SKILL.md, references and templates by tools/copy_and_paste.py. "
        "Don't edit them by hand.\n" % (CHECKSUM_RULE, date, rows))
    return files


def write():
    end_marks(fix=True)
    files = build()
    for old in OUT.glob("part-*-of-*.txt"):
        if old.name not in files:
            old.unlink()
    for name, body in files.items():
        (OUT / name).write_text(body, encoding="utf-8")
    print("Wrote %d parts." % (len(files) - 1))


def check():
    check_skill_map()
    files, bad = build(), end_marks()
    on_disk = {p.name for p in OUT.glob("part-*-of-*.txt")} | {"README.md"}
    bad += sorted(on_disk - set(files))
    for name, body in files.items():
        p = OUT / name
        if not p.exists() or p.read_text(encoding="utf-8") != body:
            bad.append(name)
    if bad:
        sys.exit("Out of date in copy-and-paste/: %s. Run python3 tools/copy_and_paste.py." % ", ".join(bad))
    print("Copy-and-paste parts match the sources.")


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)


def pinned():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    pins = re.findall(re.escape(RAW) + r"([0-9a-f]{40})/", readme)
    if len(pins) != 1:
        sys.exit("README needs exactly one start prompt pinned to a full commit (found %d)." % len(pins))
    return readme, pins[0]


def pin():
    readme, old = pinned()
    head = git("rev-parse", "HEAD").stdout.strip()
    (ROOT / "README.md").write_text(readme.replace(RAW + old + "/", RAW + head + "/"), encoding="utf-8")
    with open(ROOT / RELEASES, "a", encoding="utf-8") as out:
        out.write("- %s\n" % head)
    print("README pinned to %s, and added to %s." % (head, RELEASES))


def check_pin():
    readme, sha = pinned()
    if git("cat-file", "-e", sha + "^{commit}").returncode != 0:
        sys.exit("The pinned commit %s isn't in this repository." % sha)
    if git("merge-base", "--is-ancestor", sha, "HEAD").returncode != 0:
        sys.exit("The pinned commit %s isn't in this branch's history (squashed or rebased?). Run --pin and commit the README." % sha)
    changed = set(filter(None, git("diff", "--name-only", sha, "HEAD").stdout.split("\n")))
    if changed - {"README.md", RELEASES}:
        sys.exit("Files changed since the pinned commit %s. Run --pin after committing." % sha)
    old_readme = git("show", sha + ":README.md").stdout
    old_pin = re.findall(re.escape(RAW) + r"([0-9a-f]{40})/", old_readme)
    if len(old_pin) != 1 or old_readme.replace(RAW + old_pin[0] + "/", RAW + sha + "/") != readme:
        sys.exit("The README changed since the pinned commit beyond the pin itself.")
    old_rel = git("show", sha + ":" + RELEASES).stdout.split("\n")
    rel = (ROOT / RELEASES).read_text(encoding="utf-8").split("\n")
    entry = re.compile(r"- [0-9a-f]{40}")
    first = next((i for i, l in enumerate(old_rel) if entry.fullmatch(l)), len(old_rel))
    head_old = [l for l in old_rel[:first] if l]
    same_head = [l for l in rel if l][:len(head_old)] == head_old
    entries = [l for l in rel if entry.fullmatch(l)]
    if not same_head or [l for l in rel if l] != head_old + entries \
            or "- %s" % sha not in rel:
        sys.exit("%s must keep its header and list only release commits, including the pinned %s." % (RELEASES, sha))
    prompt = re.search(r"~~~\n(POLYAGENTOUS\n.*?)\n~~~", (ROOT / PASTE_1).read_text(encoding="utf-8"), re.S).group(1)
    expected = prompt.replace("[pinned address]", RAW + sha + "/SKILL.md")
    if "~~~text\n" + expected + "\n~~~" not in readme:
        sys.exit("The README start prompt differs from Paste 1.")
    branch = re.compile(r"github(usercontent)?\.com/[^\s)]*/(blob|tree|raw|main|master|refs/heads)(?=[/\s)\"'>#?]|$)", re.M)
    for name in filter(None, git("ls-files", "-z").stdout.split("\0")):
        try:
            text = (ROOT / name).read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        if branch.search(text.replace(RELEASES_URL, "")):
            sys.exit("%s links to a branch instead of a pinned commit." % name)
        bare = re.findall(r"(?<![\w@./-])((?:[a-z0-9-]+\.)+(?:com|org|net|io|ai|dev|app|co|me|ly|gl|gg|to|xyz|info|link|page|site)\b[^\s)\]\"'>`]*)", text, re.I)
        for url in re.findall(r"https?://[^\s)\"'>`]+", text) + ["https://" + b for b in bare]:
            url = url.rstrip(".,;:")
            if url not in EXACT and not url.startswith(ALLOWED):
                sys.exit("%s links outside the allowlist: %s" % (name, url))
            if re.match(re.escape(RAW) + r"[0-9a-f]{40}/", url) and RAW + sha + "/" not in url:
                sys.exit("%s has a pinned address other than the README's." % name)
    print("Start prompt pinned to %s, in this branch's history and matching the current skill." % sha)


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    {"": write, "--check": check, "--pin": pin, "--check-pin": check_pin}.get(arg, lambda: sys.exit("Unknown option"))()
