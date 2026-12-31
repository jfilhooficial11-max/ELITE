from PIL import Image, ImageDraw
from pathlib import Path

root = Path("android/app/src/main/res")
src = Image.open("assets/icon.png").convert("RGBA")
sizes = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}

for density, size in sizes.items():
    folder = root / f"mipmap-{density}"
    folder.mkdir(parents=True, exist_ok=True)
    src.resize((size, size), Image.LANCZOS).save(folder / "ic_launcher.png")

    mask = Image.new("L", (size * 4, size * 4), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size * 4 - 1, size * 4 - 1), fill=255)
    round_icon = src.resize((size, size), Image.LANCZOS)
    round_icon.putalpha(mask.resize((size, size), Image.LANCZOS))
    round_icon.save(folder / "ic_launcher_round.png")

    # Adaptive icon: 108dp canvas, Android shows only the central 72dp.
    canvas = round(size * 108 / 48)
    art = round(canvas * 0.70)
    fg = Image.new("RGBA", (canvas, canvas), "#000000")
    fg.paste(src.resize((art, art), Image.LANCZOS), ((canvas - art) // 2,) * 2)
    fg.save(folder / "ic_launcher_foreground.png")

print("ELITE launcher icons generated from assets/icon.png")
