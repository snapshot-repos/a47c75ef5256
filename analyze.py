"""Stdlib-only script with no pip manifest (no requirements.txt / pyproject /
setup.cfg), so there is nothing for the unused-dependency scanner to read."""

import json
from pathlib import Path


def summarize() -> dict:
    return {"python_files": sorted(p.name for p in Path(".").glob("*.py"))}


if __name__ == "__main__":
    print(json.dumps(summarize()))
