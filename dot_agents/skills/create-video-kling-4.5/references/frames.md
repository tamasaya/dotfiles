# Start and end frames

Kling 4.5 accepts a start frame, or a start frame and an end frame. These images are the only way to lock a character's exact look and the opening composition.

## Which model makes the frame

| Need | Model | Why |
|---|---|---|
| Cinematic opening, mood, lighting | **Soul Cinema** (16:9) | Strong composition and light; the team behind Kling recommends it for start frames |
| Exact characters from a sheet, edits, end frames | **Nano Banana 3** (16:9) | Takes reference images, edits an existing frame faithfully |
| Fixing a broken frame | **Nano Banana 3** | Repaint only the broken part |

## Start-frame image prompt (template)

```
A single frame from a <style from STYLE block, in one sentence>, 16:9.
<FIRST FRAME block content, rewritten as a still: camera position, FOV feel, tilt, who is on which third, the action frozen mid-motion, the big/medium/small masses, the lit pocket>.
<Characters with exact looks from CHARACTERS>.
<Location details visible in this frame>.
<Lighting lock>.
Motion frozen mid-action with smear or speed lines only where the style uses them. No text, no logos, no watermark, no speech bubbles.
```

Rules:
- The Kling prompt's FIRST FRAME block must describe the same image. If you change one, change both.
- Open on action already happening; a static pose makes a slow start.
- Characters must be fully readable (faces, hands, signature accessory) — the video can only keep what the frame shows.

## End-frame image prompt (made as an edit of the start)

Make the end frame **in Nano Banana 3 with the start frame attached**, so the background and characters match:

```
Same scene, same characters, same style, same lighting and background as image 1. Change only: <camera now at … / the character now … / the object now …>. Keep every outfit, colour and accessory identical. No text, no logos.
```

Rules:
- Use start + end for continuous moves (a push-in, an orbit, a reveal) and for a precise final pose.
- **Do not force an end frame on big physical action** (punches, explosions, transformations): it causes morphing. Use start frame only there.
- Short clips (3–10 s) obey end frames best. Do not join two shots across a cut with one start/end pair.

## Kling prompt in frame modes

- FIRST FRAME: "matches the start image: <shot size, angle, composition>".
- OPTICS: name the move and, with an end frame, the end framing ("ends on a low close-up of SAE on the right third, matching the end image").
- CONSTRAINTS: "same faces, hair and outfits as the start frame throughout".
