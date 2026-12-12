#!/usr/bin/env python3
"""Funniest loading screen tip for real life."""
import os

LINE = "Tip: Always save before a family dinner — dialogue choices are permanent, Mom has maxed Charisma, and \"I'm fine\" starts a three-hour unskippable cutscene."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
