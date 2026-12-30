from PIL import Image, ImageDraw
from pathlib import Path

root = Path("android/app/src/main/res")
sizes = {
    "mipmap-mdpi": 48,
    "mipmap-hdpi": 72,
    "mipmap-xhdpi": 96,
    "mipmap-xxhdpi": 144,
    "mipmap-xxxhdpi": 192,
}

for folder_name, size in sizes.items():
    folder = root / folder_name
    folder.mkdir(parents=True, exist_ok=True)

    img = Image.new("RGBA", (size, size), "#08080a")
    draw = ImageDraw.Draw(img)
    pad = int(size * 0.13)
    outer = [(size // 2, pad), (size - pad, size - pad), (pad, size - pad)]
    draw.polygon(outer, fill="#e8bd3b")

    inner_pad = int(size * 0.34)
    inner = [
        (size // 2, inner_pad),
        (size - inner_pad, size - inner_pad),
        (inner_pad, size - inner_pad),
    ]
    draw.polygon(inner, fill="#08080a")

    img.save(folder / "ic_launcher.png")
    img.save(folder / "ic_launcher_round.png")
    img.save(folder / "ic_launcher_foreground.png")

# Keep mipmap-anydpi-v26 XML adaptive-icon definitions intact.
# PNGs must not be placed in this folder because they collide with the XML resources.
print("ELITE triangle launcher icons generated without duplicate resources")
