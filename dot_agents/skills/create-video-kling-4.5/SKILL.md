---
name: kling45-anime-prompts
description: Write director-grade prompts for Kling 4.5 on Higgsfield: anime fights, sports anime, transformations and manga-to-anime, in unusual hand-made styles with aggressive camera work, timed shot lists, native sound and music that lands on the cuts. Default output is a text-to-video prompt; it can also deliver a start-frame prompt, a start + end frame pair, a transformation scene, or the full manga-panel route (per manga page: a Nano Banana 3 manga page prompt plus ONE Kling prompt). Use whenever someone asks for a Kling 4.5 / Kling prompt, an AI anime fight, a sports anime clip, a transformation scene, a manga page turned into anime, a Soul Cinema or Nano Banana start frame for Kling, a 480p draft plan, or a fix for a broken Kling take — even if they only say "make me an anime scene".
metadata:
  opencode/autoinvoke: false
---

# Kling 4.5 anime prompts

Kling 4.5 makes one clip of **3 to 45 seconds** (any whole number) with **native sound and music**, from **text only**, **a start frame**, or **a start frame + an end frame**. It takes **no reference images and no reference video**, so a character only stays consistent through the frames you give it or through a precise text description repeated in every shot. It follows long prompts with 20+ timed shots very well. Its strongest area is hand-drawn animation: fight choreography, smear frames, impact frames, hard cuts, style range. Realistic skin and CG textures are its weak side.

This skill turns an idea into a prompt that uses all of that. Read the reference files when you need detail; this file is the map.

| File | Read it when |
|---|---|
| `references/structures.md` | **choosing the prompt shape**: full blocks, compact parts, manga two-step, numbered-shot cinematic prose (6–15 s showcases, the 10 s duel anatomy, single-action showcase), compact timeline (acting/comedy), first-person POV; and how each works with a start frame |
| `references/prompt-blocks.md` | writing any prompt: every block, what goes in it, how long, the optional FILM LOOK block |
| `references/camera.md` | choosing angles, lenses, moves, speed ramps, impact frames |
| `references/styles.md` | picking or describing an art style (materials + motion) |
| `references/fights.md` | any fight: gimmicks, environment-as-weapon, escalation, unstable ground |
| `references/sports.md` | sports and games (racket sports, table games, races, kites) |
| `references/transformation.md` | a character or world changing form in stages |
| `references/frames.md` | start frame, start + end frame, Soul Cinema / Nano Banana 3 image prompts |
| `references/manga.md` | the manga-panel route, end to end |
| `references/iterate-and-fix.md` | drafting at 480p, upscaling, reviewing takes, fixing sloppy frames |
| `assets/example_*.txt` | you want a finished prompt to model the voice and density on: train-roof fight (full blocks), badminton (compact parts), transformation, manga dragon (two-step), 10 s duel (numbered prose), 6 s locker POV |
| `scripts/check_prompt.py` | before handing over any Kling prompt |

## Modes

Ask which mode the user wants **only if it is not obvious**; otherwise use the default.

| Mode | Delivers | When |
|---|---|---|
| **1. Text to video** (default) | One Kling 4.5 prompt | Most ideas. Fastest. |
| **2. Start frame** | Image prompt for the first frame (Soul Cinema or Nano Banana 3) + Kling prompt whose FIRST FRAME block matches it | The user wants a locked look, own characters, or a thumbnail-grade opening |
| **3. Start + end frame** | Start image prompt + end image prompt (made as an edit of the start) + Kling prompt that travels between them | A planned camera move or a precise final pose; short clips (3–10 s) and continuous moves |
| **4. Transformation** | Kling prompt staged in 3–5 changes, with an anchor detail and a sound per stage (optionally a start frame) | A character turns into something, or the world changes form on the beat |
| **5. Manga panels → anime** | Per manga page, exactly two prompts: **Step 1** a Nano Banana 3 prompt for one black-and-white 16:9 page of three tall vertical panels (the key moments), and **Step 2** one Kling 4.5 prompt (DURATION / STYLE / SOUND / CHARACTERS / SETTING / timed beats with Sound lines / DIALOGUE in Japanese) that animates the whole page. 3 pages = 3 Kling prompts. Layout in `references/manga.md`, example in `assets/example_manga_dragon.txt` | The user wants the "manga page becomes anime" workflow |

Mention the matching **480p draft → 1080p** plan in every delivery (see `iterate-and-fix.md`).

## Workflow

