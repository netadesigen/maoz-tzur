OUT = '/home/user/maoz-tzur/avir-harim/frame/'
F = '/tmp/claude-0/s/447574482111/scratchpad/fontspec/f/'
WA = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2z"/></svg>'

THEMES = {
 # לבן: הרקע של הלוגו. הכחול של הלוגו בגוון שעובר ניגודיות לטקסט
 'W': dict(bg='#FFFFFF', head='#2F8FCB', text='#1F78AE', line='rgba(31,120,174,.22)', logo='assets/logo-header.png', burger='#1F78AE', mbar='rgba(255,255,255,.95)', ttl='אויר הרים – פתיח בצבעי הלוגו (לבן)'),
 # כחול הלוגו (מעט עמוק יותר כדי שטקסט לבן יעבור ניגודיות)
 'B': dict(bg='#2F8FCB', head='#FFFFFF', text='#FFFFFF', line='rgba(255,255,255,.35)', logo='assets/logo-header-dark.png', burger='#FFFFFF', mbar='rgba(47,143,203,.96)', ttl='אויר הרים – פתיח בצבעי הלוגו (כחול)'),
 # כהה מדויק לפי הלוגו: אותו גוון של הכחול בלוגו (201°), רק עמוק
 'K1': dict(bg='#07293B', head='#45A9DF', text='#FFFFFF', line='rgba(255,255,255,.18)', logo='assets/logo-header.png', burger='#FFFFFF', mbar='rgba(7,41,59,.96)', ttl='אויר הרים – פתיח כהה בגוון הלוגו'),
 'K2': dict(bg='#0B223D', head='#45A9DF', text='#FFFFFF', line='rgba(255,255,255,.18)', logo='assets/logo-header.png', burger='#FFFFFF', mbar='rgba(11,34,61,.96)', ttl='אויר הרים – פתיח כהה נוטה לנייבי'),
 'K3': dict(bg='#041A2A', head='#45A9DF', text='#FFFFFF', line='rgba(255,255,255,.18)', logo='assets/logo-header.png', burger='#FFFFFF', mbar='rgba(4,26,42,.96)', ttl='אויר הרים – פתיח כמעט שחור בגוון הלוגו'),
 # הפלטה שרצינו למיתוג החדש (ערפל הרים / טורקיז עמוק / תכלת קרח) + הצהוב של השמש
 'P': dict(bg='#0E3B47', head='#3FC1D6', text='#F3F6F5', line='rgba(63,193,214,.35)', logo='assets/logo-header-dark.png', burger='#F3F6F5', mbar='rgba(14,59,71,.96)', ttl='אויר הרים – פתיח בפלטת המיתוג החדש + שמש (כהה)'),
 'PL': dict(bg='#F3F6F5', head='#0E3B47', text='#0E3B47', line='rgba(63,193,214,.6)', logo='assets/logo-header.png', burger='#0E3B47', mbar='rgba(243,246,245,.96)', ttl='אויר הרים – פתיח בפלטת המיתוג החדש + שמש (בהיר)'),
}

