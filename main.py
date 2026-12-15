"""Lock the Character, Lock the Look.

Writes one reusable AI video formula to /output/entry.txt: a numbered recipe
that keeps an original character on model across shots, holds one voice, and
finishes the picture and sound cleanly. Offline and deterministic: no network,
no input, same bytes every run.
"""

import os
import sys

FORMULA = """TOVA FORMULA (original; swap anchors to reuse)
1 SHEET: turnaround+6 expressions+poses. Anchors: round face, teal eyes, 3 freckles L cheek, copper bob+cowlick, mustard raincoat, red scarf, 4 heads tall, #B5532A #E0A526 #C8323C.
2 VOICE first: 1 clone (bright alto, 150wpm), fixed settings; record all lines; shot=line+12f.
3 PROMPT: TOVA+[anchors], [action/expression], [shot/lens/angle], [light key/time], [style 2D cel], [bg plate]. NEG: off-model, new outfit, recolor, extra limbs, text, morph.
4 LOCK: sheet as ref/IP-Adapter 0.7, LoRA 0.8 if supported; 1 seed/scene; fixed wardrobe+props; reuse bg plates; last frame->next shot (max 2; re-anchor); keep screen direction.
5 FINISH: lip-sync (front/3q)>deflicker>RIFE to 24fps>inpaint hands/eyes>Real-ESRGAN 2x>grade to palette. Mix: ambience/scene, J/L cuts, music ducked -12dB, SFX on contact frames. Export H.264 1080p24 CRF18, -14 LUFS.
6 QC each shot vs sheet. Fix: face drift->ref 0.85+reseed; flicker->denoise 0.35; lip lag->shift audio 2f."""

MAX_CHARS = 1000


def check(text: str) -> str | None:
    """Return why the gate would refuse the text, or None when it passes."""
    if not text.strip():
        return "formula is empty or only white space"
    if len(text) > MAX_CHARS:
        return f"formula is {len(text)} characters, the gate allows at most {MAX_CHARS}"
    return None


def main() -> int:
    text = FORMULA.strip()
    problem = check(text)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
