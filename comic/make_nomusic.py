#!/usr/bin/env python3
"""만화 카드(1080x1350)들로 음악 없는 9:16(1080x1920) 영상 만들기.
사용법: python3 comic/make_nomusic.py <만화폴더> "<노란 제목>" 3.5,4,4,4,5.6,4.5
  → <만화폴더>/reel/reel_nomusic.mp4 (+ cover.jpg)
각 장을 가운데(y=285)에 두고 위아래는 같은 그림을 크게 흐리게(밝기 0.3), 1장 위(y≈150)에 노란 제목.
"""
import os, subprocess, sys, glob
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw, ImageFont
d, title, durs = os.path.abspath(sys.argv[1]), sys.argv[2], [float(x) for x in sys.argv[3].split(",")]
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pages = sorted(glob.glob(os.path.join(d, "0[0-9].jpg")))
assert len(pages) == len(durs), (len(pages), len(durs))
out = os.path.join(d, "reel"); tmp = os.path.join(out, "_tmp"); os.makedirs(tmp, exist_ok=True)
font = ImageFont.truetype(f"{R}/fonts/Pretendard-Black.otf", 72)
lst = []
for i, p in enumerate(pages):
    im = Image.open(p).convert("RGB").resize((1080, 1350))
    bg = im.resize((1536, 1920)).crop((228, 0, 1308, 1920)).filter(ImageFilter.GaussianBlur(40))
    bg = ImageEnhance.Brightness(bg).enhance(0.3)
    bg.paste(im, (0, 285))
    if i == 0 and title:
        dr = ImageDraw.Draw(bg)
        dr.text((540, 150), title, font=font, fill="#FFD43B", anchor="mm", stroke_width=6, stroke_fill="black")
    f = os.path.join(tmp, f"f{i}.png"); bg.save(f)
    if i == 0: bg.save(os.path.join(out, "cover.jpg"), quality=90)
    lst.append(f"file '{f}'\nduration {durs[i]}")
lst.append(f"file '{f}'")
open(os.path.join(tmp, "list.txt"), "w").write("\n".join(lst) + "\n")
mp4 = os.path.join(out, "reel_nomusic.mp4")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(tmp, "list.txt"),
                "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-an", mp4], check=True)
subprocess.run(["rm", "-rf", tmp])
print(mp4, sum(durs), "s")
