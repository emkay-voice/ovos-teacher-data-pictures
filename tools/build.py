# SPDX-License-Identifier: Apache-2.0 (the script; the pictures it writes are CC BY 4.0)
"""Build the picture pack from Twemoji's SVGs.

    python tools/build.py <twemoji assets/svg> <emoji-test.txt> ovos_teacher_data_pictures/data

<twemoji assets/svg> is ``assets/svg`` of https://github.com/jdecked/twemoji,
<emoji-test.txt> is Unicode's list of emoji with their names
(https://unicode.org/Public/<version>/emoji/emoji-test.txt). Every picture
gets its Unicode name. Skin tone variants are left out (the plain one is
kept): one picture per thing is enough, and it halves the size. Written,
gzipped, tab separated, one picture per line:

    pictures.tsv.gz   name (lower case), emoji, group, SVG (viewBox 0 0 36 36, one line)
"""
import gzip
import os
import re
import sys

TONES = {"1f3fb", "1f3fc", "1f3fd", "1f3fe", "1f3ff"}
LINE = re.compile(r"^([0-9A-F ]+);\s*fully-qualified\s*#\s*(\S+)\s+E[\d.]+\s+(.+)$")


def log(*a):
    print(*a, file=sys.stderr, flush=True)


def svg_file(svg_dir, codes):
    codes = [c.lstrip("0") or "0" for c in codes]   # Twemoji names keycaps "31-20e3"
    for name in ("-".join(codes), "-".join(c for c in codes if c != "fe0f")):
        path = os.path.join(svg_dir, f"{name}.svg")
        if os.path.isfile(path):
            return path
    return None


def one_line(svg):
    svg = re.sub(r"<\?xml[^>]*\?>", "", svg)
    return re.sub(r"\s*\n\s*", " ", svg).replace("\t", " ").strip()


def main(svg_dir, emoji_test, out):
    os.makedirs(out, exist_ok=True)
    group, rows, missing = "", [], 0
    with open(emoji_test, encoding="utf-8") as f:
        for line in f:
            if line.startswith("# group:"):
                group = line.split(":", 1)[1].strip()
                continue
            m = LINE.match(line.strip())
            if not m:
                continue
            codes = m.group(1).lower().split()
            if TONES & set(codes) or group == "Component":
                continue
            path = svg_file(svg_dir, codes)
            if not path:
                missing += 1
                continue
            with open(path, encoding="utf-8") as s:
                rows.append((m.group(3).strip().lower(), m.group(2), group, one_line(s.read())))
    with gzip.open(os.path.join(out, "pictures.tsv.gz"), "wt", encoding="utf-8", compresslevel=9) as f:
        for row in rows:
            f.write("\t".join(row) + "\n")
    log(f"done: {len(rows)} pictures, {missing} without a picture")


if __name__ == "__main__":
    main(*sys.argv[1:4])
