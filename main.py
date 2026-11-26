"""Rename the Planet.

Entry: one line, under 200 characters, giving a planet of our solar system
a funny new name and saying why in the same breath.

Mars is renamed "The Show-Off": its volcano Olympus Mons stands 22 km tall
-- two and a half Everests in a trench coat -- looking down on the weather.
The line is 142 characters, a single line, written with no trailing newline.

The program writes the line to ``entry.txt`` inside
``$MAKEFUN_OUTPUT_DIR`` (default ``/output``).
"""

import os

LINE = "Mars, now 'The Show-Off': its volcano Olympus Mons stands 22 km tall \u2014 two and a half Everests in a trench coat \u2014 looking down on the weather."


def main() -> None:
    """Write the entry line to entry.txt."""
    # Gate guard: the entry must be 1-200 characters, a single line, with no
    # trailing newline and not only whitespace -- the sealed scorer rejects
    # anything else, so fail loudly here instead of shipping a bad file.
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert not LINE.endswith("\n"), "entry must have no trailing newline"
    assert LINE.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
