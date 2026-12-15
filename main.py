"""Write one reusable AI image formula that locks face, style and light.

The formula is deliberately telegraphic: the 1,000-character gate rewards
checkable features over prose, so every line is either a lock to paste
verbatim, a slot that may change, a scene proving the lock, or a reject test.
"""

import os
from pathlib import Path

ENTRY = """Mara Voss, same face
FACE LOCK verbatim:[oval face,wide cheekbones,squared chin;deep-set amber eyes one width apart,straight brows,mole under left eye;straight nose,slight bump;thin upper/full lower lip,tooth gap;olive skin,pores,nose freckles;black centre-part jaw bob,no fringe]
STYLE+LIGHT LOCK:[35mm film,fine grain,muted teal/amber,no retouch;warm 3200K key left 45°,soft shadows;teal rim behind-right;low contrast]
USE:locks+{SCENE=tram stop}+{POSE=¾,eyes to lens}+{WARDROBE=rust coat}+{CAMERA=50mm,eye-level,waist-up}+'same woman,same face'.Change only {};new character=swap face bracket.Reuse seed/face-ref.
MARA x3:1)tram stop,rust coat,umbrella.2)night kitchen,cream sweater,pouring tea.3)desert road,denim jacket,squinting by pickup.
REJECT IF:mole/gap/brows moved;eye spacing/colour,hairline/parting drift;key not warm-left,rim not teal;neon/pastel creep,hard contrast,plastic skin;bad hands/ears/teeth.Fix:re-paste locks,lower creativity,raise face-ref;never edit face words per render."""


def main() -> None:
    """Write the formula to $OUTPUT_DIR/entry.txt (default /output)."""
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, gate is 1-1000"
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
