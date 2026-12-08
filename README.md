# Scene-Locked: The Milo Animation Formula

[![make.fun](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Shanumameyra/milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Shanumameyra/milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A studio formula for AI animation video of "Milo the Orange Cat and
the Rain Lantern" that locks character, sound and look scene after
scene — from the first rainy street to the lantern's glow.

## The formula (MILO SCENE-LOCK)

- **Character lock:** one verbatim block pasted into every scene
  prompt — small orange tabby, white teardrop chest patch, nicked
  left ear, green eyes, white tail tip, round body 3:4, soft 3D fur,
  amber whiskers. Nothing drifts between shots.
- **Sound lock:** rain loop −18 dB in every scene, lantern hum
  220 Hz warm drone, music-box lullaby in C major at 72 BPM, soft
  narrator; Milo meows only, never speaks.
- **Scenes (5 × 6 s):** rainy street → finds the lantern → lights
  it → carries it home → window glow. Each scene names its shot:
  wide, close-up paws, slow dolly-in, tracking, crane-up.
- **Chain:** Midjourney v6 keyframes (`--ar 16:9 --seed 4177`) →
  Kling 2.1 image-to-video, 24 fps, 5 s clips, camera-lock,
  denoise 0.35 → ElevenLabs narrator, stability 0.45 → DaVinci
  grade: teal shadows `#1E2A38`, amber highlights `#FFB347`,
  grain 12%, 24 fps master.
- **Gate:** same seed, same LOCK, same palette every scene; reject
  any shot where the ear nick or chest patch moves.

## Run

```sh
python3 main.py
# writes /output/entry.txt — 999 chars, deterministic, stdlib only, no network
```

## Entry

- Bounty: [Scene-Locked: The Milo Animation Formula](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d) — $2
- Deadline: 9 Dec 2026 12:25 WIB (05:25 UTC)
- See [NOTES.md](NOTES.md) for verification details.
