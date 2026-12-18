#!/usr/bin/env python3
"""Write a beginner Black Opium-inspired perfume recipe to entry.txt.

The recipe is an original interpretation of the publicly known notes:
black coffee, vanilla, jasmine, orange blossom, pear, pink pepper,
patchouli, and cedar. It is not the original commercial formula.
"""

import os
import tempfile
from pathlib import Path

ENTRY = """Black Opium-inspired beginner perfume, 30 g batch (not the original formula).
Weigh on a 0.01 g scale into clean glass:
black coffee absolute 0.60 g; vanilla absolute 1.20 g; jasmine absolute 0.45 g; orange blossom absolute 0.45 g; pear accord (pear-ester blend) 0.30 g; pink pepper essential oil 0.15 g; patchouli essential oil 0.45 g; cedarwood essential oil 0.60 g; perfumer's alcohol 25.80 g. Total 30.00 g (~14% fragrance).
Mix patchouli, cedar, coffee and vanilla first; swirl. Add jasmine and orange blossom, then pear and pink pepper. Add alcohol, cap, shake gently 1 minute. Rest 24 h, shake again; if cloudy, chill overnight and paper-filter.
Macerate/cure capped, dark and cool, 2-4 weeks: shake daily in week 1, then weekly. Decant to a spray bottle; rest 48 h before use.
Safety: patch-test 1 spray inside the elbow, wait 24-48 h; stop if red or itchy. Avoid eyes, broken skin and children; keep from flame/heat. External use only; dilute with more alcohol if too strong.
"""

# Every publicly known note must be represented by a real material above.
REQUIRED_NOTES = (
    "black coffee",
    "vanilla",
    "jasmine",
    "orange blossom",
    "pear",
    "pink pepper",
    "patchouli",
    "cedar",
)


def validate(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")  # raises if the text is not encodable
    lowered = text.lower()
    missing = [note for note in REQUIRED_NOTES if note not in lowered]
    if missing:
        raise ValueError(f"entry is missing notes: {', '.join(missing)}")


def ensure_parent_dir(parent: Path) -> None:
    """Create missing parent directories world-traversable (0755).

    Directories that already exist (e.g. the grader's output mount) are
    left untouched; only directories this program creates are chmodded,
    so a restrictive umask cannot hide the entry from another user.
    """
    missing: list[Path] = []
    cursor = parent
    while not cursor.exists():
        missing.append(cursor)
        if cursor.parent == cursor:
            break
        cursor = cursor.parent
    parent.mkdir(parents=True, exist_ok=True)
    for created in missing:
        os.chmod(created, 0o755)


def write_atomically(output: Path, text: str) -> None:
    """Write via a temp file in the same directory, then rename.

    mkstemp creates the temp file mode 0600, and os.replace preserves
    that mode, so the final entry would be unreadable by a grader
    running as a different user. Chmod the temp file to 0644 before
    the rename so the published entry is world-readable.
    """
    ensure_parent_dir(output.parent)
    fd, tmp_name = tempfile.mkstemp(dir=output.parent, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, output)
        # Belt and braces: assert the published mode on the target too.
        os.chmod(output, 0o644)
    except BaseException:
        Path(tmp_name).unlink(missing_ok=True)
        raise


def main() -> None:
    validate(ENTRY)
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    write_atomically(output, ENTRY)


if __name__ == "__main__":
    main()
