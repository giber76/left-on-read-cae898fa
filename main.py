"""Left on Read, One Sentence: Your Funniest Excuse.

Writes the single entry sentence (entry.txt, beside this file) verbatim
to /output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt when that
environment variable is set (for local runs outside the grader).

The judge brief asks for a genuinely funny excuse a real, slightly
chaotic person would actually type: a sharp unexpected turn, a
believable reason underneath, fresh wording over stock lines about
sleeping, bad wifi or a dead phone, and one clean sentence that
stands alone. The visible field crowded "replied in my head / filed
under sent", frozen peas, rehearsing casual, witness protection and
the nod, so this entry avoids all of those.

Revision history: v1 was a self-checkout cucumber accusation (funny,
but the derailment was the machine's fault, not the texter's); v2 a
four-minute voice note saved for a podcast-worthy commute (sharp, but
it excuses not listening, not leaving someone on read). v3, the
fitted sheet, won: everyone has lost that fight, the excuse is
believable because hands and dignity were genuinely occupied, and the
punchline turns the delay itself into the second joke -- by the time
the elastic released its prisoner, a normal reply had aged into a
late tax return, the one chore people avoid exactly this way.
173 characters, one sentence, inside the 1-240 gate, no links,
handles or personal details, no trailing newline.

v4 (pre-submit revision): the checks below now also enforce the
brief's "no links, no account handles, no file references" rule
directly, so a future edit to entry.txt cannot silently break it.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> int:
    line = (HERE / "entry.txt").read_text(encoding="utf-8")
    if not 1 <= len(line) <= 240:
        raise SystemExit(f"entry is {len(line)} characters, outside 1-240")
    if "\n" in line or line != line.strip():
        raise SystemExit("entry must be one unpadded line, no trailing newline")
    if line.count(".") != 1 or not line.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    lowered = line.lower()
    for forbidden in ("http://", "https://", "www.", "@", ".txt", ".py"):
        if forbidden in lowered:
            raise SystemExit(f"entry must carry no links, handles or file references ({forbidden!r} found)")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    if target.read_text(encoding="utf-8") != line:
        raise SystemExit("written entry does not match entry.txt")
    print(f"wrote {target} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
