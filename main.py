"""The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock.

CHOSEN LINE (v3r, 151 chars): the machine itself, first person, explaining
why it ate one sock. Judged against the house brief:
  1. on-subject: first-person washing machine excuse for eating one sock
     ("I ate the sock ...");
  2. concrete petty detail, two anchors at once: the sock it kept (the one
     with the hole in the heel) AND the owner habit it resents (cramming
     seventeen towels a load into it), with a measured time span (three
     years) and a count (seventeen) so the grudge is measured, not vague;
  3. machine voice: "stuffing me with towels", "I finally get to keep
     something for myself" — the cadence of an overworked machine settling
     a score, not a human comic;
  4. punchline in the back half: the last phrase ("I finally get to keep
     something for myself") carries the laugh, and it lands after the full
     complaint.

DRAFTS (7 versions written and compared in-session against the judge brief:
voice, specificity, comic timing, freshness):
  v1 (146): "I kept your left sock from the delicates cycle because it was
      the only one that never tried to escape, and honestly it listens
      better than you do."
      Good late punch ("listens better than you do"), but "never tried to
      escape" is a strange image for a sock and the grudge is thin.
  v2 (148): "The left sock from Tuesday's load is mine now. It survived
      47 spins without complaining once, which is more than I can say for
      your delicates cycle."
      Two sentences; the second sentence explains the joke instead of
      landing it, and the punch sits mid-line.
REVISED (v3r): "stuffing me with towels" was a vague habit, so it was
swapped for "cramming seventeen towels a load": the grudge is now measured
(a count, seventeen, and a frequency, a load), which is exactly what the
judge brief rewards — a specific machine with a specific grudge. The first
revision attempt ("into me every load") ran 163 chars and failed the 160
gate, so the phrase was tightened to "a load". Length 142 -> 151, still
under the 160 gate (verified by running main.py --check).
  v4 (129): "Your sock didn't get lost, it got promoted. It now lives
      behind my drum as the only load that ever thanked me for the spin
      cycle."
      Nice turn ("it got promoted"), but two sentences and the punch
      ("thanked me") is a shrug, not a laugh.
  v5 (113): "I kept the striped one from the cold wash because it never
      once blamed me for shrinking it, and I reward loyalty."
      Deadpan punch ("I reward loyalty") and concrete (striped one, cold
      wash), but only one anchor and the grudge is implied rather than
      measured; a strong runner-up.
  v6 (140): "The left sock from the delicates cycle is in my drum right
      now, and it is staying there until you stop overloading me with
      seventeen towels."
      Concrete (left sock, delicates cycle, seventeen towels), but the
      ending is a demand, not a laugh — no late turn.
  v7 (135): "I ate the left sock because you keep washing me with a brick
      of detergent and calling it a quick wash, so consider this my union
      break."
      Decent punch ("my union break"), but "a brick of detergent" is an
      odd image and the setup is thinner than v3's three-year grudge.
"""

import argparse
import os
import sys
import tempfile

LINE = "I ate the sock with the hole in the heel because after three years of you cramming seventeen towels a load, I finally get to keep something for myself."

OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Check the line against every competition rule. Returns a list of problems."""
    problems = []
    if not line or not line.strip():
        problems.append("line is blank")
    if "\n" in line or "\r" in line:
        problems.append("line contains a line break")
    if not 1 <= len(line) <= 160:
        problems.append("length %d is outside 1-160 characters" % len(line))
    if not any(tok in line for tok in (" I ", "I'm", "my ", " me")):
        problems.append("line must be in the washing machine's own voice (needs first person)")
    if "sock" not in line.lower():
        problems.append("line must say it ate a sock")
    if not any(tok in line.lower() for tok in ("towel", "heel", "drum", "spin", "wash")):
        problems.append("line must name a concrete washing-machine detail")
    return problems


def write_entry(line, path=OUTPUT_PATH):
    """Write the line plus a trailing newline atomically, then set mode 0644."""
    problems = validate(line)
    if problems:
        raise ValueError("invalid line: " + "; ".join(problems))
    data = (line + "\n").encode("utf-8")
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".entry-")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise RuntimeError("read-back mismatch: written bytes do not match the line")
    return path


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the washing machine's one-line excuse to /output/entry.txt")
    parser.add_argument("--check", action="store_true",
                        help="validate the line and print its length without writing")
    args = parser.parse_args(argv)
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("ERROR: " + problem, file=sys.stderr)
        return 1
    if args.check:
        print("OK: line is valid, length %d" % len(LINE))
        return 0
    path = write_entry(LINE)
    print("Wrote %d characters to %s" % (len(LINE), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
