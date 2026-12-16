---
name: photoshop-thumbnail-by-ms
description: Professional Photoshop-style thumbnails by layer compositing — stock background plate, cut-out subject with outline/glow/shadow, code-set bold Bengali text. No full-AI image, so no AI look. Approved sample style, version 1.1.0 (horizontal + vertical).
version: 1.1.0
---

# Photoshop Thumbnail by MS

## 60-second quick-start
Inputs: video topic + title promise, exact subject (real frame/product/face cut-out preferred), copyright-free background photo, page name.
Run: write config JSON (template below) → `python3 scripts/compose_thumbnail.py config.json` → view full + `-168px.png` → fix → show the channel owner → use only after his approval.
Gates: exact-subject check, 168px legibility, channel-owner approval before upload. New-skill rule: suggest first, the channel owner chooses.

## 1. Purpose & scope
Problem: fully AI-generated thumbnails look AI-made; text misspells, faces change, brands go wrong.
Output: 1280×720 PNG thumbnail + 168px check strip; optional A/B variants.
In scope: YouTube main/Shorts covers, Facebook video covers (where platform accepts), photo-card hero frames.
Out of scope: logos/banners, in-video graphics, copyrighted posters/stills, paid image APIs.

## 2. Fixed vs variable
| Fixed every run | Variable per video |
|---|---|
| Layer compositing, never one full-AI image | Topic, headline words, accent colour |
| Background plate: blur 6, darken 0.62, saturation 1.15, tint blend 0.28, left dark gradient | Background photo + tint per page/topic |
| Subject right side, white outline, glow behind, drop shadow | Subject: real cut-out > exact stock > drawn generic |
| Text left, bold Bengali, 2–4 words main, stroke+shadow, one accent word/line | Font sizes 104–124 main, ~54 sub-line |
| Page pill top-right corner, badge bottom-left optional | Page name/colour, badge text |
| Vignette + light grain finish | Glow colour |
| 168px legibility check + visual frame-check | A/B variant: change ONE variable only |

Conflict with a fixed element → raise with the channel owner, never silently drift.

## 3. Steps (each output feeds the next)
1. Promise: one line — viewer sees what + 2–4 words. More words = concept wrong, redo.
2. Subject: pull best frame/product/face from the actual video; cut out (RGBA). None → copyright-free exact-subject stock. None → drawn logo-free generic of same kind. Never wrong brand, never copyrighted poster.
3. Background plate: copyright-free stock matched to topic; script applies blur/darken/tint/gradient.
4. Compose: config JSON → script (glow → subject outline/shadow → text → badge → pill → vignette/grain).
5. Check: view full size AND 168px strip; headline readable at 168px, no tofu (Latin in Bengali font breaks — use Latin font for mAh/brand-free labels), no overlap with subject/pill, exact subject.
6. Variants (if asked): 2–3 versions changing one variable (emotion/subject/text/layout), contact sheet side by side.
7. Show the channel owner; upload only after approval, with AI disclosure where platform requires.

## 4. Do's & don'ts
Do: real cut-out face/product; short honest promise (no clickbait mismatch); accent colour on the key word; soft-light page identity kept via tint/pill; rotate stock weekly.
Don't: full-AI thumbnail image; AI gradient default look; generated text inside an image model; wrong brand/product/place; dark/flashy overall; page name as end-card; upscale a cut-out beyond ~1.15× (find bigger source); reuse same background again and again.

## 5. No guessing / unknowns
- No exact subject available → flag to the channel owner with proposed generic/drawn default; do not substitute another brand.
- Headline claim unverified → stop, verify first; thumbnail never promises what video doesn't deliver.
- Unknown from reference samples: subject was drawn graphic; real cut-out quality (edge halo) untested — check edges on first real use, report honestly.
- Approved assumption: drawn generic acceptable when exact copyright-free subject missing (exact-subject rule).

## 6. Template & checklist
```json
{"background":"assets/background.jpg","tint":[8,30,70],"glow":[0,190,255],
 "subject_image":"assets/cutout.png",
 "lines":[["১০,০০০",104,[255,255,255]],["ব্যাটারি!",118,[255,205,40]],["চার্জ শেষ হবে কবে?",54,[190,230,255]]],
 "badge":"নতুন ফোন","badge_color":[220,40,60],
 "pill":"Your Channel","pill_color":[16,90,180],
 "out":"thumb.png"}
```
Checklist: ☐ promise 2–4 words ☐ exact subject, no wrong brand/poster ☐ background copyright-free, rotated ☐ outline/glow/shadow on subject ☐ text stroke+shadow, accent word ☐ pill corner ☐ 168px readable ☐ no tofu/overlap ☐ shown to the channel owner, approved before upload.

Examples: `examples/thumb1-tech-battery.png`, `thumb2-sg-payslip.png`, `thumb3-jonoghon-border.png`, `thumb-vertical-tech-battery.png`.


## 7. Vertical thumbnail (9:16)
For Reels/Shorts covers: 1080×1920. Layout top→bottom: page-name pill
top-centre → headline 2 lines (number/hook line + accent word huge,
Latin units like mAh in Latin font) → one-line sub-question → subject
large centre with white outline/shadow and glow behind → badge pill
bottom-centre. Keep headline/subject inside centre safe zone (platform
UI covers top/bottom edges in feed). Check at 168px wide. Example:
`examples/thumb-vertical-tech-battery.png`.
