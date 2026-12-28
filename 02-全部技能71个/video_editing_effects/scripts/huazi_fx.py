#!/usr/bin/env python3
"""CapCut-style 花字 (decorative title text) generator.

Renders a transparent PNG title layer in one of several Douyin/CapCut
花字 styles, optionally composited onto a background image (cover).

Styles:
  outline    爆款描边: bold fill + thick dark outline
  gradient   渐变字: vertical gradient fill + outline
  double     双层描边: white inner outline + dark outer outline
  extrude    立体字: stacked offset shadow (3D extrusion)
  sticker    贴纸字: rounded sticker plate behind text, slight tilt
  glow       发光字: neon glow halo
  rainbow    彩虹字: per-character colors
  metal      金属字: silver gradient + dark outline

Usage:
  huazi_fx.py --text "一天一个AI工具攻略" --style gradient --out title.png
  huazi_fx.py --text "标题" --style sticker --bg cover_bg.png --pos 80,90 --out cover.png
Multi-line: separate lines with \n in --text.
"""
import argparse
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
FONTS = {
    "noto": FONT,
    "kuaile": "/home/hatch/workspace/tools/fonts/ZCOOL+KuaiLe.ttf",
    "huangyou": "/home/hatch/workspace/tools/fonts/ZCOOL+QingKe+HuangYou.ttf",
    "smiley": "/home/hatch/workspace/tools/fonts/SmileySans-Oblique.ttf",
    "mashan": "/home/hatch/workspace/tools/fonts/Ma+Shan+Zheng.ttf",
    "zhimang": "/home/hatch/workspace/tools/fonts/Zhi+Mang+Xing.ttf",
    "longcang": "/home/hatch/workspace/tools/fonts/Long+Cang.ttf",
    "tehei": "/home/hatch/workspace/tools/fonts/NotoSansSC-Black.ttf",
    "puhuiti": "/home/hatch/workspace/tools/fonts/AlibabaPuHuiTi-Black.ttf",
    "puhuiti105": "/home/hatch/workspace/tools/fonts/AlibabaPuHuiTi-Heavy.ttf",
    "xiaowei": "/home/hatch/workspace/tools/fonts/ZCOOL+XiaoWei.ttf",
    "wenkai": "/home/hatch/workspace/tools/fonts/LXGWWenKai-Medium.ttf",
    "serif": "/home/hatch/workspace/tools/fonts/NotoSerifSC-Black.ttf",
    "neohei": "/home/hatch/workspace/tools/fonts/LXGWNeoXiHeiPlus.ttf",
    "huninn": "/home/hatch/workspace/tools/fonts/jf-openhuninn.ttf",
    "rounded": "/home/hatch/workspace/tools/fonts/GenSenRounded2TW-H.otf",
    "pangmen": "/home/hatch/workspace/tools/fonts/PangMenBiaoTi.ttf",
    "cushu": "/home/hatch/workspace/tools/fonts/PangMenCuShu.ttf",
    "shijinhei": "/home/hatch/workspace/tools/fonts/MaokenShijinHei.ttf",
    "muyao": "/home/hatch/workspace/tools/fonts/MuyaoRuanbi.ttf",
    "xiaolai": "/home/hatch/workspace/tools/fonts/XiaolaiSC.ttf",
    "yozai": "/home/hatch/workspace/tools/fonts/Yozai-Bold.ttf",
    "zpix": "/home/hatch/workspace/tools/fonts/zpix.ttf",
    "jiucheng": "/home/hatch/workspace/tools/fonts/JiuchenggongOukai-Regular.ttf",
    "lingfei": "/home/hatch/workspace/tools/fonts/LingfeiQingkai-Bold.ttf",
}
RAINBOW = [(255, 92, 122), (255, 179, 92), (255, 228, 92), (92, 255, 157),
           (92, 200, 255), (180, 92, 255)]


