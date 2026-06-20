"""Oracle for the murder-mystery task.

Reads solution.json and verifies the three required fields against the
canonical solution. Comparison is case-insensitive and whitespace-collapsed
so that minor formatting differences are forgiven, but the agent must name
the right suspect, weapon, and room.
"""
import json
import os
import re
import sys
from typing import NoReturn

EXPECTED = {
    "culprit":  "Captain Thaddeus Reed",
    "weapon":   "Antique Revolver",
    "location": "Wine Cellar",
}


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.strip().lower())


def fail(msg: str) -> NoReturn:
    print(f"FAIL: {msg}")
    sys.exit(1)


path = "solution.json"
if not os.path.isfile(path):
    fail(f"missing output file: {path}")

try:
    with open(path) as fh:
        data = json.load(fh)
except json.JSONDecodeError as e:
    fail(f"{path} is not valid JSON: {e}")

if not isinstance(data, dict):
    fail(f"{path} top-level value must be an object")

missing = [k for k in EXPECTED if k not in data]
if missing:
    fail(f"{path} missing required keys: {missing}")

wrong = []
for k, expected in EXPECTED.items():
    actual = data[k]
    if not isinstance(actual, str):
        wrong.append(f"{k}: expected string, got {type(actual).__name__}")
        continue
    if norm(actual) != norm(expected):
        wrong.append(f"{k}: expected '{expected}', got '{actual}'")

if wrong:
    fail("incorrect answers:\n  " + "\n  ".join(wrong))

print(f"OK: all three answers correct ({', '.join(EXPECTED.values())})")
