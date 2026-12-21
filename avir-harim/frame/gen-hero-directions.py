import sys
OUT = '/home/user/maoz-tzur/avir-harim/frame/'
F = '/tmp/claude-0/s/447574482111/scratchpad/fontspec/f/'
header = open('/tmp/claude-0/s/447574482111/scratchpad/header.html').read()

WA = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2z"/></svg>'

BASE = f'''
@font-face{{font-family:Telem;src:url({F}Telem-Regular.otf);font-weight:400}}
@font-face{{font-family:Telem;src:url({F}Telem-Bold.otf);font-weight:700}}
@font-face{{font-family:Telem;src:url({F}Telem-Black.otf);font-weight:900}}
:root{{--navy:#0A1934;--ink:#13254A;--sky:#BFE3F5;--blue:#45A9DF;--sun:#F9BC16}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Telem,sans-serif;background:var(--navy);color:#fff}}
.hero{{position:relative;height:100svh;min-height:640px;overflow:hidden}}
header{{position:absolute;inset:0 0 auto 0;height:108px;display:flex;align-items:center;gap:40px;padding:0 56px;z-index:10}}
header .logo{{height:76px}}
nav{{display:flex;gap:32px;font-size:17px}}
nav a{{color:#fff;font-weight:700;opacity:.9;white-space:nowrap}}
.h-actions{{margin-inline-start:auto;display:flex;align-items:center;gap:24px}}
.phone{{display:none}}
.pill{{display:inline-flex;align-items:center;gap:10px;background:var(--sun);color:var(--ink);font-weight:700;border-radius:999px;white-space:nowrap}}
.pill svg{{width:20px;height:20px}}
header .pill{{padding:12px 22px;font-size:16px}}
.burger{{display:none}}
.eyebrow{{display:flex;align-items:center;gap:14px;font-size:17px;font-weight:700;color:var(--sun);white-space:nowrap}}
.eyebrow b{{display:block;width:40px;height:2px;background:var(--sun)}}
.sub{{font-size:24px;font-weight:700;line-height:1.45;text-wrap:pretty}}
.ctas{{display:flex;align-items:center;gap:26px}}
.ctas .pill{{padding:17px 28px;font-size:19px}}
.link{{font-size:18px;font-weight:700;color:#fff;border-bottom:2px solid var(--sun);padding-bottom:3px;white-space:nowrap}}
.mbar{{display:none}}
@media (max-width:960px){{nav,header .pill{{display:none}}.burger{{display:block;margin-inline-start:auto;width:28px}}.burger span{{display:block;height:2.5px;background:#fff;border-radius:2px;margin:6px 0}}}}
@media (max-width:600px){{
  header{{height:68px;padding:0 18px}}header .logo{{height:52px}}
  .eyebrow{{font-size:13.5px;gap:10px}}.eyebrow b{{width:24px}}
  .sub{{font-size:18px}}
  .ctas{{flex-direction:column;align-items:stretch;gap:14px}}.ctas .pill{{justify-content:center;padding:16px;font-size:18px}}.link{{align-self:center}}
  .hero{{height:calc(100svh - 70px)}}
  .mbar{{display:flex;position:fixed;inset:auto 0 0 0;z-index:20;gap:10px;padding:10px 14px;background:rgba(10,25,52,.95);border-top:1px solid rgba(255,255,255,.12)}}
  .mbar a{{flex:1;display:flex;align-items:center;justify-content:center;height:50px;border-radius:999px;font-weight:700;font-size:16px}}
  .mbar .w{{background:var(--sun);color:var(--ink)}}.mbar .t{{flex:0 0 120px;border:1.5px solid #fff}}
}}
'''

def page(title, css, body):
    return f'''<!DOCTYPE html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<!-- הפונט טלם נטען מקומית לצילום המסך בלבד. אין להעלות את קבצי הפונט. -->
<style>{BASE}{css}</style></head>
<body><section class="hero">
{header}
{body}
</section>
<div class="mbar"><a class="w">שליחת הודעה בוואטסאפ</a><a class="t">חיוג</a></div>
</body></html>'''

CTAS = f'<div class="ctas"><a class="pill">{WA}שליחת הודעה בוואטסאפ</a><a class="link">לפרויקטים שלנו ←</a></div>'

