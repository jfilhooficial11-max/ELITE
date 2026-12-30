from PIL import Image, ImageDraw
from pathlib import Path

sizes = [48, 72, 96, 144, 192]
root = Path("android/app/src/main/res")
for size in sizes:
    img = Image.new("RGBA", (size, size), "#08080a")
    d = ImageDraw.Draw(img)
    pad = int(size * .13)
    outer = [(size//2, pad), (size-pad, size-pad), (pad, size-pad)]
    d.polygon(outer, fill="#e8bd3b")
    inner_pad = int(size * .34)
    inner = [(size//2, inner_pad), (size-inner_pad, size-inner_pad), (inner_pad, size-inner_pad)]
    d.polygon(inner, fill="#08080a")
    for folder in root.glob("mipmap-*"):
        folder.mkdir(parents=True, exist_ok=True)
        img.resize((size, size), Image.Resampling.LANCZOS).save(folder / "ic_launcher.png")
        img.resize((size, size), Image.Resampling.LANCZOS).save(folder / "ic_launcher_round.png")
        if folder.name != "mipmap-anydpi-v26":
            img.resize((size, size), Image.Resampling.LANCZOS).save(folder / "ic_launcher_foreground.png")
print("ELITE triangle launcher icons generated")