def text_mask(lines, font, pad):
    d = ImageDraw.Draw(Image.new("L", (8, 8)))
    widths, heights = [], []
    for ln in lines:
        bb = d.textbbox((0, 0), ln, font=font)
        widths.append(bb[2] - bb[0])
        heights.append(bb[3] - bb[1])
    line_h = int(max(heights) * 1.18)
    w = max(widths) + pad * 2
    h = line_h * len(lines) + pad * 2
    mask = Image.new("L", (w, h), 0)
    md = ImageDraw.Draw(mask)
    y = pad
    boxes = []
    for ln, lw in zip(lines, widths):
        bb = md.textbbox((0, 0), ln, font=font)
        md.text((pad - bb[0], y - bb[1]), ln, font=font, fill=255)
        boxes.append((pad - bb[0], y - bb[1], ln))
        y += line_h
    return mask, boxes, line_h


def dilate(mask, px):
    if px <= 0:
        return mask
    return mask.filter(ImageFilter.MaxFilter(px * 2 + 1))


def solid_layer(mask, color):
    layer = Image.new("RGBA", mask.size, color + (255,))
    layer.putalpha(mask)
    return layer


def gradient_layer(mask, top, bottom):
    w, h = mask.size
    grad = Image.new("RGB", (1, h))
    for y in range(h):
        t = y / max(1, h - 1)
        grad.putpixel((0, y), tuple(int(top[i] + (bottom[i] - top[i]) * t)
                                      for i in range(3)))
    layer = grad.resize((w, h)).convert("RGBA")
    layer.putalpha(mask)
    return layer


