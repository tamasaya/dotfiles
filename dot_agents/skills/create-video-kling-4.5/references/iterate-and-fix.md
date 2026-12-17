# Draft, review, fix

## Draft at 480p, finish at 1080p

1. Turn on **Draft mode (480p)** with the exact prompt, frames and length planned for the final.
2. Run **2–3 drafts**. Every run is different; 480p is enough to judge choreography, timing, faces and the ending.
3. If a draft breaks, **change one thing** in the prompt and draft again. Never change several things at once.
4. **Upscale only the chosen draft to 1080p.** Poses and timing stay identical; the final adds sharper lines and detail.
5. Before a 45 s run, draft a short 8–10 s version of the first shots to check the style and the characters.

## Reviewing a take

Check in this order: the first second (action already happening?), the side lock, every named hit readable, the silence beat, the climax, the last frame, the sound on the cuts, faces and hands during fast moves, extra characters appearing.

## Failure → fix (change one line)

| What broke | Fix in the prompt |
|---|---|
| Slow start | Rewrite FIRST FRAME so a strike is already in motion; move the first hit to 0:00–0:01 |
| Fighters swap sides | Add/repeat the geography lock; state the side again in every shot that changes angle |
| A third person appears | "Exactly two characters" in SCENE CONTEXT and POSITIVE CONSTRAINTS; remove crowd words |
| Hits look floaty | Add the rush → contact → recoil chain; name what the hit does to the place; add an impact frame |
| Outfits drift | Repeat each garment with its colour; add "keeps exactly the described look in every shot" |
| Style turns 3D or glossy | Add "strictly flat 2D drawing, non-photorealistic"; describe line, fill and paper texture |
| Text or logos appear | "All signs, screens and labels show abstract colour blocks and simple pictograms"; end with "No text, no subtitles, no logos." |
| Music ignores the cuts | Make the music diegetic or name a tempo; tie each key sound to a time range |
| Ending invented | Describe the last frame exactly in the final range |
| Morphing in an end-frame shot | Drop the end frame for that shot; use start frame only |
| Blocked by moderation | Soften violence (ink-black blood, bloodless, disarm instead of stab); remove brand-like words; reword and retry |

## Fix sloppy frames (keep the take)

1. Scrub frame by frame; note every frame where a face, hand or pose breaks; export each at full resolution.
2. In **Nano Banana 3**, attach the frame and ask for the fix only: "Fix only the <hand>: five well-drawn fingers gripping the sword hilt. Keep composition, lighting, colours, line style and everything else identical."
3. Swap each repaired frame back in at the same position and resolution. At normal speed the swaps are invisible.
4. If the glitch lasts longer than a few frames: repaint the **last clean frame**, use it as a **start frame**, regenerate the rest of the shot with the same prompt, and cut the two takes together at that frame.
