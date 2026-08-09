#!/usr/bin/env python3
"""
Rasterize the full icon program.
Run after any edit to brand/*.svg:   python3 build-icons.py
Needs: pip install cairosvg pillow

Inputs
  brand/icon.svg      app tile — opaque, bold (512 grid)
  brand/favicon.svg   tab mark — thick strokes, survives 16px
  brand/maskable.svg  Android maskable — content inside the 60% safe zone
  brand/mask-icon.svg Safari pinned tab — monochrome silhouette
  brand/share.svg     1200x630 social card

Outputs -> assets/ (all committed; never gitignored)
"""
import pathlib, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent
BRAND, OUT = ROOT / "brand", ROOT / "assets"
OUT.mkdir(exist_ok=True)

# every size a browser, phone or store may ask for
FAVICON  = [16, 32, 48, 64, 96, 128, 256]
APP      = [120, 128, 144, 152, 167, 180, 192, 256, 384, 512, 1024]
MASKABLE = [192, 512]

def render(svg, png, w, h=None):
    h = h or w
    try:
        import cairosvg
        cairosvg.svg2png(url=str(svg), write_to=str(png), output_width=w, output_height=h)
    except ImportError:
        subprocess.run(["convert", "-background", "none", "-density", "1024",
                        str(svg), "-resize", f"{w}x{h}!", str(png)], check=True)
    return png

def main():
    need = ["icon.svg", "favicon.svg", "maskable.svg", "mask-icon.svg", "share.svg", "share-square.svg"]
    for n in need:
        if not (BRAND / n).exists():
            sys.exit(f"missing brand/{n}")

    print("tab favicons (from favicon.svg):")
    for s in FAVICON:
        render(BRAND / "favicon.svg", OUT / f"favicon-{s}.png", s)
        print(f"  favicon-{s}.png")

    print("app icons (from icon.svg):")
    for s in APP:
        render(BRAND / "icon.svg", OUT / f"icon-{s}.png", s)
        print(f"  icon-{s}.png")

    print("maskable (from maskable.svg):")
    for s in MASKABLE:
        render(BRAND / "maskable.svg", OUT / f"maskable-{s}.png", s)
        print(f"  maskable-{s}.png")

    print("share cards:")
    render(BRAND / "share.svg", OUT / "og.png", 1200, 630)      # wide — iMessage, Slack, X
    render(BRAND / "share-square.svg", OUT / "og-square.png", 1200)  # iMessage & Instagram square crops
    render(BRAND / "share.svg", OUT / "og-2x.png", 2400, 1260)  # retina / high-DPI scrapers
    print("  og.png 1200x630\n  og-square.png 1200x1200\n  og-2x.png 2400x1260")

    # Apple touch icons are plain copies at the exact names iOS looks for
    apple = {"apple-touch-icon.png": 180, "apple-touch-icon-precomposed.png": 180,
             "apple-touch-icon-120x120.png": 120, "apple-touch-icon-152x152.png": 152,
             "apple-touch-icon-167x167.png": 167, "apple-touch-icon-180x180.png": 180}
    for name, size in apple.items():
        shutil.copyfile(OUT / f"icon-{size}.png", OUT / name)
    print("  apple-touch-icon set (120/152/167/180)")

    # Windows tile
    shutil.copyfile(OUT / "icon-144.png", OUT / "mstile-144.png")

    # multi-resolution .ico — 16 through 256 so Windows/Chrome pick the sharpest
    from PIL import Image
    base = Image.open(OUT / "favicon-256.png").convert("RGBA")
    base.save(ROOT / "favicon.ico",
              sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
    shutil.copyfile(ROOT / "favicon.ico", OUT / "favicon.ico")
    print("  favicon.ico 16/24/32/48/64/128/256")

    # vector copies served directly
    for n in ("favicon.svg", "mask-icon.svg", "icon.svg"):
        shutil.copyfile(BRAND / n, OUT / n)

    print("\nbudget check:")
    for name, cap in (("og.png", 600), ("og-square.png", 600), ("og-2x.png", 1200), ("icon-1024.png", 400)):
        kb = (OUT / name).stat().st_size // 1024
        flag = "  <-- OVER BUDGET" if kb > cap else ""
        print(f"  {name}: {kb} KB (cap {cap}){flag}")

if __name__ == "__main__":
    main()