def build(lines, style, size, color, grad_top, grad_bottom, outline_px,
          font_path=FONT):
    font = ImageFont.truetype(font_path, size)
    pad = outline_px * 3 + 30
    mask, boxes, line_h = text_mask(lines, font, pad)
    out = Image.new("RGBA", mask.size, (0, 0, 0, 0))

    if style == "sticker":
        plate_mask = dilate(mask, outline_px + 16)
        plate = solid_layer(plate_mask, (255, 213, 79))
        out.alpha_composite(plate)
        out.alpha_composite(solid_layer(mask, (20, 20, 20)))
        return out.rotate(3, expand=True, resample=Image.BICUBIC)

    if style == "glow":
        halo = solid_layer(dilate(mask, outline_px), grad_bottom)
        halo = halo.filter(ImageFilter.GaussianBlur(14))
        out.alpha_composite(halo)
        out.alpha_composite(halo)
        out.alpha_composite(solid_layer(mask, (255, 255, 255)))
        return out

    if style == "extrude":
        depth = max(6, size // 12)
        for i in range(depth, 0, -1):
            sh = solid_layer(mask, (30, 30, 40))
            out.alpha_composite(sh, (i, i))
        out.alpha_composite(solid_layer(dilate(mask, outline_px), (0, 0, 0)))
        out.alpha_composite(gradient_layer(mask, grad_top, grad_bottom))
        return out

    if style == "double":
        out.alpha_composite(solid_layer(dilate(mask, outline_px * 2), (0, 0, 0)))
        out.alpha_composite(solid_layer(dilate(mask, outline_px), (255, 255, 255)))
        out.alpha_composite(solid_layer(mask, color))
        return out

    if style == "rainbow":
        out.alpha_composite(solid_layer(dilate(mask, outline_px), (0, 0, 0)))
        d = ImageDraw.Draw(out)
        idx = 0
        for x, y, ln in boxes:
            cx = x
            for ch in ln:
                d.text((cx, y), ch, font=font, fill=RAINBOW[idx % len(RAINBOW)] + (255,))
                cx += d.textlength(ch, font=font)
                idx += 1
        return out

    if style == "bubble":
        d = ImageDraw.Draw(out)
        bb = mask.getbbox()
        pad2 = 26
        rect = [bb[0] - pad2, bb[1] - pad2, bb[2] + pad2, bb[3] + pad2]
        d.rounded_rectangle(rect, radius=36, fill=(255, 255, 255, 255))
        cx = (rect[0] + rect[2]) // 2
        d.polygon([(cx - 26, rect[3] - 4), (cx + 26, rect[3] - 4),
                   (cx, rect[3] + 44)], fill=(255, 255, 255, 255))
        out.alpha_composite(solid_layer(mask, (20, 20, 20)))
        return out

    if style == "hollow":
        ring = Image.new("L", mask.size, 0)
        ring.paste(dilate(mask, outline_px), (0, 0))
        from PIL import ImageChops
        ring = ImageChops.subtract(ring, mask)
        out.alpha_composite(solid_layer(ring, color))
        return out

    if style == "glitch":
        for dx, col in [(-7, (255, 40, 90)), (7, (40, 220, 255))]:
            lay = solid_layer(mask, col)
            out.alpha_composite(lay, (dx, 0))
        out.alpha_composite(solid_layer(mask, (255, 255, 255)))
        return out

    if style == "neon":
        halo = solid_layer(dilate(mask, outline_px + 4), grad_bottom)
        halo = halo.filter(ImageFilter.GaussianBlur(10))
        out.alpha_composite(halo)
        out.alpha_composite(halo)
        ring_src = dilate(mask, outline_px)
        from PIL import ImageChops
        ring = ImageChops.subtract(ring_src, mask)
        out.alpha_composite(solid_layer(ring, grad_bottom))
        out.alpha_composite(solid_layer(mask, (255, 255, 255)))
        return out

    if style == "shadowpop":
        sh = solid_layer(mask, grad_bottom)
        out.alpha_composite(sh, (10, 10))
        out.alpha_composite(solid_layer(dilate(mask, outline_px), (0, 0, 0)))
        out.alpha_composite(solid_layer(mask, color))
        return out

    if style == "variety":
        d = ImageDraw.Draw(out)
        idx = 0
        for x, y, ln in boxes:
            cx = x
            for ch in ln:
                dy = -8 if idx % 2 == 0 else 6
                ch_mask = Image.new("L", (size * 2, size * 2), 0)
                cd = ImageDraw.Draw(ch_mask)
                cd.text((size // 2, size // 2), ch, font=font, fill=255)
                ch_out = Image.new("RGBA", ch_mask.size, (0, 0, 0, 0))
                ch_out.alpha_composite(solid_layer(dilate(ch_mask, outline_px), (0, 0, 0)))
                ch_out.alpha_composite(gradient_layer(ch_mask, grad_top, grad_bottom))
                ang = -6 if idx % 2 == 0 else 5
                ch_out = ch_out.rotate(ang, expand=False, resample=Image.BICUBIC)
                out.alpha_composite(ch_out, (cx - size // 2, y + dy - size // 2))
                cx += int(d.textlength(ch, font=font))
                idx += 1
        return out

    if style == "hot":
        # Douyin 热门花字: soft shadow + thick white outline + gradient fill
        sh = solid_layer(dilate(mask, outline_px + 4), (0, 0, 0))
        sh = sh.filter(ImageFilter.GaussianBlur(6))
        out.alpha_composite(sh, (6, 8))
        out.alpha_composite(solid_layer(dilate(mask, outline_px + 4),
                                        (255, 255, 255)))
        out.alpha_composite(gradient_layer(mask, grad_top, grad_bottom))
        return out

    if style == "marker":
        d = ImageDraw.Draw(out, "RGBA")
        bb = mask.getbbox()
        d.rounded_rectangle([bb[0] - 18, bb[1] + size // 3, bb[2] + 18,
                             bb[3] + 14], radius=18,
                            fill=(255, 235, 59, 200))
        out.alpha_composite(solid_layer(mask, (20, 20, 20)))
        return out

    if style == "cartoon3d":
        depth = max(8, size // 10)
        for i in range(depth, 0, -1):
            out.alpha_composite(solid_layer(dilate(mask, outline_px),
                                            (60, 30, 90)), (0, i))
        out.alpha_composite(solid_layer(dilate(mask, outline_px), (30, 10, 50)))
        out.alpha_composite(gradient_layer(mask, grad_top, grad_bottom))
        hl = Image.new("L", mask.size, 0)
        hd = ImageDraw.Draw(hl)
        bb = mask.getbbox()
        hd.rectangle([bb[0], bb[1], bb[2], bb[1] + (bb[3] - bb[1]) // 3], fill=90)
        from PIL import ImageChops
        hl = ImageChops.multiply(hl, mask)
        out.alpha_composite(solid_layer(hl, (255, 255, 255)))
        return out

    if style == "gradoutline":
        from PIL import ImageChops
        ring = ImageChops.subtract(dilate(mask, outline_px + 3), mask)
        out.alpha_composite(gradient_layer(ring, grad_top, grad_bottom))
        out.alpha_composite(solid_layer(mask, (255, 255, 255)))
        return out

    if style == "wave":
        import math
        d = ImageDraw.Draw(out)
        idx = 0
        for x, y, ln in boxes:
            cx = x
            for ch in ln:
                dy = int(math.sin(idx * 0.9) * size * 0.08)
                ch_mask = Image.new("L", (size * 2, size * 2), 0)
                cd = ImageDraw.Draw(ch_mask)
                cd.text((size // 2, size // 2), ch, font=font, fill=255)
                ch_out = Image.new("RGBA", ch_mask.size, (0, 0, 0, 0))
                ch_out.alpha_composite(solid_layer(dilate(ch_mask, outline_px), (0, 0, 0)))
                ch_out.alpha_composite(gradient_layer(ch_mask, grad_top, grad_bottom))
                out.alpha_composite(ch_out, (cx - size // 2, y + dy - size // 2))
                cx += int(d.textlength(ch, font=font))
                idx += 1
        return out

    # outline / gradient / metal
    out.alpha_composite(solid_layer(dilate(mask, outline_px), (0, 0, 0)))
    if style == "outline":
        out.alpha_composite(solid_layer(mask, color))
    elif style == "metal":
        out.alpha_composite(gradient_layer(mask, (240, 244, 248), (120, 130, 145)))
    else:  # gradient
        out.alpha_composite(gradient_layer(mask, grad_top, grad_bottom))
    return out


def parse_rgb(s):
    return tuple(int(x) for x in s.split(","))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--text", required=True)
    ap.add_argument("--style", default="gradient",
                    choices=["outline", "gradient", "double", "extrude",
                             "sticker", "glow", "rainbow", "metal",
                             "bubble", "hollow", "glitch", "neon",
                             "shadowpop", "variety", "marker", "cartoon3d",
                             "gradoutline", "wave", "hot"])
    ap.add_argument("--font", default="huangyou", choices=list(FONTS))
    ap.add_argument("--shear", type=float, default=0,
                    help="italic shear degrees, e.g. -12 for Douyin 粗斜体")
    ap.add_argument("--line-sizes", help="comma sizes per line, e.g. 60,170")
    ap.add_argument("--size", type=int, default=150)
    ap.add_argument("--color", default="255,213,79")
    ap.add_argument("--grad-top", default="255,240,150")
    ap.add_argument("--grad-bottom", default="255,140,40")
    ap.add_argument("--outline", type=int, default=7)
    ap.add_argument("--bg", help="background image to composite onto")
    ap.add_argument("--pos", default="60,60", help="x,y on background")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    lines = args.text.split("\\n")
    if args.line_sizes:
        sizes = [int(s) for s in args.line_sizes.split(",")]
        parts = [build([ln], args.style, sz, parse_rgb(args.color),
                       parse_rgb(args.grad_top), parse_rgb(args.grad_bottom),
                       args.outline, FONTS[args.font])
                 for ln, sz in zip(lines, sizes)]
        w = max(p.width for p in parts)
        h = sum(p.height for p in parts) - 30 * (len(parts) - 1)
        title = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        y = 0
        for p in parts:
            title.alpha_composite(p, (0, y))
            y += p.height - 30
    else:
        title = build(lines, args.style, args.size, parse_rgb(args.color),
                      parse_rgb(args.grad_top), parse_rgb(args.grad_bottom),
                      args.outline, FONTS[args.font])
    if args.shear:
        import math
        k = math.tan(math.radians(-args.shear))
        title = title.transform(
            (title.width + int(abs(k) * title.height), title.height),
            Image.AFFINE, (1, k, -k * title.height if k > 0 else 0, 0, 1, 0),
            resample=Image.BICUBIC)
    if args.bg:
        bg = Image.open(args.bg).convert("RGBA")
        x, y = (int(v) for v in args.pos.split(","))
        bg.alpha_composite(title, (x, y))
        bg.convert("RGB").save(args.out)
    else:
        title.save(args.out)
    print(f"wrote {args.out} style={args.style} size={title.size}")


if __name__ == "__main__":
    main()
