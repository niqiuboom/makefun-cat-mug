"""Innocent Cat, Spilled Coffee - make.fun entry generator.

Reads the bundled artwork next to this file and writes it to
/output/entry.png as required by the competition rules.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry-asset.jpg")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
# Artwork: AI-generated illustration, 1024x1024 JPEG, cat beside a
# knocked-over mug with spilled coffee, innocent expression.
