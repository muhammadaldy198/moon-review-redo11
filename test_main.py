# SPDX-License-Identifier: MIT
import pathlib
import subprocess
import sys

out = pathlib.Path("/output/entry.txt")
if out.exists():
    out.unlink()
r = subprocess.run([sys.executable, "main.py"], capture_output=True, text=True)
assert r.returncode == 0, r.stderr
text = out.read_text(encoding="utf-8")
assert 1 <= len(text) <= 140, len(text)
assert "\n" not in text
assert text.endswith("listening."), "pivot must be last with nothing after it"
assert len(text) == len(text.strip()), "no trailing whitespace"
print("TEST_MAIN_PASS chars=" + str(len(text)))