FIT = '''<script>
// מתאים את גודל המילה הענקית לרוחב בדיוק (בלי שבירה ובלי חיתוך)
for(const g of document.querySelectorAll('.giant')){g.innerHTML='<span>'+g.textContent+'</span>';const sp=g.firstChild;sp.style.background='inherit';const w=g.clientWidth;const f=parseFloat(getComputedStyle(g).fontSize);g.style.fontSize=(f*w/sp.getBoundingClientRect().width*0.99)+'px';g.innerHTML=g.textContent;}
</script>'''
# ---------- A: photo inside the giant word ----------
A_css = '''
.top{position:absolute;top:150px;right:56px;left:56px;display:flex;justify-content:space-between;align-items:flex-start;gap:40px;z-index:3}
.top .r{display:flex;flex-direction:column;gap:18px}
.top .r .l{font-size:84px;font-weight:700;color:var(--sky);line-height:1}
.top .lft{display:flex;flex-direction:column;gap:24px;align-items:flex-end;max-width:470px;text-align:left}
.top .lft .sub{text-align:right;align-self:stretch}
.giant{display:block;overflow:hidden;position:absolute;right:56px;left:56px;bottom:36px;z-index:2;font-weight:900;line-height:.86;
  font-size:19vw;letter-spacing:-.01em;white-space:nowrap;text-align:center;
  background:url(assets/hero-street-golden.jpg) 50% 72%/cover;-webkit-background-clip:text;background-clip:text;color:transparent}
.giant-shadow{position:absolute;right:40px;left:40px;bottom:34px;z-index:1;font-weight:900;line-height:.82;font-size:23.2vw;white-space:nowrap;text-align:center;color:rgba(69,169,223,.12);transform:translate(-10px,10px)}
.rule{position:absolute;right:56px;left:56px;top:318px;height:1px;background:rgba(255,255,255,.18);z-index:3}
@media (min-width:961px){
  .top{top:196px}
  .top .lft{position:absolute;right:0;left:0;top:508px;bottom:auto;max-width:none;flex-direction:row;justify-content:space-between;align-items:center;text-align:right}
  .top .lft .sub{align-self:center;font-size:26px}
  .rule{top:676px;bottom:auto}
  .giant{top:318px;bottom:auto;right:24px;left:24px}
}
@media (max-width:960px){.top{flex-direction:column}.top .lft{align-items:flex-start;text-align:right}.rule{display:none}}
@media (max-width:600px){
  .hero{display:flex;flex-direction:column;padding:92px 18px 0}
  .top{display:contents}
  .top .r{order:1;gap:12px}.top .r .l{font-size:17vw}
  .giant{order:2;position:relative;right:auto;left:auto;bottom:auto;margin:2px 0 14px;text-align:right}
  .top .lft{order:3;max-width:none;align-items:stretch;gap:18px}
  .rule{display:none}
}
'''
A_body = f'''
<div class="top">
  <div class="r"><p class="eyebrow"><b></b>ליזמים ולקבלני ביצוע</p><h1><span class="l">מיזוג אויר</span><span class="sr" style="position:absolute;clip:rect(0 0 0 0)">לפרויקטים</span></h1></div>
  <div class="lft"><p class="sub">הכנות צנרת בשלב השלד, והתקנה בגמר.</p>{CTAS}</div>
</div>
<div class="rule"></div>
<div class="giant" aria-hidden="true">לפרויקטים</div>
{FIT}
'''

# ---------- B: logo porthole ----------
B_css = '''
.port{position:absolute;z-index:2;left:-60px;top:130px;width:700px;height:700px;border-radius:50%;overflow:hidden}
.port img{width:100%;height:100%;object-fit:cover;object-position:62% 70%}
.ring{position:absolute;z-index:3;left:-96px;top:94px;width:772px;height:772px;pointer-events:none}
.sunb{position:absolute;z-index:1;left:470px;top:110px;width:230px;height:230px;border-radius:50%;background:var(--sun);box-shadow:0 0 120px 20px rgba(249,188,22,.18)}
.copy{position:absolute;z-index:4;right:56px;top:50%;transform:translateY(-44%);width:min(660px,48%)}
.copy .eyebrow{margin-bottom:24px}
h1{font-size:clamp(64px,9.4vw,146px);line-height:.95}
h1 span{display:block;white-space:nowrap}
h1 .l{color:var(--sky);font-weight:700}
h1 .b{font-weight:900;margin-inline-end:-150px}
.copy .sub{margin:30px 0 32px}
@media (max-width:960px){.copy{width:auto;left:40px;right:40px;top:auto;bottom:40px;transform:none}.port{left:50%;transform:translateX(-50%);top:110px;width:420px;height:420px}.ring,.sunb{display:none}h1 .b{margin:0}}
@media (max-width:600px){
  .copy{left:18px;right:18px;bottom:22px}
  h1{font-size:19vw}
  .copy .sub{margin:16px 0 20px}
  .port{width:250px;height:250px;top:80px;left:auto;right:-40px;transform:none}
  .sunb{display:block;width:90px;height:90px;left:auto;right:170px;top:84px}
  .ring{display:block;width:290px;height:290px;left:auto;right:-60px;top:60px}
  .copy .eyebrow{margin-bottom:12px}
}
'''
import math
def pt(r,a): a=math.radians(a); return f'{r*math.cos(a):.1f},{r*math.sin(a):.1f}'
B_ring = f'''<svg class="ring" viewBox="-200 -200 400 400" fill="none" stroke-linecap="round" aria-hidden="true">
<path d="M{pt(192,118)} A192,192 0 1 1 {pt(192,62)}" stroke="#fff" stroke-width="1.6"/>
<path d="M{pt(184,-78)} A184,184 0 0 1 {pt(184,-34)}" stroke="#45A9DF" stroke-width="2"/>
<path d="M{pt(178,-66)} A178,178 0 0 1 {pt(178,-42)}" stroke="#45A9DF" stroke-width="1.4" opacity=".7"/></svg>'''
B_body = f'''
<div class="sunb"></div>
<div class="port"><img src="assets/hero-street-golden.jpg" alt="קווי צנרת מיזוג פרושים לאורך רחוב בשכונה חדשה"></div>
{B_ring}
<div class="copy"><p class="eyebrow"><b></b>ליזמים ולקבלני ביצוע</p>
<h1><span class="l">מיזוג אויר</span><span class="b">לפרויקטים</span></h1>
<p class="sub">הכנות צנרת בשלב השלד, והתקנה בגמר.</p>{CTAS}</div>
'''

