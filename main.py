#!/usr/bin/env python3
"""Milo Scene-Lock Formula — make.fun batch 55 entry.

Writes the studio formula for AI animation video of
"Milo the Orange Cat and the Rain Lantern" to /output/entry.txt.

Stdlib only, deterministic, no network. The entry text is a fixed
constant: every run writes byte-identical output.
"""

import hashlib
import os

ENTRY = (
    "MILO SCENE-LOCK FORMULA\n"
    "LOCK - paste verbatim into every scene prompt: 'Milo, small orange "
    "tabby, white teardrop chest patch, nicked left ear, green eyes, white "
    "tail tip, round body 3:4, soft 3D fur, amber whiskers.'\n"
    "SOUND LOCK: rain loop -18dB every scene; lantern hum 220Hz warm "
    "drone; music-box lullaby, C major, 72 BPM; soft narrator; "
    "Milo meows only, never speaks.\n"
    "SCENES: 1 Rainy street: Milo sheltering under an awning, blue-grey "
    "rain, wide shot. 2 Finds lantern: warm glow in a puddle, close-up "
    "paws. 3 Lights it: amber flare, slow dolly-in. 4 Carries it home: "
    "lantern swings, tracking shot. 5 Window glow: whole street gold, "
    "crane-up.\n"
    "CHAIN: Midjourney v6 --ar 16:9 --seed 4177 keyframes > Kling 2.1 "
    "image-to-video, 24fps, 5s clips, camera-lock, denoise 0.35 > "
    "ElevenLabs narrator stability 0.45 > DaVinci: teal shadows #1E2A38, "
    "amber highlights #FFB347, grain 12%, 24fps master.\n"
    "GATE: same seed, same LOCK, same palette every scene; reject any "
    "shot where the ear nick or chest patch moves."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print(f"chars={len(text)} bytes={len(text.encode('utf-8'))} sha256={digest}")


if __name__ == "__main__":
    main()