def build(k, t):
    return f'''<!DOCTYPE html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["ttl"]}</title>
<!-- הפונט טלם נטען מקומית לצילום המסך בלבד. אין להעלות את קבצי הפונט. -->
<style>
@font-face{{font-family:Telem;src:url({F}Telem-Regular.otf);font-weight:400}}
@font-face{{font-family:Telem;src:url({F}Telem-Bold.otf);font-weight:700}}
@font-face{{font-family:Telem;src:url({F}Telem-Black.otf);font-weight:900}}
:root{{--bg:{t["bg"]};--ice:#3FC1D6;--head:{t["head"]};--text:{t["text"]};--line:{t["line"]};--sun:#F9BC16;--ink:#0E2A3D}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Telem,sans-serif;background:var(--bg);color:var(--text)}}
.stage{{height:300vh;position:relative}}
.hero{{position:sticky;top:0;height:100svh;min-height:640px;overflow:hidden}}
/* שכבה 1: הצילום. שכבה 2: רקע עם המילה חתוכה ממנו. שכבה 3: הטקסט */
.photo{{position:absolute;inset:0;z-index:0}}
.photo img{{width:100%;height:100%;object-fit:cover;object-position:50% 72%;transform:scale(1.7);transform-origin:50% 100%;will-change:transform}}
.photo::after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,42,61,0) 55%,rgba(14,42,61,.55));opacity:var(--cap,0)}}
.knock{{position:absolute;inset:0;z-index:1;width:100%;height:100%}}
header{{position:absolute;inset:0 0 auto 0;height:108px;display:flex;align-items:center;gap:40px;padding:0 56px;z-index:10}}
header .logo{{height:76px}}
nav{{display:flex;gap:32px}}
nav a{{font-size:19px;font-weight:700;color:var(--text);white-space:nowrap}}
.h-actions{{margin-inline-start:auto}}
.pill{{display:inline-flex;align-items:center;gap:10px;background:var(--sun);color:var(--ink);font-weight:700;border-radius:999px;white-space:nowrap}}
.pill svg{{width:20px;height:20px}}
header .pill{{padding:12px 22px;font-size:16px}}
.burger{{display:none}}
.ui{{position:absolute;inset:0;z-index:3;pointer-events:none}}
.ui *{{pointer-events:auto}}
.eyebrow{{position:absolute;top:196px;right:56px;display:flex;align-items:center;gap:14px;font-size:18px;font-weight:700;white-space:nowrap}}
.eyebrow b{{display:block;width:40px;height:3px;background:var(--sun)}}
.l1{{position:absolute;top:236px;right:56px;font-size:clamp(56px,6.2vw,96px);font-weight:700;line-height:1;color:var(--head);white-space:nowrap}}
.rule{{position:absolute;right:56px;left:56px;top:676px;height:1px;background:var(--line)}}
.bottom{{position:absolute;right:56px;left:56px;top:704px;display:flex;justify-content:space-between;align-items:center;gap:30px}}
.sub{{font-size:26px;font-weight:700}}
.ctas{{display:flex;align-items:center;gap:26px}}
.ctas .pill{{padding:17px 28px;font-size:19px}}
.link{{font-size:19px;font-weight:700;color:var(--text);border-bottom:2px solid var(--sun);padding-bottom:3px;white-space:nowrap}}
.cap{{position:absolute;z-index:4;right:56px;left:56px;bottom:56px;color:#fff;opacity:0}}
.cap h2{{font-size:64px;font-weight:900;line-height:1;max-width:820px;text-wrap:pretty}}
.cap p{{margin-top:14px;font-size:20px;font-weight:700}}
.mbar{{display:none}}
@media (max-width:960px){{nav,header .pill{{display:none}}.burger{{display:block;margin-inline-start:auto;width:28px}}.burger span{{display:block;height:2.5px;background:{t["burger"]};border-radius:2px;margin:6px 0}}
  .bottom{{flex-direction:column;align-items:flex-start}}}}
@media (max-width:600px){{
  header{{height:68px;padding:0 18px}}header .logo{{height:52px}}
  .eyebrow{{top:96px;right:18px;font-size:14px;gap:10px}}.eyebrow b{{width:24px}}
  .l1{{top:126px;right:18px;font-size:16vw}}
  .rule{{display:none}}
  .bottom{{right:18px;left:18px;top:300px;bottom:auto;gap:16px;align-items:stretch}}
  .sub{{font-size:19px}}
  .ctas{{flex-direction:column;align-items:stretch;gap:14px}}.ctas .pill{{justify-content:center;padding:16px;font-size:18px}}.link{{align-self:center}}
  .cap{{right:18px;left:18px;bottom:96px}}.cap h2{{font-size:36px}}.cap p{{font-size:16px}}
  .hero{{height:calc(100svh - 70px)}}
  .mbar{{display:flex;position:fixed;inset:auto 0 0 0;z-index:20;gap:10px;padding:10px 14px;background:{t["mbar"]};border-top:1px solid var(--line)}}
  .mbar a{{flex:1;display:flex;align-items:center;justify-content:center;height:50px;border-radius:999px;font-weight:700;font-size:16px}}
  .mbar .w{{background:var(--sun);color:var(--ink)}}.mbar .t{{flex:0 0 120px;border:1.5px solid var(--text);color:var(--text)}}
}}
</style></head>
<body>
<div class="stage">
<section class="hero">
  <div class="photo"><img src="assets/hero-street-golden.jpg" alt="קווי צנרת מיזוג פרושים לאורך רחוב בשכונה חדשה"></div>
  <svg class="knock" aria-hidden="true"><defs><mask id="m" maskUnits="userSpaceOnUse"><rect id="mr" fill="#fff"/><g id="tg"><rect id="win" fill="#000" width="0" height="0" rx="22"/><text id="tw" fill="#000" font-family="Telem" font-weight="900" text-anchor="middle">לפרויקטים</text></g></mask></defs><rect id="bgr" fill="{t["bg"]}" mask="url(#m)"/></svg>
  <header>
    <img class="logo" src="{t["logo"]}" alt="אויר הרים – מיזוג אויר">
    <nav><a>פרויקטים</a><a>שירותים</a><a>וילות ובתים גדולים</a><a>אודות</a><a>צור קשר</a></nav>
    <div class="h-actions"><a class="pill">{WA}שליחת הודעה בוואטסאפ</a></div>
    <div class="burger"><span></span><span></span><span></span></div>
  </header>
  <div class="ui">
    <p class="eyebrow"><b></b>ליזמים ולקבלני ביצוע</p>
    <h1><span class="l1">מיזוג אויר</span><span style="position:absolute;clip:rect(0 0 0 0)"> לפרויקטים</span></h1>
    <div class="rule"></div>
    <div class="bottom"><p class="sub">הכנות צנרת בשלב השלד, והתקנה בגמר.</p>
      <div class="ctas"><a class="pill">{WA}שליחת הודעה בוואטסאפ</a><a class="link">לפרויקטים שלנו ←</a></div></div>
  </div>
  <div class="cap"><h2>אנחנו נכנסים לפרויקט לפני שיש קירות</h2><p>הכנות צנרת · התקנה · מסירה</p></div>
</section>
</div>
<section style="height:60vh;background:var(--bg)"></section>
<div class="mbar"><a class="w">שליחת הודעה בוואטסאפ</a><a class="t">חיוג</a></div>
<script>
const hero=document.querySelector('.hero'),svg=document.querySelector('.knock'),tw=document.getElementById('tw'),tg=document.getElementById('tg'),
 ui=document.querySelector('.ui'),cap=document.querySelector('.cap'),img=document.querySelector('.photo img'),ph=document.querySelector('.photo'),st=document.querySelector('.stage');
const rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
let O={{x:0,y:0}};
function layout(){{
  const W=hero.clientWidth,H=hero.clientHeight,mob=W<=600,pad=mob?18:56;
  for(const id of ['mr','bgr']){{const r=document.getElementById(id);r.setAttribute('width',W);r.setAttribute('height',H);}}
  // המילה ממלאת את הרוחב בדיוק
  tw.setAttribute('font-size',100);tw.setAttribute('x',W/2);
  const w100=tw.getComputedTextLength(),fs=100*(W-2*pad)/w100;tw.setAttribute('font-size',fs);
  const top=mob?(126+W*.16*1.05):(236+Math.min(Math.max(56,W*.062),96)+14), base=top+fs*.74;
  tw.setAttribute('y',base);
  // נקודת הפתיחה: המקום הכי "עבה" בתוך אות, כדי שהזום ייפתח לתוך הצילום
  const c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d');
  x.direction='rtl';x.font=`900 ${{fs}}px Telem`;x.textAlign='center';x.fillText('לפרויקטים',W/2,base);
  const d=x.getImageData(0,0,W,H).data,inside=(px,py)=>px>=0&&py>=0&&px<W&&py<H&&d[(Math.round(py)*W+Math.round(px))*4+3]>128;
  let best=0;for(let py=top;py<base;py+=4)for(let px=pad;px<W-pad;px+=4){{if(!inside(px,py))continue;let r=1;
    while(r<200&&inside(px+r,py)&&inside(px-r,py)&&inside(px,py+r)&&inside(px,py-r)&&inside(px+r*.7,py+r*.7)&&inside(px-r*.7,py-r*.7))r++;
    const score=r-Math.abs(px-W/2)*.002;if(score>best){{best=score;O={{x:px,y:py}};}}}}
  const win=document.getElementById('win');
  if(mob){{const b=document.querySelector('.bottom');b.style.top=(base+26)+'px';const y=base+26+b.offsetHeight+22;
    win.setAttribute('x',pad);win.setAttribute('y',y);win.setAttribute('width',W-2*pad);win.setAttribute('height',Math.max(0,H-y-pad));
    O={{x:W/2,y:y+(H-y-pad)/2}};}}
  else{{win.setAttribute('width',0);win.setAttribute('height',0);}}
  f();
}}
function f(){{
  const r=st.getBoundingClientRect(),h=innerHeight;let p=Math.min(1,Math.max(0,-r.top/(st.offsetHeight-h)));if(rm)p=p>.5?1:0;
  const z=Math.min(1,p/.8),e=z*z*z, s=1+e*14;
  tg.setAttribute('transform',`translate(${{O.x}} ${{O.y}}) scale(${{s}}) translate(${{-O.x}} ${{-O.y}})`);
  document.getElementById('bgr').style.opacity=Math.max(0,Math.min(1,1-(z-.35)/.4));
  ui.style.opacity=Math.max(0,1-p*4);ui.style.translate=`0 ${{-p*80}}px`;
  img.style.transform=`scale(${{1.7-e*.7}})`;
  const c=Math.max(0,(p-.72)/.28);cap.style.opacity=c;cap.style.translate=`0 ${{(1-c)*24}}px`;ph.style.setProperty('--cap',c);
}}
addEventListener('scroll',f,{{passive:true}});addEventListener('resize',layout);document.fonts.ready.then(layout);
</script>
</body></html>'''

for k, t in THEMES.items():
    open(OUT + f'hero-D{k}.html', 'w').write(build(k, t))
print('ok')
