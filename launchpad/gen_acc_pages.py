import html
base=open('acc_base_css.html').read()
TAIL_STYLE='<style>html,body{background:#0a1833 !important;overflow-x:hidden}.c-section:has(#pmr-ac){padding:0 !important;margin:0 !important;background:transparent !important}</style>'
FOOT='''<div class="foot"><div class="wrap"><a href="https://projectmanagementrevolution.com/pmr-terms-of-use">Terms Of Service</a> | <a href="https://projectmanagementrevolution.com/pmr-privacy-policy">Privacy Policy</a><br>Copyright 2026, All Rights Reserved<br><br>NOT FACEBOOK&trade;: This site is not a part of the Facebook&trade; website or Facebook Inc. Additionally, this site is NOT endorsed by Facebook&trade; in any way. FACEBOOK&trade; is a trademark of FACEBOOK&trade;, Inc.</div></div>'''
EXTRA='''<style>
#pmr-ac .top{padding:26px 0 0;text-align:center}
#pmr-ac .white{background:#fff;border-radius:18px;padding:8px;box-shadow:0 24px 70px rgba(0,0,0,.45)}
#pmr-ac .steps4{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:28px}
#pmr-ac .steps4>*{min-width:0}
#pmr-ac .info{padding:20px}
#pmr-ac .info .k{font-size:11.5px;font-weight:800;letter-spacing:.16em;color:var(--blue);text-transform:uppercase}
#pmr-ac .info b{display:block;color:var(--hi);font-size:18px;margin:6px 0 4px}
#pmr-ac .info p{margin:0;color:var(--mut);font-size:14px}
#pmr-ac .hw{display:grid;grid-template-columns:repeat(2,1fr);gap:20px;margin-top:30px}
#pmr-ac .hw>*{min-width:0}
#pmr-ac .hwc{padding:8px}
#pmr-ac .hwc .meta{padding:14px 10px 8px}
#pmr-ac .hwc .k{font-size:11.5px;font-weight:800;letter-spacing:.14em;color:var(--blue);text-transform:uppercase;display:flex;justify-content:space-between;gap:10px}
#pmr-ac .hwc .k span{color:var(--mut)}
#pmr-ac .hwc h3{margin:6px 0 6px;font-size:17px}
#pmr-ac .hwc p{margin:0;color:var(--mut);font-size:14.5px}
#pmr-ac .num{display:flex;gap:16px;padding:20px 22px;align-items:flex-start}
#pmr-ac .num .n{flex:none;margin:0}
#pmr-ac .num h3{font-size:17px;margin:0 0 4px}
#pmr-ac .num p{margin:0;color:var(--mut);font-size:15px}
#pmr-ac .vslv{max-width:860px;margin:26px auto 0;padding:10px;border-radius:20px}
#pmr-ac .vslv .slot{border-radius:12px;overflow:hidden;background:#06101f}
#pmr-ac .cogrid{text-align:left;display:grid;grid-template-columns:1fr 460px;gap:44px;align-items:start;margin-top:10px}
#pmr-ac .cogrid>*{min-width:0}
#pmr-ac .cogrid{grid-template-areas:'intro form' 'det form'}#pmr-ac .co-intro{grid-area:intro}#pmr-ac .co-det{grid-area:det}#pmr-ac .co-form{grid-area:form;position:sticky;top:20px}
#pmr-ac .inc{list-style:none;padding:0;margin:18px 0 24px}
#pmr-ac .inc li{padding:8px 0 8px 32px;position:relative;color:var(--hi);font-size:15.5px;font-weight:600}
#pmr-ac .inc li::before{content:"";position:absolute;left:0;top:11px;width:20px;height:20px;border-radius:6px;background:rgba(56,163,255,.18) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%2338a3ff' stroke-width='3.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12.5l4.5 4.5L19 7.5'/%3E%3C/svg%3E") center/14px no-repeat}
#pmr-ac .coform{background:#fff;border-radius:18px;padding:8px 4px;box-shadow:0 24px 70px rgba(0,0,0,.45);min-height:560px}
#pmr-ac .secure{text-align:center;color:var(--mut);font-size:13px;margin-top:12px}
#pmr-ac .coach{display:flex;gap:14px;align-items:center;padding:14px 16px}
#pmr-ac .coach img{width:56px;height:56px;border-radius:50%;object-fit:cover;object-position:top;flex:none;border:2px solid var(--line)}
#pmr-ac .coach p{margin:0;font-size:14px;color:var(--mut)}
#pmr-ac .coach b{display:block;color:var(--hi);font-size:15px}
#pmr-ac .feats{display:grid;grid-template-columns:repeat(2,1fr);gap:16px;margin-top:28px}
#pmr-ac .feats>*{min-width:0}
#pmr-ac .feats .card{padding:22px}
#pmr-ac .feats h3{font-size:17px;margin:0 0 8px}
#pmr-ac .feats p,#pmr-ac .feats li{color:var(--txt);font-size:14.5px}
#pmr-ac .feats ul{margin:0;padding-left:18px}
#pmr-ac .tq{padding:22px}
#pmr-ac .tq .who{display:flex;gap:12px;align-items:center;margin-bottom:12px}
#pmr-ac .tq .who img,#pmr-ac .tq .who .ini{width:48px;height:48px;border-radius:50%;object-fit:cover;border:2px solid var(--line);flex:none}
#pmr-ac .tq .who .ini{display:grid;place-items:center;background:rgba(56,163,255,.18);color:var(--hi);font-weight:900}
#pmr-ac .tq b{color:var(--hi)}
#pmr-ac .tq p{margin:0;color:var(--txt);font-size:15px}
#pmr-ac .mods details{margin-bottom:10px}
#pmr-ac .mods .a p{margin:0 0 10px}
#pmr-ac .mods .a b{color:var(--hi)}
#pmr-ac .guar{max-width:820px;margin:0 auto;padding:34px 30px;background:linear-gradient(180deg,rgba(28,70,140,.55),rgba(15,34,68,.8))}
#pmr-ac .guar p{color:var(--hi)}
@media (max-width:900px){#pmr-ac .steps4{grid-template-columns:repeat(2,1fr)}#pmr-ac .cogrid{grid-template-columns:1fr;gap:26px;grid-template-areas:'intro' 'form' 'det'}#pmr-ac .co-form{position:static}#pmr-ac .coform{max-width:520px;width:100%;margin:0 auto}}
@media (max-width:640px){#pmr-ac .steps4,#pmr-ac .hw,#pmr-ac .feats{grid-template-columns:1fr}#pmr-ac .foot{padding-bottom:40px}}
</style>'''
def page(body,tail=''):
    return base+EXTRA+body+FOOT+'</div>'+TAIL_STYLE+tail

