"""Lock the Character, Lock the Look entry.

A compact production playbook for keeping an AI character identical
across shots: lock anchors first, then reuse them verbatim every shot.

The discipline behind the five steps:
- Identity is a block of text you repeat, not a hope you re-roll.
- Reference sheets beat single portraits; sides and expressions matter.
- Palette hex values stop the wardrobe drifting between scenes.
- The negative list names the failures you have already seen once.
- Continuity is a list you maintain, wardrobe, props, and backgrounds.
- Chaining last frame to first frame hides the cut between shots.
- One voice profile, timed to lip-sync, sells the same person.
- QC is a pass, not a vibe: flicker, hands, frame rate, export size.
- When drift appears, raise reference weight before rewriting prompts.
"""
import os

ENTRY = (
    "1) LOCK: reference sheet (front/side/3-4, expressions) + anchors: face shape, "
    "hair, outfit, palette hex, proportions; reuse same seed + reference image every shot. "
    "2) SHOT TEMPLATE: '[anchor block], [action], [camera: close-up/medium/wide, move], "
    "[lighting], [style], negative: extra fingers, outfit change, new hairstyle.' "
    "3) CONTINUITY: fixed wardrobe/props/backgrounds list; last frame of shot N = first "
    "frame reference of N+1; LoRA/adapter if supported. "
    "4) SOUND: one voice profile (age, accent, pace), dialogue timed to lip-sync, constant "
    "ambience bed, music/SFX cues per beat. "
    "5) QC: upscale, interpolate to 24fps, fix flicker/hands, export 1080x1920 H.264. "
    "TROUBLE: face drift→raise reference weight; outfit swap→repeat anchor block verbatim; "
    "lip lag→shift audio -2 frames."
)


def write_entry(text: str) -> str:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return path


def main():
    # Anchors, shot template, continuity, sound, QC, troubleshooting.
    print(write_entry(ENTRY))


if __name__ == "__main__":
    main()