1. **Intake (keep it short).** Get: the idea in one or two sentences, the mode, the length (default 30 s for fights, 45 s for sports in three parts, 15–20 s for a single transformation), the style if they have one, and the spoken language (default: a single short Japanese line, or no dialogue). If they give only an idea, choose everything else yourself and say what you chose.
2. **Find the engine of the scene** before writing a word:
   - a **small, specific place** whose props the action will use, break or push off from;
   - **one gimmick** that drives every beat (a countdown, a light rule, an unstable floor, an element clash, a wind gust, a power that hits a beat early);
   - **a diegetic music source** that can land on the cuts (a chime, a drum, a horn, a drone that drops a step each time something dies);
   - **a silent beat of 2–3 s** just before the climax;
   - **an ending**: a held wide or a close-up, often a dry one-line punchline.
3. **Pick a structure** from `structures.md` (long story → full blocks; 6–15 s showcase → numbered-shot prose; acting/comedy → compact timeline; viewer as character → POV; manga → two-step), **a style** from `styles.md` (or build one from materials + motion) and **a camera grammar** from `camera.md`. Vary them between prompts in the same project.
4. **Write** in the chosen structure (full blocks follow `prompt-blocks.md`). Every shot has a time range, a physical camera position, one clear action, and a visible result.
5. **Check** with `python3 scripts/check_prompt.py prompt.txt --seconds N`: zero ERRORs; read every WARN.
6. **Deliver** (format below).

## Manga rule (never break)

**One manga page = one Kling prompt.** Never split a page into per-panel or per-shot Kling prompts. Each page's Kling prompt animates the whole page, with the panels' key moments as beats in its timeline, up to 45 s. Use the two-step layout in `references/manga.md` exactly. The number of Kling prompts always equals the number of pages.

## Core laws

Each law names the defect it prevents.

1. **A complete structure, every time.** Full blocks in order (SCENE CONTEXT … POSITIVE CONSTRAINTS), or one of the other shapes in `structures.md` with all its parts: compact parts, manga two-step, numbered-shot prose, compact timeline or POV. *Prevents: the model skipping choreography or inventing the look.*
2. **Exact counts and exact looks.** "Exactly two characters". Each character: age, build, hair (colour + cut), every garment with colour, one signature accessory. Repeat the name, never "the man". *Prevents: extras appearing, outfits drifting.*
3. **Geography lock.** State who is screen-left and screen-right and which way each faces or attacks; repeat it at every reverse angle. *Prevents: fighters swapping sides, broken screen direction.*
4. **Timestamps cover the whole clip with no gaps** and end exactly at the requested length. One clear action per time range; bursts of micro-shots are listed with semicolons. *Prevents: lost beats, rushed endings.*
5. **The place fights too.** Every location prop named in LOCATION MAP is used at least once in SHOTS. *Prevents: generic empty-arena fights.*
6. **The camera is a physical place with a move** ("on the tiles at 0.2 m", "pressed into the rear corner", "skimming 20 cm above the snow"), never a carrier (drone, crane). Alternate height and distance between shots. *Prevents: flat TV coverage.*
7. **Impact frames by colour**, one to three at the biggest hits only ("white screen with two black silhouettes"; "orange screen, black silhouettes"; "white negative"). Impact frames are the one moment the camera holds perfectly still. *Prevents: every hit looking the same.*
8. **Silence before the climax.** Name "total silence" with its time range in both SHOTS and AUDIO. *Prevents: no dynamics in the second half.*
9. **Escalate.** Each third of the clip is bigger, closer or faster than the last; the climax lands in the final 20–30 %. *Prevents: flat middles.*
10. **Music from the world, decided once.** Either one diegetic source used as the score, or a named genre with tempo, or "no music". Tie key sounds to time ranges. *Prevents: random score, sound missing the cuts.*
11. **Style = materials + motion,** never a studio, show or artist name. *Prevents: IP problems and ignored shorthand.*
12. **Positive phrasing.** Say what is there ("All signs show abstract colour blocks and simple pictograms") instead of what is not. One closing line may list "no text, no subtitles, no logos". *Prevents: the model drawing what you forbade.*
13. **Blood and damage are stylised and persistent:** glossy ink-black liquid with a thin white highlight, or bloodless; damage stays. *Prevents: moderation blocks and continuity resets.*
14. **Asymmetric frames:** subject on a third, action on a diagonal, a blurred foreground object for depth. *Prevents: centred "AI" composition.*
15. **No names of real people, brands, films, studios, games or existing characters** — and no trademarked props ("lightsaber" → "plasma sword"). *Prevents: IP strikes and moderation.*

## Delivery format

Deliver in this order, each in its own fenced block so it can be copied in one click:

1. **Settings line**: model Kling 4.5 · input (text / start frame / start + end) · duration N s · 16:9 · Draft 480p first.
2. **Image prompt(s)**, if the mode needs them (start frame, end frame, sheets, keyframes), with the model to use.
3. **The Kling prompt.**
4. **What to watch for in the drafts** (3–5 bullets: the hits, the anchor detail, the side lock, the ending).
5. **One-line fix plan** if a known risk applies (fast hands, small text, crowds).

Keep commentary short; the prompts are the product.
