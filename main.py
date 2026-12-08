import os

ENTRY = """MILO FORMULA: paste the LOCK verbatim in every shot.
LOCK: Milo, small orange tabby, short fur, white chest patch, green eyes, pink nose, round head, body 2 head-lengths, no collar. Rain: steady drizzle. Sound: rain loop -18 LUFS, lantern hum 220Hz sine, music box 72bpm.
TEMPLATE: [LOCK] + [SCENE] + [CAMERA: 35mm, slow dolly-in 0.5m/s] + [LIGHT: teal shadows, amber key] + [SOUND] + [GRADE: warm LUT, grain 12%].
WORKFLOW: 1) Seed 7701 stills, Midjourney v6, 16:9, chaos 5. 2) Animate Kling 2.1, CFG 0.6, motion 4, 24fps, 5s clips. 3) Upscale Topaz 2x. 4) Mix in DaVinci, -14 LUFS.
SCENES: S1 0:00-0:05 first rainy street: Milo shakes rain off, 3 steps, ears twitch at 0:02. S2 0:05-0:10 alley: follows the glow, pauses at 0:07, nose lifts toward light. S3 0:10-0:15 lantern found: paw touches glass at 0:12. S4 0:15-0:20 glow: lantern lights, hum rises 3dB, Milo blinks slow. S5 0:20-0:25 home: curls beside lantern, hum fades.
CHECK: same cat, same hum, same grade in all 5 shots, or re-render."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