# ---------- Call survey ----------
survey=page('''<section class="top"><div class="wrap narrow center">
<div class="brand">PROJECT MANAGEMENT REVOLUTION</div>
<p class="eyebrow">One last step</p>
<h1>Pick a date and fill out the survey to see if you qualify</h1>
<p class="lede">Choose a time that works for you for your 1-on-1 call with Nick, then answer a few quick questions.</p>
</div></section>
<section style="padding-top:30px"><div class="wrap" style="max-width:900px">
<div class="white"><iframe src="https://link.elite360.io/widget/booking/B1JlzPCVLDOo8KPicKNS" style="width:100%;border:none;overflow:hidden;min-height:760px;display:block" scrolling="no" id="B1JlzPCVLDOo8KPicKNS_pmr"></iframe></div>
<p class="center" style="color:var(--mut);font-size:14px;margin-top:16px">Every call is 1-on-1 with Nick personally, so spots are limited.</p>
</div></section>''','<script src="https://link.elite360.io/js/form_embed.js" type="text/javascript"></script>')
open('acc_survey.html','w').write(survey)

# ---------- Booked / thank you ----------
hw=[('1238954018','Watch first','01:02','After you\'re hired','What happens once I get hired?','What your first weeks as a project manager actually look like, and how you\'re set up to deliver from day one.'),
('1238953971','Watch second','00:55','The experience','What working together looks like week to week','The weekly rhythm of the program: the sessions, the support, and what you work on between calls.'),
('1238953904','Watch third','01:16','The investment','What does it cost, and can I pay over time?','How the investment works and the payment options available, so there are no surprises on the call.'),
('1238953791','Watch fourth','01:20','The method','How the PM simulation model actually works','How you run real-world projects in a simulated environment and build the experience hiring managers look for.'),
('1238953793','Watch fifth','01:12','Your background','Can I land a PM job with no experience, degree or certificate?','Why your past career matters less than you think, and how people from any field move into project management.'),
('1238953886','Watch sixth','01:02','Your time','I work full-time and have a family. How much time does this take?','The real weekly time commitment, and how the program fits around a full-time job and family life.'),
('1238953792','Watch seventh','01:31','The timeline','How fast can I realistically get hired? Is there a guarantee?','Realistic timelines for landing your first PM role, and a straight answer on what is and isn\'t guaranteed.'),
('1238953790','Watch eighth','01:10','The results','Do you have results for people like me?','Real stories from professionals with backgrounds like yours who made the switch into project management.')]
cards=''.join('<div class="card hwc"><div class="vw"><iframe src="https://player.vimeo.com/video/%s?dnt=1" loading="lazy" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen title="%s"></iframe></div><div class="meta"><div class="k">%s<span>%s</span></div><h3>%s</h3><p>%s</p></div></div>'%(v,html.escape(t,quote=True),w+' &middot; '+html.escape(k),d,html.escape(t),html.escape(p)) for v,w,d,k,t,p in hw)
faq=[('Is this a sales call?',"It's a working call first. Nick comes prepared with specific input for your situation regardless of whether you join the program. If it's a fit, the program is explained and you'll have everything you need to decide. Zero pressure."),
('I have a demanding schedule. How much time does this actually take?','The program is built around people with full-time careers. Watch the "Your time" video above for the real weekly time commitment.'),
('Do I need prior experience in project management to join this program?',"This program was structured in a way that individuals from any profession can join, follow Nick's teachings, and upon completion be in a position to apply for a job as a project manager, and get hired."),
('I am not a tech person. Is this the right program for me?',"You don't have to be a tech person to become a project manager. Project managers focus on managing the project's time, financials, and people. In order to manage all of those, they require information to be given to them, where they organize it, prepare it, and make sure everything is on track and going the right way. This is why anyone can become a project manager without a degree or a diploma, and learn everything from a program such as this one."),
('How much does the program cost?',"Pricing is covered on the call. There's nothing to buy before you speak to Nick. Investment varies depending on the level of support that makes sense for your situation.")]
faqh=''.join('<details class="card"><summary>%s</summary><div class="a"><p>%s</p></div></details>'%(html.escape(q),html.escape(a)) for q,a in faq)
booked=page('''<section class="hero"><div class="wrap">
<div class="brand">PROJECT MANAGEMENT REVOLUTION</div>
<p class="eyebrow">You're booked</p>
<h1>Nick will see you soon</h1>
<p class="lede">A calendar invite with your call link is on its way to your inbox. In the meantime, do the homework below. It'll make your 60 minutes count for a lot more.</p>
<div class="vslv card"><div class="slot" id="pmr-bvsl"></div></div>
</div></section>
<section style="padding-top:10px"><div class="wrap"><div class="steps4">
<div class="card info"><div class="k">Duration</div><b>60 minutes</b><p>No fluff. No filler.</p></div>
<div class="card info"><div class="k">Format</div><b>Video call</b><p>Link in your confirmation email</p></div>
<div class="card info"><div class="k">Prepare</div><b>Quiet space</b><p>No interruptions. Camera on. Wifi ready.</p></div>
<div class="card info"><div class="k">Who you'll speak with</div><b>Nick, personally</b><p>Not a sales rep or assistant</p></div>
</div></div></section>
<section><div class="wrap">
<div class="center"><p class="eyebrow">Your homework</p><h2>Watch before we speak</h2></div>
<div class="hw">'''+cards+'''</div>
</div></section>
<section><div class="wrap" style="max-width:900px">
<div class="center"><p class="eyebrow">Your 60 minutes</p><h2>What actually happens on the call</h2></div>
<div class="grid2">
<div class="card num"><div class="n">1</div><div><h3>Nick reviews your application</h3><p>Your call will begin with a review of your background and career goals.</p></div></div>
<div class="card num"><div class="n">2</div><div><h3>Evaluate if PM is the right fit</h3><p>We'll evaluate whether project management is the right fit for your situation.</p></div></div>
<div class="card num"><div class="n">3</div><div><h3>A clear path, process, and working together</h3><p>We'll explain the path, the process, and what working together would involve.</p></div></div>
<div class="card num"><div class="n">4</div><div><h3>If it's a fit, map out next steps</h3><p>If there's mutual fit, we'll map out the next step and answer your questions.</p></div></div>
</div></div></section>
<section><div class="wrap narrow">
<div class="center" style="margin-bottom:28px"><p class="eyebrow">Quick answers</p><h2>Things people usually wonder before the call</h2></div>
'''+faqh+'''
</div></section>''','''<script>
(function(){var s=document.getElementById('pmr-bvsl');if(!s)return;var ID='vidalytics_embed_gQRG2w9qlERP2y7g';if(document.getElementById(ID))return;var d=document.createElement('div');d.id=ID;d.style.cssText='width:100%;position:relative;padding-top:56.25%;';s.appendChild(d);
(function (v, i, d, a, l, y, t, c, s) {
y='_'+d.toLowerCase();c=d+'L';if(!v[d]){v[d]={};}if(!v[c]){v[c]={};}if(!v[y]){v[y]={};}var vl='Loader',vli=v[y][vl],vsl=v[c][vl + 'Script'],vlf=v[c][vl + 'Loaded'],ve='Embed';
if (!vsl){vsl=function(u,cb){
if(t){cb();return;}s=i.createElement("script");s.type="text/javascript";s.async=1;s.src=u;
if(s.readyState){s.onreadystatechange=function(){if(s.readyState==="loaded"||s.readyState=="complete"){s.onreadystatechange=null;vlf=1;cb();}};}else{s.onload=function(){vlf=1;cb();};}
i.getElementsByTagName("head")[0].appendChild(s);
};}
vsl(l+'loader.min.js',function(){if(!vli){var vlc=v[c][vl];vli=new vlc();}vli.loadScript(l+'player.min.js',function(){var vec=v[d][ve];t=new vec();t.run(a);});});
})(window, document, 'Vidalytics', ID, 'https://quick.vidalytics.com/embeds/ILvjzM2q/gQRG2w9qlERP2y7g/');
})();
</script>''')
open('acc_booked.html','w').write(booked)
print(len(survey),len(booked))
