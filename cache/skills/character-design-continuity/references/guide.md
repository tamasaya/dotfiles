# character-design-continuity

Выдержки из [generative-media-skills](https://github.com/calesthio/generative-media-skills/blob/8c85352d5d75d4dcbe58480bd138e37b9742bab1/skills/production/creative-direction/character-design-continuity/SKILL.md). Оригинал на английском, выбраны разделы по теме. Лицензия MIT находится в корне папки skills.

## Model-sheet substitutes for AI

In traditional animation, turnarounds, expression sheets, pose sheets, color sheets, and prop sheets keep artists on-model. For AI production, create an equivalent reference pack:

- Neutral full-body front, 3/4, side, and back views when possible.
- Neutral close-up portrait.
- Expression range: neutral, smile, anger, fear, surprise, sadness, concentration, brand-specific emotion.
- Pose/action range: default stance, walk/run, seated, reaching, holding signature prop, hero pose, small gesture.
- Costume sheet: default outfit plus approved variants.
- Hair/makeup/grooming sheet: front/side/back notes, color, texture, styling, facial hair, prosthetics.
- Prop sheet: scale, shape, material, which hand/side it appears on, and how it opens/closes or transforms.
- Palette chips and material descriptors.
- "Do not generate" sheet for frequent wrong variants.

For avatar or rigged animation, add pivot points, articulation limits, mouth shapes/visemes, blink style, idle posture, and any features that must deform consistently.

## Common failures and repairs

| Failure | Likely cause | Repair |
|---|---|---|
| Same outfit but different face | Costume over-specified, face under-specified | Add face/head anchors and use portrait reference or personalization. |
| Face stays, body/proportions drift | Portrait-only references | Add full-body references and body anchor paragraph. |
| Hair changes every shot | Hair described as mood adjective | Specify cut, length, part, texture, volume, color, accessories. |
| Scar/tattoo flips sides | Mirroring or screen-side ambiguity | State character-left/character-right and verify in QA. |
| Prop appears/disappears | Prop treated as decoration | Add prop to locked invariants and shot ledger. |
| Childlike or aged drift | Age cue weak or style pushes proportions | Lock age read, adult/child proportions, facial maturity cues. |
| Style consistency but identity drift | Style prompt too dominant | Separate style from identity. reduce artist/style references that override character anchors. |
| Exact likeness risk | Reference resembles real person/IP | Redesign anchors, remove distinctive markers, or obtain clearance. |
