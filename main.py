"""Package the seven-day desk-break plan for the make.fun scorer."""
import json
import os
import sys
from pathlib import Path

CAP = 1000


def measure(blob):
    trimmed = blob.strip()
    return len(trimmed), trimmed != ""


def ship(blob, landing):
    landing.mkdir(parents=True, exist_ok=True)
    spot = landing / "entry.txt"
    spot.write_bytes(blob.encode("utf-8"))
    return spot


def main():
    origin = Path(__file__).resolve().parent / "entry.txt"
    blob = origin.read_text(encoding="utf-8")
    size, has_body = measure(blob)
    ok = has_body and size <= CAP
    note = {"valid": ok, "chars": size}
    note["topline"] = blob.splitlines()[0][:44] if blob.splitlines() else ""
    if ok:
        landing = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
        note["shipped_to"] = str(ship(blob, landing))
    print(json.dumps(note, ensure_ascii=True))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
