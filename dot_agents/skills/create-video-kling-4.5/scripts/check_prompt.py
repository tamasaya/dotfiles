#!/usr/bin/env python3
"""Check a Kling 4.5 prompt before launch.

Usage: python3 check_prompt.py prompt.txt [--seconds N]

Prints ERROR / WARN / OK lines. Zero ERRORs before launching; read every WARN.
"""
import re
import sys

FULL_BLOCKS = ["SCENE CONTEXT", "CHARACTERS", "LOCATION MAP", "FIRST FRAME", "OPTICS",
               "CAMERA LIFE", "SHOTS", "PHYSICS", "LIGHTING", "AUDIO", "STYLE",
               "QUALITY", "POSITIVE CONSTRAINTS"]
COMPACT_BLOCKS = ["STYLE", "CHARACTERS", "LOCATION", "AUDIO"]
# Manga-page format (one Kling prompt per manga page): DURATION / STYLE / SOUND / CHARACTERS / SETTING / timeline / DIALOGUE
MANGA_BLOCKS = ["DURATION", "STYLE", "SOUND", "CHARACTERS", "SETTING"]
# Compact timeline (structure E): STYLE / CHARACTER A / LOCATION / GEOGRAPHY / timeline / AUDIO
TIMELINE_BLOCKS = ["STYLE", "CHARACTER A", "LOCATION", "GEOGRAPHY", "AUDIO"]
# Numbered-shot prose (D) and POV (F): no label blocks; numbered shots or timed paragraphs
PROSE_BLOCKS = []

# Words that point to existing IP, brands or studios. Extend as needed.
IP_WORDS = ["lightsaber", "jedi", "sith", "pokemon", "pikachu", "naruto", "goku", "dragon ball",
            "one piece", "ghibli", "totoro", "makoto shinkai", "shinkai", "trigger studio",
            "mappa", "ufotable", "kyoto animation", "manglobe", "samurai champloo", "cowboy bebop",
            "akira", "evangelion", "attack on titan", "demon slayer", "jujutsu", "spider-verse",
            "spiderman", "spider-man", "marvel", "disney", "pixar", "dreamworks", "nike", "adidas",
            "coca-cola", "pepsi", "mcdonald", "jordan", "#23", "nba", "fifa", "batman", "superman",
            "mario", "zelda", "sonic", "studio "]
VAGUE_WORDS = ["epic", "cinematic masterpiece", "beautiful", "amazing", "awesome", "insane",
               "8k", "hyperrealistic", "trending"]
NEGATIVE_PATTERNS = [r"\bdon't\b", r"\bdo not\b", r"\bnever\b", r"\bavoid\b"]


def parse_time(t):
    t = t.strip().replace("s", "")
    if ":" in t:
        m, s = t.split(":")
        return int(m) * 60 + float(s)
    return float(t)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    path = sys.argv[1]
    seconds = None
    if "--seconds" in sys.argv:
        seconds = float(sys.argv[sys.argv.index("--seconds") + 1])
    text = open(path, encoding="utf-8").read()
    low = text.lower()
    errors, warns = [], []

    manga = bool(re.search(r"^\s*DURATION\s*:", text, re.M))
    timeline = (not manga) and bool(re.search(r"^\s*CHARACTER A\b", text, re.M))
    full = bool(re.search(r"^\s*SCENE CONTEXT", text, re.M))
    prose = not (manga or timeline or full) and (
        bool(re.search(r"^\s*\d+\.\s", text, re.M)) or "FILM LOOK" in text
        or bool(re.search(r"^\s*\d+(\.\d+)?\s*[–\-—]\s*\d+(\.\d+)?\s*seconds", text, re.M)))
    compact = not (manga or timeline or prose) and (bool(re.search(r"^PART\s+\d", text, re.M)) or "GEOGRAPHY LOCK" in text)
    fmt = "manga" if manga else "timeline" if timeline else "prose" if prose else "compact" if compact else "full"
    print(f"OK format: {fmt}")
    needed = {"manga": MANGA_BLOCKS, "timeline": TIMELINE_BLOCKS, "prose": PROSE_BLOCKS,
              "compact": COMPACT_BLOCKS, "full": FULL_BLOCKS}[fmt]
    if prose and not re.search(r"style", text, re.I):
        warns.append("prose format: no drawing-style paragraph")
    if manga and not re.search(r"^\s*DIALOGUE", text, re.M):
        warns.append("manga format: no DIALOGUE section (Japanese lines with time ranges, no subtitles)")
    for b in needed:
        if not re.search(r"^\s*" + re.escape(b) + r"\b", text, re.M):
            (warns if compact else errors).append(f"missing block: {b}")
    if compact and "GEOGRAPHY LOCK" not in text:
        warns.append("no GEOGRAPHY LOCK line: say who stays screen-left/right")

    # Time ranges: 0:00–0:02 / 0-3s / [00–03s] / 0.0–1.6s
    rng = re.findall(r"(\d+:\d{2}(?:\.\d+)?|\d+(?:\.\d+)?)\s*s?\s*[–\-—]\s*(\d+:\d{2}(?:\.\d+)?|\d+(?:\.\d+)?)\s*s?",
                     text)
    ranges = []
    for a, b in rng:
        try:
            x, y = parse_time(a), parse_time(b)
        except ValueError:
            continue
        if y > x and y <= 60:
            ranges.append((x, y))
    if not ranges:
        if prose:
            warns.append("prose format without time ranges: fine for single-action showcases, but give a duration in the Kling setting")
        else:
            errors.append("no timed shots found (use 0:00–0:02 or 0-3s)")
    else:
        ranges.sort()
        start, end = ranges[0][0], max(r[1] for r in ranges)
        if start > 0.01:
            errors.append(f"timeline starts at {start}s, not 0")
        prev = ranges[0][1]
        for x, y in ranges[1:]:
            if x - prev > 0.51:
                warns.append(f"gap in timeline between {prev}s and {x}s")
            prev = max(prev, y)
        if seconds is not None and abs(end - seconds) > 0.51:
            errors.append(f"timeline ends at {end}s but duration is {seconds}s")
        if end > 45:
            errors.append(f"timeline ends at {end}s; Kling 4.5 max is 45 s")
        if end < 3:
            errors.append("Kling 4.5 minimum is 3 s")
        print(f"OK timeline {start}s -> {end}s, {len(ranges)} ranges")

    for w in IP_WORDS:
        if w in low:
            errors.append(f"possible IP / brand / studio reference: '{w.strip()}'")
    for w in VAGUE_WORDS:
        if w in low:
            warns.append(f"vague hype word: '{w}' - describe the visible result instead")
    neg = sum(len(re.findall(p, low)) for p in NEGATIVE_PATTERNS)
    if neg > 3:
        warns.append(f"{neg} negative phrases - prefer positive wording (say what IS there)")
    if "exactly" not in low and not prose:
        warns.append("no 'exactly <n> characters' count")
    if "silence" not in low and not prose:
        warns.append("no silence beat before the climax")
    if not re.search(r"no text|abstract colou?r blocks", low):
        warns.append("no text/logo rule - burned-in text may appear")
    if not re.search(r"on twos|on ones|on threes|drawings per second", low):
        warns.append("STYLE has no frame-rate behaviour (on twos / bursts on ones)")
    n = len(text)
    if n > 9000:
        warns.append(f"{n} characters - very long; trim mood words")
    print(f"OK {n} characters")

    for e in errors:
        print("ERROR", e)
    for w in warns:
        print("WARN ", w)
    print(f"\n{len(errors)} error(s), {len(warns)} warning(s)")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
