# Thumbnail Make by MS

Professional Photoshop-style video thumbnails **without the AI look**, built by
layer compositing instead of one fully AI-generated image:

- copyright-free stock **background plate** (blur, darken, tint, gradient)
- **cut-out subject** on the right with white outline, glow and drop shadow
  (real frame/product/face first; exact generic if unavailable — never a
  wrong brand, never a copyrighted poster)
- **code-set bold text** (2–4 words, one accent word, stroke + shadow), so
  spelling is always correct
- channel pill, optional badge, vignette + light grain finish
- **168px legibility check** — the headline must read at feed size

This is an agent skill (`SKILL.md`) plus a small Python/Pillow compositor.

## Install

Copy this folder into your agent's skills directory, e.g.:

```bash
cp -r thumbnail-make-skill-by-ms-version-one ~/.claude/skills/photoshop-thumbnail-by-ms
pip install pillow   # only dependency
```

Set your bold Bengali (or any) font:

```bash
export THUMB_FONT=/path/to/NotoSansBengali-Bold.ttf
```

## Use

Write a config JSON (template in `SKILL.md`), then:

```bash
python3 scripts/compose_thumbnail.py config.json
```

Output: `1280×720` horizontal PNG (or `1080×1920` vertical 9:16 for
Reels/Shorts covers, see SKILL.md §7) plus a `-168px.png` check strip. View both, fix,
get channel-owner approval before upload. A/B variants: change one variable
only (emotion / subject / text / layout).

## Examples

![Tech battery example](examples/thumb1-tech-battery.png)
![Payslip example](examples/thumb2-sg-payslip.png)
![Border example](examples/thumb3-jonoghon-border.png)
![Vertical example](examples/thumb-vertical-tech-battery.png)
![Test thumbnail](examples/test-thumb.png)

## Structure

- `SKILL.md` — the skill: purpose/scope, fixed-vs-variable table, steps,
  do's & don'ts, no-guessing rules, template + checklist
- `scripts/compose_thumbnail.py` — Pillow compositor (config JSON in, PNG out)
- `examples/` — approved sample thumbnails + test output
- `references/skill-creation-standard.md` — the six-point standard this
  skill was written against

## Licence

No licence chosen yet — all rights reserved until the owner decides.

## Licence

MIT — free to use, copy, modify and distribute. See `LICENSE`.
