#!/usr/bin/env python3
from pathlib import Path
from PIL import Image
import os, re

root = Path(__file__).resolve().parents[1]
src = root / "assets" / "icon.png"
res = root / "android" / "app" / "src" / "main" / "res"
img = Image.open(src).convert("RGBA")

sizes = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
for density, size in sizes.items():
    folder = res / f"mipmap-{density}"
    folder.mkdir(parents=True, exist_ok=True)
    out = img.resize((size, size), Image.Resampling.LANCZOS)
    out.save(folder / "ic_launcher.png", optimize=True)
    out.save(folder / "ic_launcher_round.png", optimize=True)

adaptive = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
fg = img.resize((820, 820), Image.Resampling.LANCZOS)
adaptive.alpha_composite(fg, ((1024-820)//2, (1024-820)//2))
for density, size in sizes.items():
    folder = res / f"mipmap-{density}"
    adaptive.resize((size, size), Image.Resampling.LANCZOS).save(
        folder / "ic_launcher_foreground.png", optimize=True
    )

anydpi = res / "mipmap-anydpi-v26"
anydpi.mkdir(parents=True, exist_ok=True)
xml = '''<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@color/ic_launcher_background"/>
    <foreground android:drawable="@mipmap/ic_launcher_foreground"/>
</adaptive-icon>
'''
(anydpi / "ic_launcher.xml").write_text(xml, encoding="utf-8")
(anydpi / "ic_launcher_round.xml").write_text(xml, encoding="utf-8")

values = res / "values"
values.mkdir(parents=True, exist_ok=True)
(values / "ic_launcher_background.xml").write_text(
    '''<?xml version="1.0" encoding="utf-8"?>
<resources><color name="ic_launcher_background">#0754C8</color></resources>
''', encoding="utf-8"
)

gradle = root / "android" / "app" / "build.gradle"
if gradle.exists():
    data = gradle.read_text(encoding="utf-8")
    run_number = int(os.environ.get("GITHUB_RUN_NUMBER", "2"))
    data, n1 = re.subn(r'versionCode\s+\d+', f'versionCode {run_number + 1}', data, count=1)
    data, n2 = re.subn(r'versionName\\s+"[^"]+"', f'versionName "1.0.{run_number + 1}"', data, count=1)
    gradle.write_text(data, encoding="utf-8")
    print(f"Updated versionCode/versionName (matches: {n1}/{n2})")
print("Android launcher icons generated.")
