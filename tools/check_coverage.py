"""Verify the coverage map against the blueprint it claims and the files on disk.

WHY THIS EXISTS. The coverage map is the book's answer to "where should I spend
an evening", and the README points readers at it for exactly that. It states
that all 39 skills are covered and which chapter owns each one. Nothing checked
that the rows actually say so: a skill could be listed twice, or own a chapter
that is not on disk, or the stated total could drift from the rows beneath it
after an edit. The map is maintained by hand, so the promise needs an instrument.

It checks five things:

  * every skill in a domain table is owned by exactly one chapter
  * every chapter the map names as an owner exists in the chapters directory
  * every chapter on disk is named somewhere in the map
  * the seven domain weights sum to 100
  * the stated skill total matches the skills actually listed

ORIGIN. Adapted from tools/check_coverage.py in claude-certified-developer-guide,
written by the session revising that book on 2026-11-30, which proposed it after
finding its own README promising an invariant that nothing enforced. The parsing
differs because the two maps differ: that book numbers its skills (`**4.2**`),
this one names them; that book has eight domains, this one seven.

TWO TABLES SHARE A SHAPE HERE, which is why the weight pattern is strict. The
reweighting table rows read `| 1 Solution Design and Architecture | 17% | **18%** | +1 |`
and the allocation table rows read `| 3 Integration | **21**% | 6, 7, 9 |`.
Only the second is the one to total, so the pattern requires the bolded percent
in the SECOND cell.

Usage:  python tools/check_coverage.py [book/chapters]
Exit:   0 clean, 1 defects found, 2 bad usage.
"""
import io
import os
import re
import sys

SKILL_ROW = re.compile(r"^\|\s*\*\*([^*]+)\*\*")
WEIGHT_ROW = re.compile(r"^\|\s*(\d)\s+([^|]+?)\s*\|\s*\*\*(\d+)\*\*%\s*\|")
CHAPTER_REF = re.compile(r"Chapter\s+(\d+)")
TOTAL = re.compile(r"Total skills:\s*\*\*(\d+)\*\*")
EXPECT_DOMAINS = 7


def cells(line):
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    return [c.strip() for c in s.split("|")]


def main(argv):
    chapters_dir = argv[0] if argv else "book/chapters"
    if not os.path.isdir(chapters_dir):
        print("check_coverage: %s is not a directory" % chapters_dir,
              file=sys.stderr)
        return 2
    path = os.path.join(chapters_dir, "95-coverage-map.md")
    if not os.path.isfile(path):
        print("check_coverage: no coverage map at %s" % path, file=sys.stderr)
        return 2

    on_disk = {}
    for f in sorted(os.listdir(chapters_dir)):
        m = re.match(r"^(\d\d)-.*\.md$", f)
        if m and m.group(1) not in ("00", "95", "96"):
            on_disk[int(m.group(1))] = f

    text = io.open(path, encoding="utf-8").read()
    owners, weights, problems = {}, {}, []

    for line in text.split("\n"):
        m = SKILL_ROW.match(line)
        if m:
            c = cells(line)
            if len(c) < 3:
                continue                      # not a skill row; some other table
            name = re.sub(r"\*\*", "", c[0]).split(",")[0].strip()
            owned = c[1]
            chs = [int(x) for x in CHAPTER_REF.findall(owned)]
            if name in owners:
                problems.append("skill %r is listed twice" % name)
            elif len(chs) != 1:
                problems.append("skill %r names %d owning chapters, expected 1: %r"
                                % (name, len(chs), owned[:70]))
            else:
                owners[name] = chs[0]
            continue
        m = WEIGHT_ROW.match(line)
        if m:
            weights[int(m.group(1))] = (int(m.group(3)), m.group(2))

    for name, ch in sorted(owners.items()):
        if ch not in on_disk:
            problems.append("skill %r is owned by Chapter %d, which is not on disk"
                            % (name, ch))

    named = set(int(c) for c in CHAPTER_REF.findall(text))
    for ch, f in sorted(on_disk.items()):
        if ch not in named:
            problems.append("Chapter %d (%s) is on disk and the map never names it"
                            % (ch, f))

    if len(weights) != EXPECT_DOMAINS:
        problems.append("found %d domain weight rows, expected %d"
                        % (len(weights), EXPECT_DOMAINS))
    total_w = sum(v for v, _ in weights.values())
    if weights and total_w != 100:
        problems.append("domain weights sum to %d, not 100 (%s)"
                        % (total_w, ", ".join("%d=%d%%" % (d, v)
                                              for d, (v, _) in sorted(weights.items()))))

    m = TOTAL.search(text)
    if not m:
        problems.append("the map does not state a skill total")
    elif int(m.group(1)) != len(owners):
        problems.append("map states %s skills, but %d rows were parsed"
                        % (m.group(1), len(owners)))

    print("check_coverage: %d skill(s), %d domain(s), %d chapter(s) on disk"
          % (len(owners), len(weights), len(on_disk)))
    for p in problems:
        print("  %s" % p)
    print("\ncheck_coverage: %d defect(s)" % len(problems))
    print("""
COVERS:        that the map's rows are internally consistent and point at files
               that exist: one owner per skill, owners on disk, no orphan
               chapter, weights totalling 100, stated total matching the rows.
DOES NOT COVER: whether a skill is ACTUALLY covered by the chapter that claims
               it, whether the weights match the published blueprint, or
               whether the right chapter was named. Those need the guide open
               beside the map.""")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
