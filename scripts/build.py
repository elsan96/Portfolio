#!/usr/bin/env python3
"""Build the deployable site into dist/.

site/index.html carries a placeholder instead of the portrait. This puts the
real one (portrait.png, kept out of git) back in and copies the other files.
Always deploy dist/, never site/.
"""
import base64
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
DIST = ROOT / "dist"
PORTRAIT = ROOT / "portrait.png"
PORTRAIT_VAR = re.compile(r'var Cl="data:image/[^"]*"')


def main():
    if not PORTRAIT.is_file():
        sys.exit("portrait.png is missing from the repository root; nothing was built.")

    html = (SITE / "index.html").read_bytes().decode("utf-8")
    encoded = base64.b64encode(PORTRAIT.read_bytes()).decode("ascii")
    html, count = PORTRAIT_VAR.subn(f'var Cl="data:image/png;base64,{encoded}"', html)
    if count != 1:
        sys.exit(f"Expected one portrait slot in site/index.html, found {count}; nothing was built.")

    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(SITE, DIST)
    (DIST / "index.html").write_bytes(html.encode("utf-8"))
    print(f"Built {DIST}")


if __name__ == "__main__":
    main()
