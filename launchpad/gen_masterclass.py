exec(open('gen_acc_pages.py').read().split('# ---------- Call survey')[0])
MC_CSS='''<style>
#pmr-ac .mcv{max-width:900px;margin:30px auto 0;padding:10px;border-radius:20px}
#pmr-ac .mcv .vw{position:relative;padding-top:56.25%;border-radius:12px;overflow:hidden;background:#06101f}
#pmr-ac .mcv iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
#pmr-ac .mcmeta{display:flex;flex-wrap:wrap;justify-content:center;gap:10px 26px;margin-top:18px;color:var(--mut);font-size:14px;font-weight:600}
#pmr-ac .mcmeta b{color:var(--hi)}
#pmr-ac .learn{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:30px}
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
@media (max-width:900px){#pmr-ac .learn,#pmr-ac .next{grid-template-columns:1fr}}
@media (max-width:640px){#pmr-ac .fit{grid-template-columns:1fr}}
</style>'''
vid=lambda v,t,a,b:f'<div class="card vid"><div class="vw"><iframe src="https://player.vimeo.com/video/{v}?dnt=1" loading="lazy" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen title="{t} testimonial"></iframe></div><div class="cap">{t}, {a}<span>{b}</span></div></div>'
body=MC_CSS+'''<section class="hero"><div class="wrap">
<div class="brand">PROJECT MANAGEMENT REVOLUTION</div>
<p class="eyebrow">Free masterclass</p>
<h1>Project management, <span class="hl">explained simply</span></h1>
<p class="lede">New to project management, or just curious what the job is really like? In this free masterclass, Nick Stekovic breaks down the career, what the job expects of you and what a normal day as a project manager looks like.</p>
<div class="card mcv"><div class="vw"><iframe src="https://player.vimeo.com/video/1115441484?badge=0&amp;autopause=0&amp;dnt=1" allow="autoplay; fullscreen; picture-in-picture; clipboard-write" allowfullscreen title="PM Masterclass with Nick Stekovic"></iframe></div></div>
<div class="mcmeta"><span><b>Free</b>, no sign-up</span><span><b>About 1 hr 48 min</b>, watch at your own pace</span><span><b>No experience</b> needed</span></div>
<div class="cta" style="margin-top:28px"><a class="btn" href="https://projectmanagementrevolution.com/pmlaunchpad">Join the PM Launchpad<small>Learn the fundamentals step by step</small></a></div>
</div></section>
<section><div class="wrap">
<div class="center"><p class="eyebrow">Inside the masterclass</p><h2>What you'll walk away with</h2></div>
<div class="learn">
<div class="card"><div class="n">1</div><h3>The career, broken down</h3><p>What a project manager actually is, where the role sits in a company and why every industry needs one.</p></div>
<div class="card"><div class="n">2</div><h3>What the job expects</h3><p>What companies expect a project manager to handle, so you know exactly what you're aiming for.</p></div>
<div class="card"><div class="n">3</div><h3>A normal day on the job</h3><p>What your day-to-day really looks like once you're in the role, beyond the textbook version.</p></div>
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
<section><div class="wrap narrow">
<div class="center" style="margin-bottom:28px"><p class="eyebrow">FAQ</p><h2>Questions people ask first</h2></div>
<details class="card"><summary>Do I need any experience to watch this?</summary><div class="a"><p>No. The masterclass is made for people who are new to project management or just getting to know it.</p></div></details>
<details class="card"><summary>Is it really free?</summary><div class="a"><p>Yes. Press play above, there's nothing to sign up for.</p></div></details>
<details class="card"><summary>Do I need a certificate or degree to become a project manager?</summary><div class="a"><p>No. Hiring managers want to know you can actually run a project. A certificate is a piece of paper on the wall; it doesn't show them that. Practice, a resume that shows it and solid interview answers do.</p></div></details>
<details class="card"><summary>I don't have a technical background. Can I still do this?</summary><div class="a"><p>Yes. Nick's students have come from events, admin, IT, engineering and business analysis. If you already keep things organized and moving at work, you're closer than you think.</p></div></details>
<details class="card"><summary>What should I do after watching?</summary><div class="a"><p>If you want to learn the fundamentals properly, start with the <a href="https://projectmanagementrevolution.com/pmlaunchpad" style="color:var(--blue)">PM Launchpad</a>. If you're already sure and want to be coached until you land a role, look at the <a href="https://projectmanagementrevolution.com/pmaccelerator" style="color:var(--blue)">PM Accelerator</a>.</p></div></details>
</div></section>
'''
out=page(body,'<script>document.title="Free PM Masterclass | Project Management Revolution";</script>')
open('masterclass.html','w').write(out)
print(len(out))
