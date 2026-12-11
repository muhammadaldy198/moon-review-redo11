# SPDX-License-Identifier: MIT
"""One Line: The Moon's Review of Earth.

Writes the survivor one-liner to /output/entry.txt. Earth's tides
answer the Moon twice a day; its cities light up all night.
"""
import pathlib

LINE = "Your tides answer me twice a day; your cities answer me all night, and only one of those is listening."


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    assert LINE.endswith("listening."), "informative pivot must be the final token"
    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
