# Manga panels → anime

Two steps, two prompts per page. Deliver them exactly in this layout.

**The page rule: one manga page = one Kling prompt.** One page gives one clip, however many panels the page has. Three pages give three Kling prompts. Never write per-panel or per-shot Kling prompts.

---

## Step 1 · Generate the manga page in Nano Banana 3

One black-and-white page in **landscape 16:9**, with **three tall vertical panels side by side** (two to four if the scene needs it). The panels are the **key moments** of the clip, usually:
- **Panel 1:** scale or threat;
- **Panel 2:** the frozen face-to-face close-up just before the climax;
- **Panel 3:** the finishing blow.

These moments come back as beats in the Kling timeline, so viewers can compare page and anime side by side.

Layout of the prompt, one paragraph per item:

```
A single black-and-white manga page in landscape 16:9 format, divided into three tall vertical panels side by side, separated by clean white gutters with thin black borders.

Style: <manga genre>, <inking: bold/scratchy/fine>, <line quality>, heavy black shadows, dense screentone, dramatic speed lines and jagged impact bursts, <scale or mood>. No color, pure black ink on white paper.

Characters (consistent across all panels):
- <NAME>: <age, build, hair shape, face, every garment as shapes and light/dark values, weapon, injuries>.
- <NAME>: ...

Setting: <place, weather, destruction, atmosphere>.

PANEL 1 (left): <shot size and angle>. <who, where, pose, action, what fills the panel, speed lines>.

PANEL 2 (center): <...>.

PANEL 3 (right): <...>.

No text, no speech bubbles, no sound effect lettering, no watermark.
```

Rules:
- Describe outfits in black-and-white terms: light coat, dark lining, pale hair.
- Never copy an existing manga, character or costume. A reference may lend a *type* of outfit, never a specific design.

---

## Step 2 · Generate the clip in Kling 4.5

A plain-prose prompt with these headings, in this order. It is text to video; the manga page is the storyboard shown beside the result.

```
DURATION: <N> seconds. One continuous high-speed anime fight, no cuts to black. <How it opens: e.g. "starts at full speed in the middle of the fight, no intro, no slow motion at the start".>

STYLE: 2D hand-drawn Japanese TV anime action with high-end, extremely fluid animation focused on <kind of combat>. Bold smear frames, black-and-white flash frames on every clean hit, <debris material> flying in sharp chunks, wild free-moving camera, thick dynamic linework. <Lighting and palette.> <HERO>'s power is <colour A> and <ENEMY>'s is <colour B>. Never a single-color image. Speed ramps into slow motion only at the moments specified below. <Blood rule: none, or stylised glowing fluid in the enemy's colour.> Animated on twos, with bursts on ones for every clash. No text and no logos on screen.

SOUND: <the sound palette: hits, blocks, element sounds, roars, footsteps, environment>, sudden drops to total silence before the biggest hits. No music. (Or name a score.)

CHARACTERS:
- <HERO>: <full look in colour>. <How they fight.> <Where the power appears: only at the point of impact, never as an aura, if wanted.> <Personality in motion.> Voice: <language, pitch, tone>.
- <ENEMY>: <full look>. <Powers and attacks.> <Blood colour.> Voice: <...>.
- <SUMMONS / CREATURES>: <one line each>.

SETTING: <place, time of day, empty of people, how the chaos spreads>.

0–5s: <beat: camera, action, result>.
Sound: <the sounds of this beat>.

5–10s: ...
Sound: ...

(continue to the end, 6–10 beats; each beat names a camera: low-angle, tracking, FPV, orbit, crane, extreme close-up)

DIALOGUE (spoken in Japanese, exactly as written, no subtitles on screen):
0–5s, <WHO, how>: 「…」
...
```

Rules for the Kling prompt:
- **Open in motion.** No standoff and no slow intro, unless the scene is built on one.
- **One beat every 3–7 s**, each with its own `Sound:` line.
- **Two colours of power**, one per side, so no frame is a single colour.
- **Silence and a heartbeat before the biggest hits**, then black-and-white impact frames.
- **Panels become beats.** The page's panel 1, 2 and 3 moments must appear in the timeline, usually the threat in the middle and the face-to-face plus the final blow in the last 6–8 s.
- **3–6 short Japanese lines**, each tied to a time range, with no subtitles.
- **End on a held image:** the loser falling, the winner turning away, the wind.
- **No IP:** original characters, no studio or show names, no trademarked props.

Check it with `scripts/check_prompt.py`, which detects this format from the `DURATION:` line.

---

## Multi-page scenes

Page 2 and later follow the same two steps. Repeat the CHARACTERS text word for word. Page 2's clip starts where page 1's clip ended. In the edit, join the page clips with hard cuts and show each page beside its clip.

## Optional extras (only if asked)
- A colour **start frame** in Nano Banana 3, made from a panel, used as Kling's start frame for a tighter look.
- **Character turnaround sheets** to keep faces consistent across several pages.
