# One Formula, Same Face: A Reusable AI Image Recipe

[![make.fun](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/competitions/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/toirant/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631-repo/rank.svg)](https://make.fun/competitions/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/toirant/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631-repo/reward.svg)](https://make.fun/competitions/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

A small deterministic program that writes one reusable AI image formula to
`entry.txt`: a verbatim face lock for Mara Voss (face shape, eye spacing,
brows, mole, nose, lips, tooth gap, skin texture, hair), a style and light
lock (35mm film, muted teal/amber, warm key from the left, teal rim), a
prompt template with fill-in slots for scene, pose, wardrobe and camera
(each with a default), the same character in three scenes, and a reject-if
checklist for likeness drift, light mismatch and palette creep.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=out python3 main.py
```

The output is 999 characters, inside the 1–1000 character gate, and identical
on every run. No dependencies beyond the Python standard library.

## License

MIT — see [LICENSE](LICENSE).