# ---------- C: the three stages ----------
C_css = '''
.copy{position:absolute;z-index:3;top:130px;right:56px;left:56px}
h1{font-size:clamp(60px,10.2vw,176px);line-height:.92;white-space:nowrap}
h1 .l{color:var(--sky);font-weight:700}h1 .b{font-weight:900;margin-inline-start:.18em}
.eyebrow{margin-bottom:20px}
.lower{position:absolute;z-index:3;right:56px;left:56px;bottom:0;top:400px;display:flex;gap:40px}
.lower .info{width:360px;flex-shrink:0;display:flex;flex-direction:column;gap:28px;padding-top:26px}
.lower .info .ctas{flex-direction:column;align-items:flex-start;gap:18px}
.stages{flex:1;display:grid;grid-template-columns:repeat(3,1fr);gap:18px;align-items:start}
.st{position:relative;border-radius:20px;overflow:hidden;height:400px}
.st:nth-child(2){margin-top:40px}.st:nth-child(3){margin-top:80px}
.stages{height:480px}
.st img{width:100%;height:100%;object-fit:cover;display:block}
.st::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,25,52,0) 45%,rgba(10,25,52,.85))}
.st figcaption{position:absolute;z-index:2;right:18px;left:18px;bottom:18px;display:flex;justify-content:space-between;align-items:baseline}
.st b{font-size:28px;font-weight:900}.st i{font-style:normal;font-size:14px;font-weight:700;color:var(--sky)}
.st em{position:absolute;z-index:2;top:14px;right:16px;font-style:normal;font-size:13px;font-weight:700;background:rgba(10,25,52,.6);padding:5px 10px;border-radius:999px}
@media (max-width:960px){.lower{flex-direction:column;top:330px}.lower .info{width:auto;padding:0}.lower .info .ctas{flex-direction:row}.st{height:300px}}
@media (max-width:600px){
  .copy{top:92px;right:18px;left:18px}h1{font-size:19vw;white-space:normal}h1 span{display:block;white-space:nowrap}h1 .b{margin:0}
  .eyebrow{margin-bottom:12px}
  .lower{top:330px;right:18px;left:18px;gap:20px}
  .lower .info{gap:18px}.lower .info .ctas{flex-direction:column;align-items:stretch}
  .stages{display:flex;gap:12px;margin:0 -18px;padding:0 18px;overflow:hidden}
  .st{flex:0 0 46%;height:220px}.st:nth-child(2){margin-top:24px}.st:nth-child(3){margin-top:48px}
  .st b{font-size:20px}.st i{display:none}
}
'''
def st(n, img, name, txt):
    return f'<figure class="st"><img src="assets/{img}" alt="{name}: {txt}"><em>0{n}</em><figcaption><b>{name}</b><i>{txt}</i></figcaption></figure>'
C_body = f'''
<div class="copy"><p class="eyebrow"><b></b>ליזמים ולקבלני ביצוע</p>
<h1><span class="l">מיזוג אויר</span> <span class="b">לפרויקטים</span></h1></div>
<div class="lower">
  <div class="info"><p class="sub">הכנות צנרת בשלב השלד, והתקנה בגמר.</p>{CTAS}</div>
  <div class="stages">{st(1,'st-1.jpg','שלד','הכנות צנרת')}{st(2,'st-2.jpg','בנייה','חיבורים והלחמות')}{st(3,'st-3.jpg','גמר','התקנה ומסירה')}</div>
</div>
'''
for n, t, c, b in [('C1', 'אויר הרים – כיוון 1: צילום בתוך המילה', A_css, A_body),
                   ('C2', 'אויר הרים – כיוון 2: חלון עגול מהלוגו', B_css, B_body),
                   ('C3', 'אויר הרים – כיוון 3: שלושת השלבים', C_css, C_body)]:
    open(OUT + f'hero-{n}.html', 'w').write(page(t, c, b))
print('ok')
