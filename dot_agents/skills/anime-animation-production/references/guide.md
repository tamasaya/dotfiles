# anime-animation-production

Выдержки из [generative-media-skills](https://github.com/calesthio/generative-media-skills/blob/8c85352d5d75d4dcbe58480bd138e37b9742bab1/skills/production/content-formats/anime-animation-production/SKILL.md). Оригинал на английском, выбраны разделы по теме. Лицензия MIT находится в корне папки skills.

## 1.3 Sakuga, impact frames, smears, and the effects vocabulary

- **Sakuga** (作画, "drawing pictures"): in fan usage, a standout burst of highly fluid,
  detailed, virtuoso animation — the money shot. [Fact — term/definition per animation
  references, 2026-07-10.] Producing it means spending your fluidity budget on a short
  beat while keeping surrounding shots limited, so it contrasts.
- **Impact frame**: at the moment of a hit, one or two extreme frames — often a
  high-contrast, inverted, monochrome, or abstract "flash" drawing — inserted for
  1–3 frames to punch the collision. [Convention] In generation, produce as an inserted
  still or a hard cut, not as smooth motion.
- **Smear frames**: deliberately distorted, elongated in-between drawings that only
  exist for a frame or two to sell speed (a hand becomes a blur of multiple fingers).
  [Convention]
- **Speed lines / motion lines**: graphic straight or radial lines overlaid to indicate
  velocity or focus (radial "focus lines" for emphasis/reaction). Structural to the
  medium, not decoration. [Convention]
- **Effects animation (FX)**: fire, water, smoke, energy, and debris in the stylized
  "Kanada style" (angular, geometric flame/lightning shapes. "wakame"/seaweed-shaped
  shadows). [Convention — Kanada lineage.]
- **Bank shots / held cels**: reused animation (transformation sequences, stock attacks)
  and long holds on a single drawing with only a camera move or a mouth flap. [Convention]
  The mouth-flap-over-a-hold and the slow pan/zoom over a still are the workhorses of TV
  anime economy and are *easy* to reproduce with a still + a camera move.

## Cutting rhythm and shot types

- **The hold + camera-move shot.** A large fraction of TV anime is a *still* (or near-
  still) drawing with a slow pan, zoom, or rack, plus a mouth flap or hair sway. This is
  economical *and* the model reproduces it reliably: generate a strong still, then apply
  a slow Ken-Burns/parallax move. Use it for dialogue and establishing beats. [Convention
  + Heuristic]
- **Reaction inserts.** Anime cuts frequently to a brief static reaction (eyes widen,
  sweat drop, focus lines) — often 0.5–1s. Build these as short beats. they carry emotion
  and cover the fact that most shots are held. [Convention]
- **The 3-hit action beat.** Action often reads as: anticipation pose (hold) → fast
  in-between/smear (on ones) → impact frame + hold on the connect. Plan action as this
  spend-fluidity-then-hold cadence rather than uniform continuous motion. [Convention]
- **Establishing pillow shots (pan over background).** Slow drift across a painted
  background to set place/mood between scenes (the "pillow shot" / kire). [Convention]
