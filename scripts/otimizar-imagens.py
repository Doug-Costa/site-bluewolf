"""Otimiza imagens da pasta assets/ para WebP e gera favicons e Open Graph (1200x630)."""
import json
import os
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "assets"
OUT_DIR = SRC_DIR / "img"
OUT_DIR.mkdir(parents=True, exist_ok=True)

DIMENSIONS = {}


def save_webp(src_name: str, out_name: str, max_w: int = 1200, quality: int = 82):
    src_path = SRC_DIR / src_name
    im = Image.open(src_path)
    im = ImageOps.exif_transpose(im)
    if im.mode in ("RGBA", "P"):
        bg = Image.new("RGB", im.size, (15, 15, 15))
        if im.mode == "RGBA":
            bg.paste(im, mask=im.split()[3])
        else:
            bg.paste(im)
        im = bg
    else:
        im = im.convert("RGB")

    w, h = im.size
    if w > max_w:
        nh = round(h * (max_w / w))
        im = im.resize((max_w, nh), Image.Resampling.LANCZOS)

    out_path = OUT_DIR / out_name
    im.save(out_path, "WEBP", quality=quality, method=6)
    DIMENSIONS[out_name] = {"width": im.size[0], "height": im.size[1]}
    print(f"{out_name}: {im.size[0]}x{im.size[1]} -> {out_path.stat().st_size / 1024:.1f} KB")


def main():
    # Hero desktop & mobile
    save_webp("hero.png", "hero.webp", max_w=1600, quality=80)
    save_webp("hero.png", "hero-mobile.webp", max_w=900, quality=78)

    # Real clinic photos
    save_webp("WhatsApp Image 2026-04-29 at 14.23.24.jpeg", "fisioterapia.webp", max_w=960, quality=82)
    save_webp("physio_manual.jpeg", "quiropraxia.webp", max_w=960, quality=82)
    save_webp("avaboots.jpeg", "recovery-botas.webp", max_w=960, quality=82)
    save_webp("ice_bath.jpeg", "recovery-gelo.webp", max_w=960, quality=82)
    save_webp("electro.jpeg", "eletroestimulacao.webp", max_w=960, quality=82)
    save_webp("WhatsApp Image 2026-04-29 at 14.22.19.jpeg", "preparacao-fisica.webp", max_w=960, quality=82)
    save_webp("run_with_wolf.jpeg", "ambiente-clinica.webp", max_w=1200, quality=80)

    # Logo cropped & optimized
    logo = Image.open(SRC_DIR / "logo.png").convert("RGBA")
    bbox = logo.getbbox()
    if bbox:
        logo = logo.crop(bbox)
    logo_sm = logo.copy()
    logo_sm.thumbnail((160, 160), Image.Resampling.LANCZOS)
    logo_webp = OUT_DIR / "logo.webp"
    logo_png = OUT_DIR / "logo.png"
    logo_sm.save(logo_webp, "WEBP", quality=90, method=6)
    logo_sm.save(logo_png, "PNG", optimize=True)
    DIMENSIONS["logo.webp"] = {"width": logo_sm.size[0], "height": logo_sm.size[1]}
    print(f"logo.webp: {logo_sm.size[0]}x{logo_sm.size[1]} -> {logo_webp.stat().st_size / 1024:.1f} KB")

    # Favicons on dark #0F0F0F background
    for sz, fname in [(32, "favicon-32.png"), (192, "favicon-192.png"), (180, "apple-touch-icon.png")]:
        canvas = Image.new("RGBA", (sz, sz), (15, 15, 15, 255))
        icon = logo.copy()
        pad = int(sz * 0.14)
        icon.thumbnail((sz - 2 * pad, sz - 2 * pad), Image.Resampling.LANCZOS)
        ox = (sz - icon.size[0]) // 2
        oy = (sz - icon.size[1]) // 2
        canvas.paste(icon, (ox, oy), icon)
        out_path = OUT_DIR / fname
        canvas.save(out_path, "PNG", optimize=True)
        print(f"{fname}: {sz}x{sz} -> {out_path.stat().st_size / 1024:.1f} KB")

    # Open Graph image 1200x630
    hero = Image.open(SRC_DIR / "hero.png").convert("RGB")
    og = ImageOps.fit(hero, (1200, 630), method=Image.Resampling.LANCZOS, centering=(0.5, 0.5))
    overlay = Image.new("RGBA", (1200, 630), (15, 15, 15, 115))
    og_rgba = Image.alpha_composite(og.convert("RGBA"), overlay)
    og_logo = logo.copy()
    og_logo.thumbnail((140, 140), Image.Resampling.LANCZOS)
    og_rgba.paste(og_logo, (56, 48), og_logo)
    og_path = OUT_DIR / "og-image.jpg"
    og_rgba.convert("RGB").save(og_path, "JPEG", quality=85, optimize=True, progressive=True)
    DIMENSIONS["og-image.jpg"] = {"width": 1200, "height": 630}
    print(f"og-image.jpg: 1200x630 -> {og_path.stat().st_size / 1024:.1f} KB")

    dims_path = OUT_DIR / "dimensions.json"
    dims_path.write_text(json.dumps(DIMENSIONS, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
