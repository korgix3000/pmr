exec(open('gen_acc_pages.py').read().split('# ---------- Call survey')[0])
CSS='''<style>
#pmr-ac .notes{max-width:820px;margin:0 auto}
#pmr-ac .note-sec{padding:26px 28px;margin-top:18px}
#pmr-ac .note-sec h2{font-size:22px;margin:0 0 4px}
#pmr-ac .note-sec .k{font-size:12px;font-weight:800;letter-spacing:.16em;text-transform:uppercase;color:var(--blue);margin:0 0 6px}
#pmr-ac .note-sec p,#pmr-ac .note-sec li{color:var(--txt);font-size:15.5px}
#pmr-ac .note-sec ul{margin:10px 0 0;padding-left:20px}
#pmr-ac .note-sec li{margin:6px 0}
#pmr-ac .note-sec b{color:var(--hi)}
#pmr-ac .pull{border-left:3px solid var(--blue);padding:4px 0 4px 16px;margin:14px 0 0;color:var(--hi);font-style:italic}
#pmr-ac .tbl{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:12px}
#pmr-ac .tbl>div{background:rgba(56,163,255,.08);border:1px solid var(--line);border-radius:12px;padding:12px 14px;min-width:0}
#pmr-ac .tbl b{display:block;margin-bottom:4px}
#pmr-ac .tbl span{color:var(--mut);font-size:14px}
#pmr-ac .day{list-style:none;padding:0 !important}
#pmr-ac .day li{display:flex;gap:14px}
#pmr-ac .day li span{flex:none;min-width:70px;color:var(--blue);font-weight:800}
@media (max-width:640px){#pmr-ac .tbl{grid-template-columns:1fr}#pmr-ac .note-sec{padding:22px 18px}}
@media print{#pmr-ac{background:#fff !important}#pmr-ac .card{box-shadow:none}}
</style>'''
def sec(k,h,body): return f'<div class="card note-sec"><p class="k">{k}</p><h2>{h}</h2>{body}</div>\n'
body=CSS+'''<section class="hero" style="padding-bottom:10px"><div class="wrap narrow center">
<div class="brand">PROJECT MANAGEMENT REVOLUTION</div>
<p class="eyebrow">Your masterclass notes</p>
<h1>Project management, <span class="hl">explained simply</span></h1>
<p class="lede">The key points from Nick Stekovic's free masterclass, in one place. Keep this page handy while you learn.</p>
</div></section>
<section style="padding-top:20px"><div class="wrap notes">
'''
body+=sec('1. The basics','What project management is','''<p>A project is work with a clear start and a definite end, like building a condo or creating a training program. Project management is the process of taking it from idea to done, in five steps:</p>
<ul><li><b>Initiate:</b> agree on what you want to achieve and why.</li><li><b>Plan:</b> break the work into pieces with your team and subject matter experts.</li><li><b>Execute:</b> bring people together and get the work going.</li><li><b>Monitor and control:</b> check that everyone delivers on time, on budget and to plan.</li><li><b>Close:</b> confirm you hit the goals you set at the start.</li></ul>
<p style="margin-top:12px">Nick's example is building a car: you can't build it until someone has broken it into all its parts, planned who does what and put the people in the room.</p>
<p class="pull">Every project answers four questions: what do we want to achieve, how will we do it, how long will it take and what will it cost.</p>''')
body+=sec('2. The triangle','Cost, time and scope','''<p>Almost everything a project manager does comes back to three things:</p>
<div class="tbl"><div><b>Cost</b><span>How much is this costing right now, and are we on budget?</span></div><div><b>Time</b><span>Are we on schedule, and when will it be done?</span></div><div><b>Scope</b><span>What work are we actually doing, and what's out?</span></div></div>
<p style="margin-top:12px">And project management exists in nearly every industry: IT, pharma, construction, media, healthcare, finance, marketing, engineering, utilities, manufacturing, retail, government and sports.</p>''')
body+=sec('3. Is it for you?','What the role asks of you','''<ul><li><b>Working with people.</b> Most of the job is communication and building relationships, from team members to senior executives.</li><li><b>Handling pressure.</b> Priorities shift, deadlines get tight and plans change mid-project. You make the call.</li><li><b>Resolving conflict.</b> People bring you problems and disagreements, and you help them get unstuck.</li><li><b>Always learning.</b> The work keeps changing, so the best project managers keep growing.</li></ul>
<p style="margin-top:12px"><b>Skills you can bring from your current job:</b> leadership, communication, problem solving, managing time, managing risk and managing money.</p>''')
body+=sec('4. Running a project',"The project manager's toolkit",'''<ul><li><b>RACI chart:</b> shows who is Responsible, Accountable, Consulted and Informed for each piece of work, so nobody is confused about their role.</li><li><b>Stakeholder, communication and risk plans:</b> tell everyone how to communicate and who owns what.</li><li><b>Status report:</b> scope, schedule, resources and risks at the top, then accomplishments and next steps for each workstream.</li><li><b>Meeting notes and estimation sheets:</b> keep track of decisions, and collect hours from everyone to build the budget.</li></ul>''')
body+=sec('5. Where you will work','Three types of organizations','''<div class="tbl"><div><b>Functional</b><span>Manufacturing or service companies. The PM has the least authority, more of a coordinator role.</span></div><div><b>Projectized</b><span>IT or construction companies. The PM has the most authority.</span></div><div><b>Matrix</b><span>People report to their own manager and to you. Weak, balanced or strong, depending on your say.</span></div></div>
<p style="margin-top:12px">Many companies also have a <b>project management office (PMO)</b>, the team that supports project managers with templates, policies, guidance and training.</p>''')
body+=sec('6. Two ways to run a project','Waterfall vs Agile','''<div class="tbl" style="grid-template-columns:repeat(2,1fr)"><div><b>Waterfall</b><span>Step by step, in order: initiate, plan, execute, monitor and close. Strong at keeping time, cost and scope under control. Customers usually see the result at the end.</span></div><div><b>Agile</b><span>Short cycles called sprints, 1 to 4 weeks long. The team picks features from a backlog, builds them, shows the customer in a sprint review and improves in a retrospective. Focused on delivering the best product.</span></div></div>
<p style="margin-top:12px"><b>The tools:</b> Microsoft Project for Waterfall projects and Jira for Agile, which Nick says covers about 99% of the work. Some companies use alternatives like Smartsheet.</p>''')
body+=sec('7. A day in the life','What a normal day looks like','''<ul class="day"><li><span>8:30 am</span>Check your calendar, daily tasks and any status reports due.</li><li><span>10 am</span>Put out fires: help people who are stuck.</li><li><span>11 am</span>Connect with your team, on a call or in person.</li><li><span>12 pm</span>Lunch, sometimes a working lunch when priorities shift.</li><li><span>Afternoon</span>Documents, internal meetings, executive status meetings, plus blocks of time for planning and monitoring.</li><li><span>5 to 6 pm</span>Head home. A normal day is about 8:30 to 5, a busy one runs later.</li></ul>
<p class="pull">Nick keeps a one-page daily organizer with key dates, reminders, today's actions, important links and financials, and reviews it every morning.</p>''')
body+=sec('8. Getting hired','Your resume, applying and interviews','''<ul><li><b>Resume:</b> a catchy summary at the top, a keywords section so automated screening systems (ATS) pick you up, experience written as results and the tools you know.</li><li><b>Applying:</b> job boards like Indeed, LinkedIn, ZipRecruiter, Monster and CareerBuilder, local recruiters and company websites.</li><li><b>Before the interview:</b> research the company, look up your interviewers on LinkedIn and talk to people who work there.</li><li><b>The interview itself:</b> first impression, small talk, listening, speaking and the close.</li></ul>
<p class="pull">A strong close sounds like: "Thank you for this opportunity. Based on what I've shared today, I believe I'm the ideal candidate for this role, and I'm looking forward to the next steps."</p>''')
body+=sec('9. The money','What project managers earn','''<p>From what Nick has seen over 18 years:</p>
<div class="tbl"><div><b>Years 1 and 2</b><span>About $75K to $90K, and around $65K at the low end.</span></div><div><b>After that</b><span>$150K to $200K as you grow.</span></div><div><b>As a consultant</b><span>More again, especially if you set up your own company.</span></div></div>
<p style="margin-top:12px;color:var(--mut);font-size:14px">Results depend on performance, industry, location, the economy and you.</p>''')
body+=sec('10. The big lesson','Why a certificate alone is not enough','''<p>Courses and certificates teach the theory: ideal scenarios and multiple choice exams. The job is real people and constant change. The well-known ones also expect experience first: the PMP asks for 3 years (4,500 hours) of project management with a 4-year degree, or 5 years (7,500 hours) without one.</p>
<p class="pull">What gets people hired is practice on real-world projects, a resume that shows it and answers for situational interview questions.</p>''')
body+='''<div class="card note-sec" style="text-align:center;background:linear-gradient(180deg,rgba(28,70,140,.55),rgba(15,34,68,.85));border-color:rgba(56,163,255,.6)"><p class="k">Your next step</p><h2>Learn it step by step with Nick</h2><p>The PM Launchpad takes everything in these notes and teaches it properly, with video lessons, templates, weekly live Q&amp;A with Nick and 24/7 Virtual Nick.</p><div class="cta" style="margin-top:18px"><a class="btn" href="https://projectmanagementrevolution.com/pmlaunchpad">Join the PM Launchpad</a></div>
<p style="margin-top:16px;font-size:14px"><a href="https://projectmanagementrevolution.com/pmrmastrclass-8596" style="color:var(--blue)">Rewatch the masterclass</a></p></div>
</div></section>'''
out=page(body,'<script>document.title="Masterclass Notes | Project Management Revolution";</script>')
open('mc_notes.html','w').write(out); print(len(out))
