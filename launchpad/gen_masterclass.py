exec(open('gen_acc_pages.py').read().split('# ---------- Call survey')[0])
MC_CSS='''<style>
#pmr-ac .mcv{max-width:900px;margin:30px auto 0;padding:10px;border-radius:20px}
#pmr-ac .mcv .vw{position:relative;padding-top:56.25%;border-radius:12px;overflow:hidden;background:#06101f}
#pmr-ac .mcv iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
#pmr-ac .mcmeta{display:flex;flex-wrap:wrap;justify-content:center;gap:10px 26px;margin-top:18px;color:var(--mut);font-size:14px;font-weight:600}
#pmr-ac .mcmeta b{color:var(--hi)}
#pmr-ac .learn{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:30px}
#pmr-ac .learn>*{min-width:0}
#pmr-ac .learn .card{padding:24px}
#pmr-ac .learn h3{font-size:18px;margin:12px 0 8px}
#pmr-ac .learn p{margin:0;color:var(--txt);font-size:15px}
#pmr-ac .fit{display:grid;grid-template-columns:repeat(2,1fr);gap:14px;max-width:900px;margin:30px auto 0}
#pmr-ac .fit>*{min-width:0}
#pmr-ac .fit .card{padding:18px 20px 18px 54px;position:relative;color:var(--hi);font-weight:600;font-size:15.5px}
#pmr-ac .fit .card::before{content:"";position:absolute;left:18px;top:18px;width:22px;height:22px;border-radius:7px;background:rgba(56,163,255,.18) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%2338a3ff' stroke-width='3.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12.5l4.5 4.5L19 7.5'/%3E%3C/svg%3E") center/14px no-repeat}
#pmr-ac .next{display:grid;grid-template-columns:1.25fr 1fr;gap:20px;margin-top:30px;align-items:stretch}
#pmr-ac .next>*{min-width:0}
#pmr-ac .next .card{padding:28px}
#pmr-ac .next .lp{border-color:rgba(56,163,255,.6);background:linear-gradient(180deg,rgba(28,70,140,.55),rgba(15,34,68,.85))}
#pmr-ac .next .tag{display:inline-block;font-size:11.5px;font-weight:800;letter-spacing:.16em;text-transform:uppercase;color:#fff;border:1.5px solid var(--blue);border-radius:999px;padding:5px 11px;margin-bottom:12px}
#pmr-ac .next h3{font-size:22px;margin:0 0 8px}
#pmr-ac .next p{color:var(--txt);font-size:15px;margin:0 0 6px}
#pmr-ac .next .inc{margin:12px 0 20px}
#pmr-ac .next .btn{width:100%}
#pmr-ac .next .ghost{background:transparent;border:1.5px solid var(--line);box-shadow:none;color:var(--hi) !important}
#pmr-ac .optin{display:grid;grid-template-columns:1fr 1fr;gap:28px;align-items:center;padding:32px}
#pmr-ac .optin>*{min-width:0}
#pmr-ac .optin h2{margin:0 0 10px}
#pmr-ac .optin p{color:var(--txt);font-size:15.5px;margin:0 0 8px}
#pmr-ac .optin .small{color:var(--mut);font-size:13px;margin-top:12px}
#pmr-ac .optin .fbox{background:#fff;border-radius:14px;overflow:hidden;min-height:250px}
#pmr-ac .optin .fbox iframe{width:100%;height:250px;border:none;display:block}
@media (max-width:900px){#pmr-ac .optin{grid-template-columns:1fr;padding:24px 18px}}
@media (max-width:900px){#pmr-ac .learn{grid-template-columns:repeat(2,1fr)}#pmr-ac .next{grid-template-columns:1fr}}@media (max-width:640px){#pmr-ac .learn{grid-template-columns:1fr}}
@media (max-width:640px){#pmr-ac .fit{grid-template-columns:1fr}}
#pmr-ac .chaps{max-width:900px;margin:26px auto 0;padding:20px 20px 14px;text-align:left}
#pmr-ac .chaps h3{font-size:13px;font-weight:800;letter-spacing:.16em;text-transform:uppercase;color:var(--blue);margin:0 0 12px}
#pmr-ac .chlist{display:grid;grid-template-columns:repeat(2,1fr);gap:4px 18px}
#pmr-ac .ch{all:unset;box-sizing:border-box;display:flex;gap:12px;align-items:baseline;padding:8px 10px;border-radius:10px;cursor:pointer;color:var(--hi);font-size:14.5px;font-weight:600;line-height:1.35;min-width:0}
#pmr-ac .ch span{flex:none;min-width:52px;color:var(--blue);font-weight:800;font-variant-numeric:tabular-nums}
#pmr-ac .ch:hover,#pmr-ac .ch:focus-visible{background:rgba(56,163,255,.12)}
@media (max-width:640px){#pmr-ac .chlist{grid-template-columns:1fr}}
</style>'''
vid=lambda v,t,a,b:f'<div class="card vid"><div class="vw"><iframe src="https://player.vimeo.com/video/{v}?dnt=1" loading="lazy" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen title="{t} testimonial"></iframe></div><div class="cap">{t}, {a}<span>{b}</span></div></div>'
body=MC_CSS+'''<section class="hero"><div class="wrap">
<div class="brand">PROJECT MANAGEMENT REVOLUTION</div>
<p class="eyebrow">Free masterclass</p>
<h1>Project management, <span class="hl">explained simply</span></h1>
<p class="lede">New to project management, or just curious what the job is really like? In this free masterclass, Nick Stekovic walks you through what the job is, how projects actually run, what a normal day looks like and how people get hired.</p>
<div class="card mcv"><div class="vw"><iframe src="https://player.vimeo.com/video/1115441484?badge=0&amp;autopause=0&amp;dnt=1" allow="autoplay; fullscreen; picture-in-picture; clipboard-write" allowfullscreen title="PM Masterclass with Nick Stekovic"></iframe></div></div>
<div class="mcmeta"><span><b>Free</b>, no sign-up</span><span><b>About 1 hr 48 min</b>, watch at your own pace</span><span><b>No experience</b> needed</span></div>
<div class="card chaps"><h3>Jump to a chapter</h3><div class="chlist"><button type="button" class="ch" data-t="0"><span>0:00</span>Welcome and what this masterclass covers</button><button type="button" class="ch" data-t="313"><span>5:13</span>The usual path vs. what actually gets people hired</button><button type="button" class="ch" data-t="1642"><span>27:22</span>Who's Nick</button><button type="button" class="ch" data-t="1725"><span>28:45</span>What the role asks of you</button><button type="button" class="ch" data-t="1806"><span>30:06</span>What is project management?</button><button type="button" class="ch" data-t="2000"><span>33:20</span>Degrees, certificates and bootcamps: what they miss</button><button type="button" class="ch" data-t="2935"><span>48:55</span>What drives you: income and consulting</button><button type="button" class="ch" data-t="3151"><span>52:31</span>Working with people, personalities and pressure</button><button type="button" class="ch" data-t="3717"><span>1:01:57</span>How projects run: the PM role and responsibilities</button><button type="button" class="ch" data-t="4140"><span>1:09:00</span>Types of organizations you could work in</button><button type="button" class="ch" data-t="4386"><span>1:13:06</span>Waterfall vs Agile</button><button type="button" class="ch" data-t="4740"><span>1:19:00</span>The tools you will use</button><button type="button" class="ch" data-t="4927"><span>1:22:07</span>A day in the life of a project manager</button><button type="button" class="ch" data-t="5670"><span>1:34:30</span>Your resume, applying and interviews</button><button type="button" class="ch" data-t="6034"><span>1:40:34</span>What project managers earn</button><button type="button" class="ch" data-t="6160"><span>1:42:40</span>Where this career can take you, and next steps</button></div></div>
<div class="cta" style="margin-top:28px"><a class="btn" href="https://projectmanagementrevolution.com/pmlaunchpad">Join the PM Launchpad<small>Learn the fundamentals step by step</small></a></div>
</div></section>
<section><div class="wrap">
<div class="center"><p class="eyebrow">Inside the masterclass</p><h2>What you'll walk away with</h2></div>
<div class="learn">
<div class="card"><div class="n">1</div><h3>What the job really is</h3><p>What project management is, what a project manager is responsible for and the kinds of companies you could work in.</p></div>
<div class="card"><div class="n">2</div><h3>How projects actually run</h3><p>Waterfall vs Agile in plain English, and the tools project managers use every day.</p></div>
<div class="card"><div class="n">3</div><h3>A day in the life</h3><p>Nick walks you through a real project manager's day, from the first meeting to the status report.</p></div>
<div class="card"><div class="n">4</div><h3>How people get hired</h3><p>What a strong resume looks like, how interviews work and what project managers earn in their first years.</p></div>
</div>
</div></section>
<section><div class="wrap">
<div class="center"><p class="eyebrow">Who it's for</p><h2>Made for people just getting started</h2></div>
<div class="fit">
<div class="card">You keep hearing about project management and want to know what it really is</div>
<div class="card">You're wondering whether a project manager career could fit you</div>
<div class="card">You've started learning PM and want the real-world picture</div>
<div class="card">You already keep projects moving at work, just without the title</div>
</div>
</div></section>
<section><div class="wrap two">
<div class="shot"><img alt="Nick Stekovic" src="https://assets.cdn.filesafe.space/UMpJWdVhEp0JgOBuE2aw/media/689b1f1a9a2be09d26e20703.gif"></div>
<div>
<p class="eyebrow">Your teacher</p>
<h2>Who's Nick Stekovic?</h2>
<p style="margin-top:16px">For the past 18 years, Nick has worked as a project manager for Fortune 500 companies across banking, pharma, media, automotive and e-commerce. For the last 7 years he has coached people from all kinds of backgrounds into their first project manager roles.</p>
<p>This masterclass is the plain-English version of what he wishes someone had told him on day one.</p>
<div class="stats">
<div class="card stat"><b>18 years</b> as a project manager</div>
<div class="card stat"><b>$500MM+</b> in managed projects</div>
<div class="card stat"><b>500+</b> projects managed</div>
<div class="card stat"><b>700+</b> people managed</div>
<div class="card stat"><b>500+</b> interviews</div>
<div class="card stat"><b>7 years</b> as a PM coach</div>
</div>
</div>
</div></section>
<section><div class="wrap">
<div class="center"><p class="eyebrow">Real people, real results</p><h2>They started exactly where you are</h2><p class="sub">Students who learned project management with Nick and went on to land PM roles.</p></div>
<div class="vids">
'''+vid('513003178','Tom','Former IT Engineer','Now a $100K+ Project Manager')+vid('513111962','Vadim','Former Events Coordinator','Now a Successful Project Manager')+vid('508431369','Alex','Former Exec Assistant/Coordinator','Now $100K+ Project Manager')+vid('888457387','Naveen','Former Business Analyst','Now a $100K+ Project Manager')+'''
</div>
</div></section>
<section><div class="wrap">
<div class="center"><p class="eyebrow">After the masterclass</p><h2>Ready for your next step?</h2></div>
<div class="next">
<div class="card lp"><span class="tag">Start here</span><h3>The PM Launchpad</h3><p>Learn the fundamentals the right way, step by step, at your own pace and with live support from Nick.</p>
<ul class="inc"><li>Nick's roadmap to getting there</li><li>20+ hours of video lessons on PM basics</li><li>Agile, Waterfall and Hybrid templates</li><li>Weekly 1-hour live Q&amp;A with Nick</li><li>24/7 Virtual Nick, an AI trained on almost everything Nick knows about PM</li></ul>
<a class="btn" href="https://projectmanagementrevolution.com/pmlaunchpad">Explore the PM Launchpad</a></div>
<div class="card"><span class="tag">Go all in</span><h3>The PM Accelerator</h3><p>Already sure project management is your path? Get coached step by step until you land the role, with hands-on simulations, a rewritten resume and interview training.</p>
<p style="color:var(--mut);margin-top:12px">Best for people ready to make the switch now.</p>
<a class="btn ghost" style="margin-top:18px" href="https://projectmanagementrevolution.com/pmaccelerator">See the PM Accelerator</a></div>
</div>
</div></section>
<section style="padding-top:0"><div class="wrap">
<div class="card optin"><div><p class="eyebrow" style="text-align:left">Free notes</p><h2>Get the masterclass notes</h2>
<p>All the key points from the masterclass on one page: the five steps of a project, cost, time and scope, Waterfall vs Agile, a real day in the life, what PMs earn and how people get hired.</p>
<p>Leave your name and email and the notes open right away. Nick will also send you a few short emails to help you take your next step.</p>
<p class="small">No spam. Unsubscribe any time.</p></div>
<div class="fbox"><iframe src="https://link.elite360.io/widget/form/MXXp0um8j7hMJJE1USyf" id="inline-MXXp0um8j7hMJJE1USyf" data-layout="{'id':'INLINE'}" data-trigger-type="alwaysShow" data-trigger-value="" data-activation-type="alwaysActivated" data-activation-value="" data-deactivation-type="neverDeactivate" data-deactivation-value="" data-form-name="PMR Masterclass Notes Opt-in" data-height="250" data-layout-iframe-id="inline-MXXp0um8j7hMJJE1USyf" data-form-id="MXXp0um8j7hMJJE1USyf" title="PMR Masterclass Notes Opt-in"></iframe></div>
</div>
</div></section>
<section><div class="wrap narrow">
<div class="center" style="margin-bottom:28px"><p class="eyebrow">FAQ</p><h2>Questions people ask first</h2></div>
<details class="card"><summary>Do I need any experience to watch this?</summary><div class="a"><p>No. The masterclass is made for people who are new to project management or just getting to know it.</p></div></details>
<details class="card"><summary>Is it really free?</summary><div class="a"><p>Yes. Press play above, there's nothing to sign up for. The notes are free too.</p></div></details>
<details class="card"><summary>Do I need a certificate or degree to become a project manager?</summary><div class="a"><p>No. Hiring managers want to know you can actually run a project. A certificate is a piece of paper on the wall; it doesn't show them that. Practice, a resume that shows it and solid interview answers do.</p></div></details>
<details class="card"><summary>I don't have a technical background. Can I still do this?</summary><div class="a"><p>Yes. Nick's students have come from events, admin, IT, engineering and business analysis. If you already keep things organized and moving at work, you're closer than you think.</p></div></details>
<details class="card"><summary>What should I do after watching?</summary><div class="a"><p>If you want to learn the fundamentals properly, start with the <a href="https://projectmanagementrevolution.com/pmlaunchpad" style="color:var(--blue)">PM Launchpad</a>. If you're already sure and want to be coached until you land a role, look at the <a href="https://projectmanagementrevolution.com/pmaccelerator" style="color:var(--blue)">PM Accelerator</a>.</p></div></details>
</div></section>
'''
out=page(body,'''<script>(function(){var f=document.querySelector('#pmr-ac .mcv iframe');if(!f)return;[].forEach.call(document.querySelectorAll('#pmr-ac .ch'),function(b){b.addEventListener('click',function(){var t=+b.getAttribute('data-t');var w=f.contentWindow;w.postMessage(JSON.stringify({method:'setCurrentTime',value:t}),'*');w.postMessage(JSON.stringify({method:'play'}),'*');f.scrollIntoView({behavior:'smooth',block:'center'})})})})();</script>'''+'''<script src="https://link.elite360.io/js/form_embed.js"></script><script>(function(){if(!/[?&]notes=1/.test(location.search))return;var h=document.querySelector('.pmr-host')||document.getElementById('pmr-ac').parentNode;h.style.opacity='0';fetch('https://pmrevolution.pages.dev/launchpad/mc_notes.html',{cache:'no-cache'}).then(function(r){return r.text()}).then(function(t){h.innerHTML=t;var T="Masterclass Notes | Project Management Revolution";document.title=T;setTimeout(function(){document.title=T},1500);setTimeout(function(){document.title=T},4000);window.scrollTo(0,0);h.style.opacity='1'}).catch(function(){h.style.opacity='1'})})();</script>'''+'<script>document.title="Free PM Masterclass | Project Management Revolution";</script>')
open('masterclass.html','w').write(out)
print(len(out))
