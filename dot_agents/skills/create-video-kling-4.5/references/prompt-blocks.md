# Prompt blocks

Kling 4.5 reads a long, structured prompt well. Use the block names in capitals on their own line. Aim for 3,500–7,000 characters for a 25–45 s fight; 1,200–2,500 for a 10–15 s clip; under 1,500 per shot in the manga route.

## Full skeleton (fights, transformations, most scenes)

```
SCENE CONTEXT
<N>-second <style family> <genre> <place-in-one-phrase> <the gimmick in one clause>. Exactly <n> characters: <NAME> and <NAME>. Tone: <three adjectives>.

CHARACTERS
<NAME>: <sex/species>, about <age>, <build>, <hair colour + cut>, <top>, <bottom>, <footwear>, <one signature accessory or power with its colour>.
<NAME>: ...

LOCATION MAP
<The place, sized in metres>. <5–8 named props the action will use>. <What lies beyond / at the end (where the finale happens)>.

FIRST FRAME
COMPOSITION: the message is that <one idea>. Camera <physical position, height>, <FOV>° FOV, tilted <deg>°. <Who is on which third doing what>; <big mass / medium / small rhythm>. Lit pocket: <the brightest spot>. Contrast pair: <e.g. order vs chaos, big vs small, hide vs show>.

OPTICS
<Lens range per situation: inside-reach 100–107°, mid 63–84°, macro 47°, long-lens flat profile 30°>.

CAMERA LIFE
<How the camera behaves overall: handheld operator, flying eye, locked tripod, speed ramps. Impact frames are the one moment it holds still.>

SHOTS
0:00–0:02 Camera <place>, <move>. <One action> → <visible result>.
0:02–0:06 ...
...
<last range ends exactly at N>

PHYSICS
<Weight, momentum, what each hit does to the place, debris behaviour, cloth and hair, the gimmick's rule.>

LIGHTING
Lock: <the light sources, their colour, how they change over the clip>.

AUDIO
The only music is <diegetic source / named genre + tempo>. <Foley list>. Total silence at <range>. <Final sound>.

STYLE
<Materials: line, fill, shading, texture, palette> <Motion: on twos/threes, bursts on ones, smears, held poses>.

QUALITY
Crisp lines, stable faces, hair and outfits from the first frame to the last, well-drawn hands and feet, consistent colours, consistent screen direction, every hit readable.

POSITIVE CONSTRAINTS
Every frame is asymmetric: the subject sits on a third, the action line runs on a diagonal, and a blurred foreground object gives depth in every shot outside macro range. Each character keeps exactly the described look in every shot. <Blood rule>. All signs, screens and labels show abstract colour blocks and simple pictograms. <Dialogue language rule>. Shots are joined by hard cuts unless a move is described as continuous.
```

## Compact skeleton (sports, games, short comic pieces)

```
STYLE: <materials + palette + motion + lens habit>. 16:9. No text, no logos.
CHARACTERS: A — <look>. B — <look>.
LOCATION: <place, time of day, light>.
GEOGRAPHY LOCK: A always screen-left, <direction>; B screen-right. Never cross the <axis>.

PART 1 (0-15s) — <name>
0-3s   <shot>
...
PART 2 (15-30s) — <name>
...
PART 3 (30-45s) — <name>
...
AUDIO: <no music / music>, <foley>, <one long silence before the last beat>.
```

## Block rules

- **SCENE CONTEXT** — one sentence states length, style family, place and gimmick. "Exactly two characters" always.
- **CHARACTERS** — one line each, garments with colours, one accessory that survives everything (it doubles as the anchor in transformations). Superpowers are described as visible effects with colour ("fists burn with orange flame").
- **LOCATION MAP** — small and specific beats big and vague. Give sizes. List the props you will use. Say where the finale happens.
- **FIRST FRAME** — even in text-only mode this block sets the opening composition; in start-frame mode it must describe the start image exactly.
- **SHOTS** — a time range, a camera place, a move, one action, its result. Use "A burst of N micro-shots, each from a new … position: a; b; c" for flurries. Mark "Camera … held still, total silence." for the pre-climax beat. Name impact frames by colour. End on a held wide or a close-up and, if wanted, one short line of dialogue in the set language with the native script.
- **PHYSICS** — what every hit does to the place; the gimmick's rule written as a law ("What happens to a shadow happens to its owner a beat later").
- **LIGHTING** — "Lock:" then sources, colours, and the planned change (lamps dying, a door opening a blade of light, headlights sweeping).
- **AUDIO** — decide the music once; tie sounds to beats; repeat the silence range.
- **STYLE** — see `styles.md`. Always state frame rate behaviour ("animated on twos at 12 drawings per second, bursts on ones").
- **QUALITY / POSITIVE CONSTRAINTS** — keep the stock lines; they visibly reduce drift.

## Length budgeting

| Clip | Shots / ranges | Micro-shot bursts |
|---|---|---|
| 10–15 s | 5–8 | 0–1 |
| 20–30 s | 8–12 | 1–2 |
| 40–45 s | 12–20 (or 3 PARTS of 5–7) | 2–3 |

Spend words on actions and results, not on mood.

## Film look (optional closing block)

This block adds a theatrical finish over the drawn style. Use it in the D, E and F structures, or as the last paragraph of STYLE:

```
FILM LOOK
Hand-drawn 2D remains dominant: <inked faces, cel shadows, painted backgrounds>. Large-format theatrical composition with huge sense of scale, digital-cinema colour character and a tungsten-balanced 500-speed film-stock tonal treatment, interpreted through the drawn palette. Fine organic grain, soft halation, restrained bloom only on bright sources, rich blacks with readable shadows, protected highlights, layered atmospheric depth.
Anamorphic rendering in the composite: uneven peripheral softness, off-axis smearing and tangential stretching of fine background texture toward the frame edges. Keep faces, hands, weapons and contact points sharp. Small defocused lights form vertical oval bokeh, tied to their real sources and the camera's movement.
```

Camera and film-stock brand names also work here, but keep shareable prompts brand-free.

## Closing sound line

Short structures end with one plain line: `No music. No speech.`, or `No music. Only the specified Japanese line and her brief laugh. No subtitles.`
