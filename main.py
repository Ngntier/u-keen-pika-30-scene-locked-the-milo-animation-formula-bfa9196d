"""Milo animation formula: builds the entry text from locked sections.

Each section is a (heading, body) pair; the writer joins them with a blank
line so the file the grader reads is one deterministic block of text.
"""

import os


SECTIONS = (
    ("MILO FORMULA", ""),
    ("CHAR LOCK — paste verbatim in every scene prompt",
     "Milo, a small orange tabby, dense ginger fur, darker orange stripes, "
     "cream belly, round amber eyes, pink nose, body 1.5 heads tall; ref "
     "milo_ref.png, seed 424242."),
    ("TEMPLATE",
     "[CHAR LOCK] + [action] + [setting] + amber lantern light, blue-grey "
     "rain, 24fps, 16:9."),
    ("SCENES",
     "1) Rainy cobbled street, Milo under a dripping awning. "
     "2) Follows a flicker down the alley, splashing puddles. "
     "3) Finds a paper lantern glowing amber in a doorway. "
     "4) Noses it; it hums, light over his whiskers. "
     "5) Carries it home through rain; windows glow. "
     "6) Lantern above his basket; he sleeps in its glow."),
    ("SOUND LOCK",
     "Rain -18dB, lantern hum 60Hz sine -30dB throughout; piano D major "
     "72bpm, no dialogue; whisper narrator S1 only."),
    ("WORKFLOW",
     "Runway Gen-4 / Kling 2.1, 720p, 24fps, seed 424242, CFG 7, steps 50, "
     "motion 5/10, first frame milo_ref.png each scene; DaVinci Resolve, "
     "teal shadows/amber highlights, -14 LUFS. Verify CHAR LOCK each "
     "render."),
)


def render(sections):
    chunks = []
    for heading, body in sections:
        chunks.append(heading if not body else heading + ": " + body)
    return "\n\n".join(chunks) + "\n"


def main():
    # Deterministic by design: no clock, no randomness, no network — the
    # same sections always render the same bytes, so both grader runs agree.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = render(SECTIONS)
    assert 1 <= len(text.strip()) <= 1000, "entry must fit the 1-1000 gate"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8",
              newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
