#!/usr/bin/env python3
"""HWPrivate 네이버 블로그 본문 이미지(1080x1080, 고정 스타일).
사용법: python3 blog/make_blog_img.py spec.json out_dir
spec: {"images":[{"type":"cover","kicker":"..","title":"..","sub":".."},
                 {"type":"table","title":"..","head":[..],"rows":[[..],..],"note":".."},
                 {"type":"list","title":"..","items":[["굵은 말","설명"],..],"note":".."}]}
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F=lambda w,s: ImageFont.truetype(f"{R}/fonts/Pretendard-{w}.otf", s)
NAVY=(24,44,79); GREEN=(3,199,90); INK=(30,30,30); GRAY=(110,110,110); BG=(248,249,251); LINE=(225,228,234)
W=H=1080
def frame(img,d):
    d.rectangle([0,0,W,96],fill=NAVY); d.text((60,48),"HWPrivate",font=F("ExtraBold",40),fill="white",anchor="lm")
    d.text((W-60,48),"경제 · 절세 노트",font=F("Medium",28),fill=(190,200,220),anchor="rm")
    d.rectangle([0,H-8,W,H],fill=GREEN)
def lines(d,xy,text,font,fill,gap=1.35,anchor="la"):
    x,y=xy
    for ln in text.split("\n"):
        d.text((x,y),ln,font=font,fill=fill,anchor=anchor); y+=int(font.size*gap)
    return y
def cover(s,d):
    d.rounded_rectangle([60,180,60+d.textlength(s["kicker"],font=F("Bold",34))+48,240],18,fill=GREEN)
    d.text((84,210),s["kicker"],font=F("Bold",34),fill="white",anchor="lm")
    y=lines(d,(60,300),s["title"],F("Black",84),INK,1.25)
    d.rectangle([60,y+30,200,y+38],fill=NAVY)
    lines(d,(60,y+80),s["sub"],F("Medium",40),GRAY,1.45)
def table(s,d):
    y=lines(d,(60,150),s["title"],F("ExtraBold",56),INK,1.25)+30
    n=len(s["head"]); cw=(W-120)/n; rh=96
    d.rectangle([60,y,W-60,y+rh],fill=NAVY)
    for i,h in enumerate(s["head"]): d.text((60+cw*i+cw/2,y+rh/2),h,font=F("Bold",34),fill="white",anchor="mm")
    y+=rh
    for r,row in enumerate(s["rows"]):
        d.rectangle([60,y,W-60,y+rh],fill="white" if r%2==0 else BG); d.line([60,y+rh,W-60,y+rh],fill=LINE,width=2)
        for i,c in enumerate(row):
            hl=c.startswith("*"); c=c.lstrip("*")
            d.text((60+cw*i+cw/2,y+rh/2),c,font=F("Bold" if hl or i==0 else "Medium",34),fill=(214,40,40) if hl else INK,anchor="mm")
        y+=rh
    if s.get("note"): lines(d,(60,y+36),s["note"],F("Medium",28),GRAY,1.45)
def lst(s,d):
    y=lines(d,(60,150),s["title"],F("ExtraBold",56),INK,1.25)+40
    for k,(b,t) in enumerate(s["items"]):
        d.rounded_rectangle([60,y,W-60,y+150],20,fill=BG,outline=LINE,width=2)
        d.ellipse([90,y+45,150,y+105],fill=GREEN); d.text((120,y+75),str(k+1),font=F("Bold",32),fill="white",anchor="mm")
        d.text((180,y+52),b,font=F("Bold",38),fill=NAVY,anchor="lm"); d.text((180,y+104),t,font=F("Medium",30),fill=INK,anchor="lm")
        y+=170
    if s.get("note"): lines(d,(60,y+16),s["note"],F("Medium",28),GRAY,1.45)
spec=json.load(open(sys.argv[1])); out=sys.argv[2]
for i,s in enumerate(spec["images"],1):
    img=Image.new("RGB",(W,H),"white"); d=ImageDraw.Draw(img); frame(img,d)
    {"cover":cover,"table":table,"list":lst}[s["type"]](s,d)
    img.save(f"{out}/{i:02d}.jpg",quality=92); print(f"{out}/{i:02d}.jpg")
