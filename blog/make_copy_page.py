#!/usr/bin/env python3
"""HWPrivate 블로그 '복붙용 원고 페이지' 생성기 (11/26 페이지와 같은 구조).
사용법: python3 blog/make_copy_page.py blog/YYYY-MM-DD  → blog/YYYY-MM-DD/copy.html
post.txt 형식: [제목] / [본문] / [태그]. 본문의 '■ 소제목' → 【소제목】, '[이미지 N: 설명]' → 이미지 자리.
"""
import base64, html, json, re, sys, os
d=sys.argv[1]; raw=open(f"{d}/post.txt",encoding="utf-8").read()
title=raw.split("[제목]")[1].split("[본문]")[0].strip()
body=raw.split("[본문]")[1].split("[태그]")[0].strip("\n")
tagsec=raw.split("[태그]")[1].strip().splitlines()[0].strip()
date=os.path.basename(d.rstrip("/")).replace("-",".")
greet="안녕하세요, 세금과 돈 이야기를 쉽게 풀어드리는 HWPrivate예요."
lines=[greet,""]+body.splitlines()
# collapse 2+ blank lines
out=[];blank=False
for l in lines:
    if not l.strip():
        if not blank: out.append("")
        blank=True
    else: out.append(l.rstrip()); blank=False
P='<p style="color:#000000;font-size:16px;line-height:1.8;">'; GAP='<p style="color:#000000;">&nbsp;</p>'
clip=[];prev=[];plain=[];imgs=[]
for l in out:
    if not l: clip.append(GAP); prev.append('<div class="gap"></div>'); plain.append(""); continue
    m=re.match(r"\[이미지 (\d+): (.*)\]",l)
    if m:
        n,desc=m.groups(); imgs.append((n,desc))
        clip.append(f'<p style="color:#000000;font-size:16px;line-height:1.8;color:#03a64b;"><b>▶ [이미지 {n}] 자리 — 이 줄을 지우고 이미지 {n}을 붙여넣으세요</b></p>')
        prev.append(f'<div class="ph">▶ [이미지 {n}] 자리</div>'); plain.append(f"[이미지 {n}]"); continue
    if l.startswith("■ "):
        h=f"【{l[2:].strip()}】"; e=html.escape(h)
        clip.append(f'<p style="color:#000000;font-size:16px;line-height:1.8;font-size:19px;"><b>{e}</b></p>')
        prev.append(f"<h3>{e}</h3>"); plain.append(h); continue
    e=html.escape(l)
    if re.match(r"Q\d*\.",l): clip.append(f"{P}<b>{e}</b></p>"); prev.append(f"<p><b>{e}</b></p>")
    else: clip.append(f"{P}{e}</p>"); prev.append(f"<p>{e}</p>")
    plain.append(l)
imghtml=""
for n,desc in imgs:
    b=base64.b64encode(open(f"{d}/{int(n):02d}.jpg","rb").read()).decode()
    imghtml+=f'<div class="img"><img src="data:image/jpeg;base64,{b}" alt="{html.escape(desc)}" width="1080" height="1080"><div class="ib"><span>이미지 {n} · {html.escape(desc)}</span><button type="button" class="ci">이미지 {n} 복사</button><button type="button" class="dl" data-f="{date}_{int(n):02d}.jpg">이미지 {n} 저장</button></div></div>'
