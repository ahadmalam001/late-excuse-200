# Funniest One-Line Excuse for Being Late
#
# Entry program for the make.fun bounty "Funniest One-Line Excuse for Being Late"
# (u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab).
#
# What it does: it writes one line (at most 200 characters) to
# /output/entry.txt, exactly as the bounty asks. The house judge
# compares that line against other entries two at a time.
#
# Standard library only, no network, deterministic: the same line
# every run.

import os

# The one line (175 characters, inside the 1-200 gate).
LINE = 'I left on time, but my calendar invite moved itself an hour earlier, my cat sat on my keys like a tiny bouncer, and the bus driver waved at me — from inside the departing bus.'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
