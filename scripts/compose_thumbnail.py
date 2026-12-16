#!/usr/bin/env python3
"""Photoshop-style thumbnail compositing (PIL only). Config JSON in, PNG out.
Usage: python3 compose_thumbnail.py config.json
Config: {background, tint:[r,g,b], glow:[r,g,b], subject_image (optional RGBA cut-out),
 lines:[[text,size,[r,g,b]],...], badge, badge_color, pill, pill_color, out}
"""
import json, os, random, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
W, H = 1280, 720
FB = os.environ.get("THUMB_FONT", os.path.expanduser("~/fonts/NotoSansBengali-Bold.ttf"))  # set THUMB_FONT to your bold Bengali font path
FL = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def font(s): return ImageFont.truetype(FB, s)
def lfont(s): return ImageFont.truetype(FL, s)

def plate(path, tint):
    im = Image.open(path).convert("RGB")
    r = max(W/im.width, H/im.height); im = im.resize((int(im.width*r), int(im.height*r)))
    x, y = (im.width-W)//2, (im.height-H)//2; im = im.crop((x, y, x+W, y+H))
    im = im.filter(ImageFilter.GaussianBlur(6))
    im = ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(.62)).enhance(1.15)
    im = Image.blend(im, Image.new("RGB", (W, H), tuple(tint)), .28)
    g = Image.new("L", (W, 1))
    for i in range(W): g.putpixel((i, 0), int(190*max(0, 1-i/950)))
    return Image.composite(Image.new("RGB", (W, H), (5, 8, 18)), im, g.resize((W, H)))

def glow(im, color):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).ellipse([740, 40, 1280, 680], fill=tuple(color)+(105,))
    return Image.alpha_composite(im.convert("RGBA"), lay.filter(ImageFilter.GaussianBlur(58))).convert("RGB")

def subject(im, path):
    """Paste RGBA cut-out right side with drop shadow + white outline feel."""
    sub = Image.open(path).convert("RGBA")
    th = 560; sub = sub.resize((int(sub.width*th/sub.height), th))
    x, y = W-sub.width-60, H-th-40
    alpha = sub.split()[3]
    shadow = Image.new("RGBA", sub.size, (0, 0, 0, 200)); shadow.putalpha(alpha)
    outline = Image.new("RGBA", sub.size, (255, 255, 255, 255))
    outline.putalpha(alpha.filter(ImageFilter.MaxFilter(15)))
    base = im.convert("RGBA")
    base.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(10)), (x+16, y+20))
    base.alpha_composite(outline, (x, y)); base.alpha_composite(sub, (x, y))
    return base.convert("RGB")

def text_block(im, lines, x=56, y=140):
    for t, s, c in lines:
        f = font(s)
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((x+6, y+8), t, font=f, fill=(0, 0, 0, 190),
                                stroke_width=10, stroke_fill=(0, 0, 0, 190))
        im = Image.alpha_composite(im.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(5))).convert("RGB")
        ImageDraw.Draw(im).text((x, y), t, font=f, fill=tuple(c), stroke_width=7, stroke_fill=(10, 12, 24))
        y += int(s*1.28)
    return im

def pill(im, label, color):
    f = lfont(30) if label.isascii() else font(30); d = ImageDraw.Draw(im)
    tw = d.textlength(label, font=f)
    d.rounded_rectangle([W-tw-76, 26, W-28, 82], 28, fill=tuple(color))
    d.text((W-tw-52, 36), label, font=f, fill=(255, 255, 255))

def badge(im, text, color, x=56, y=560):
    f = font(44); d = ImageDraw.Draw(im); tw = d.textlength(text, font=f)
    d.rounded_rectangle([x, y, x+tw+44, y+72], 16, fill=tuple(color), outline=(255, 255, 255), width=4)
    d.text((x+22, y+10), text, font=f, fill=(255, 255, 255))

def finish(im):
    v = Image.new("L", (W, H), 0)
    ImageDraw.Draw(v).ellipse([-260, -190, W+260, H+190], fill=255)
    im = Image.composite(im, ImageEnhance.Brightness(im).enhance(.55), v.filter(ImageFilter.GaussianBlur(120)))
    random.seed(7); px = im.load()
    for _ in range(9000):
        x, y = random.randrange(W), random.randrange(H); r, g, b = px[x, y]; n = random.randint(-9, 9)
        px[x, y] = (max(0, min(255, r+n)), max(0, min(255, g+n)), max(0, min(255, b+n)))
    return im

def main():
    cfg = json.load(open(sys.argv[1]))
    im = plate(os.path.expanduser(cfg["background"]), cfg.get("tint", [8, 30, 70]))
    im = glow(im, cfg.get("glow", [0, 190, 255]))
    if cfg.get("subject_image"):
        im = subject(im, os.path.expanduser(cfg["subject_image"]))
    im = text_block(im, cfg["lines"])
    if cfg.get("badge"): badge(im, cfg["badge"], cfg.get("badge_color", [220, 40, 60]))
    if cfg.get("pill"): pill(im, cfg["pill"], cfg.get("pill_color", [16, 90, 180]))
    out = os.path.expanduser(cfg["out"]); finish(im).save(out)
    # 168px legibility check strip
    small = Image.open(out).resize((168, 95)); small.save(out.replace(".png", "-168px.png"))
    print(out)

if __name__ == "__main__":
    main()