page=f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>HWPrivate 블로그 원고 {date}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;900&display=swap">
<style>
/* layout: 붙여넣는 순서대로 — 제목, 본문, 이미지, 태그 */
:root{{--bg:#f5f6f8;--paper:#fff;--ink:#19191c;--sub:#62646e;--line:#e3e4ea;--accent:#03a64b;--warn:#c8334f;--ok:#1f8a5b;--f:"Noto Sans KR",system-ui,-apple-system,"Malgun Gothic",sans-serif}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#111214;--paper:#1b1c20;--ink:#ecedf1;--sub:#a2a4ae;--line:#2e3036;--accent:#3ddc84;--warn:#ff7d95;--ok:#5fd3a0;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#111214;--paper:#1b1c20;--ink:#ecedf1;--sub:#a2a4ae;--line:#2e3036;--accent:#3ddc84;--warn:#ff7d95;--ok:#5fd3a0;color-scheme:dark}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font-family:var(--f);font-size:16px;line-height:1.75;padding:24px 16px 64px}}
.wrap{{max-width:760px;margin:0 auto;display:grid;gap:18px}}h1{{font-size:22px;font-weight:900;margin:0;text-wrap:balance}}.lead{{margin:4px 0 0;color:var(--sub);font-size:14px}}
.step{{background:var(--paper);border:1px solid var(--line);border-radius:12px;padding:16px 18px;display:grid;gap:10px;min-width:0}}
.sh{{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}}.sh b{{font-size:15px}}.sh b i{{font-style:normal;color:var(--accent);margin-right:6px}}
.hint{{font-size:13px;color:var(--sub);margin:0}}.val{{font-weight:700;word-break:keep-all}}
button{{font:inherit;font-size:14px;font-weight:700;border:0;border-radius:8px;padding:9px 14px;min-height:40px;background:var(--accent);color:#fff;cursor:pointer;white-space:nowrap}}
button:focus-visible{{outline:3px solid var(--warn);outline-offset:2px}}button.done{{background:var(--ok)}}button.fail{{background:var(--warn)}}
.prev{{border-top:1px solid var(--line);padding-top:12px;max-height:420px;overflow:auto;font-size:15px}}.prev h3{{font-size:17px;font-weight:900;margin:0}}.prev p{{margin:0}}.prev .gap{{height:1.2em}}
.ph{{color:var(--accent);font-weight:700}}.imgs{{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}}
.img{{border:1px solid var(--line);border-radius:10px;overflow:hidden;display:grid;align-content:start}}.img img{{width:100%;height:auto;display:block}}button.dl{{background:transparent;color:var(--accent);border:1px solid var(--accent)}}
.ib{{display:grid;gap:8px;padding:10px;font-size:13px;color:var(--sub)}}#clip{{position:fixed;left:-9999px;top:0;background:#fff;color:#000}}
</style></head><body>
<div class="wrap">
<header><h1>HWPrivate 블로그 원고 · {date}</h1><p class="lead">위에서부터 순서대로 복사해서 네이버 에디터에 붙여넣으면 돼요. 저장(임시저장) 후 확인하고 발행만 직접 눌러주세요.</p></header>
<section class="step"><div class="sh"><b><i>1</i>제목</b><button type="button" id="bt">제목 복사</button></div><div class="val" id="t">{html.escape(title)}</div></section>
<section class="step"><div class="sh"><b><i>2</i>본문 (글자만)</b><button type="button" id="bb">본문 복사</button></div>
<p class="hint">검은 글씨, 소제목 굵게, 문단 사이 빈 줄까지 맞춰서 복사돼요. 이미지 자리에는 "▶ [이미지 N] 자리" 줄이 들어가요.</p>
<div class="prev">{"".join(prev)}</div></section>
<section class="step"><div class="sh"><b><i>3</i>이미지 {len(imgs)}장</b></div>
<p class="hint">네이버에 붙여넣은 "▶ [이미지 N] 자리" 줄을 지우고, 그 자리에 커서를 둔 채 아래 버튼으로 복사한 이미지를 Ctrl+V로 붙여넣어요. 버튼이 안 되면 이미지를 우클릭(휴대폰은 길게 누르기)해 "이미지 복사"를 누르거나, "저장" 버튼으로 내려받아 네이버 사진 첨부로 올려도 돼요.</p>
<div class="imgs">{imghtml}</div></section>
<section class="step"><div class="sh"><b><i>4</i>태그</b><button type="button" id="bg">태그 복사</button></div><div class="val" id="g">{html.escape(tagsec)}</div></section>
</div>
<div id="clip" aria-hidden="true">{"".join(clip)}</div>
<script>
{{
const PLAIN={json.dumps(chr(10).join(plain)+chr(10),ensure_ascii=False)};
function mark(b,ok,msg){{const o=b.dataset.o||(b.dataset.o=b.textContent);b.textContent=ok?'복사됐어요':(msg||'선택됨 · Ctrl+C');b.classList.toggle('done',ok);b.classList.toggle('fail',!ok);setTimeout(()=>{{b.textContent=o;b.classList.remove('done','fail')}},2600)}}
function sel(el){{const r=document.createRange();r.selectNodeContents(el);const s=getSelection();s.removeAllRanges();s.addRange(r)}}
async function copyText(el,b){{try{{await navigator.clipboard.writeText(el.textContent.trim());mark(b,true)}}catch(e){{sel(el);mark(b,false)}}}}
document.getElementById('bt').onclick=e=>copyText(document.getElementById('t'),e.currentTarget);
document.getElementById('bg').onclick=e=>copyText(document.getElementById('g'),e.currentTarget);
document.getElementById('bb').onclick=async e=>{{const b=e.currentTarget,el=document.getElementById('clip');
 try{{await navigator.clipboard.write([new ClipboardItem({{'text/html':new Blob([el.innerHTML],{{type:'text/html'}}),'text/plain':new Blob([PLAIN],{{type:'text/plain'}})}})]);mark(b,true);return}}catch(x){{}}
 sel(el);let ok=false;try{{ok=document.execCommand('copy')}}catch(x){{}}getSelection().removeAllRanges();mark(b,ok,'복사 실패 · 다시 눌러주세요')}};
document.querySelectorAll('.ci').forEach(b=>b.onclick=async()=>{{const img=b.closest('.img').querySelector('img');
 try{{const c=document.createElement('canvas');c.width=img.naturalWidth;c.height=img.naturalHeight;c.getContext('2d').drawImage(img,0,0);
 const blob=await new Promise(r=>c.toBlob(r,'image/png'));await navigator.clipboard.write([new ClipboardItem({{'image/png':blob}})]);mark(b,true)}}
 catch(x){{mark(b,false,'우클릭 → 이미지 복사')}}}});
 document.querySelectorAll('.dl').forEach(b=>b.onclick=async()=>{{const img=b.closest('.img').querySelector('img'),f=b.dataset.f;
 const blob=await (await fetch(img.src)).blob();let dl=null;try{{dl=window.claude&&window.claude.use?await window.claude.use('downloads'):null}}catch(x){{}}
 if(dl){{try{{await dl.save({{filename:f,data:blob}});mark(b,true,'')}}catch(x){{mark(b,false,x&&x.code==='declined'?'취소됨':'저장 안 됨 · 길게 눌러 저장')}}return}}
 const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=f;document.body.appendChild(a);a.click();a.remove();mark(b,true)}});
}}
</script>
</body></html>'''
open(f"{d}/copy.html","w",encoding="utf-8").write(page); print(f"{d}/copy.html", len(page))
