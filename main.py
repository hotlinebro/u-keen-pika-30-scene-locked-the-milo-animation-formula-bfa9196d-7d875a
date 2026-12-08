#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes one deterministic formula text to /output/entry.txt.
Stdlib only, no network, no secrets, no reads outside this repo.
"""

import os

ENTRY = (
    "MILO FORMULA\n"
    "CHARACTER LOCK: Milo, small orange tabby, round face, big amber eyes, "
    "white chest patch, short dark-tipped tail; same design in every shot.\n"
    "TEMPLATE: [Scene N] Milo [action] in [place]. Rain: steady drizzle, "
    "wet cobbles. Lantern: warm amber glow, soft hum. Camera: [shot]. "
    "Light: [key].\n"
    "SOUND LOCK: rain -18 dB always; lantern hum 60 Hz, -24 dB; piano "
    "72 BPM, same motif; no dialogue, narrator S1/S6 only.\n"
    "WORKFLOW: 1) Character sheet, 3 views. 2) Storyboard 6 scenes x 5 s. "
    "3) Image-to-video, seed 42, CFG 7.5, 24 fps, 16:9. 4) Upscale, denoise, "
    "teal-orange LUT. 5) Mix to -14 LUFS. 6) Drift check; redo shots where "
    "eyes, patch or tail differ.\n"
    "SCENES: S1 street, finds lantern; S2 alley, lantern lights; S3 bridge, heavier "
    "rain; S4 market, glow warms; S5 hill, brightest; S6 dawn, rain stops, "
    "glow stays.\n"
    "VISUAL LOCK: blue rain vs amber lantern every frame; low-angle "
    "close-ups; slow push-ins; grade locked before render."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
