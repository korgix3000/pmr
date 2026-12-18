import html
exec(open('gen_acc_pages.py').read().split('# ---------- Call survey')[0])
E=lambda s:html.escape(s,quote=False)
inc=[("Welcome onboarding call","We'll look at your current life and devise a plan for how you'll master the material, and when you'll be ready to start interviewing for your job. On average most students are ready in 20 to 24 weeks.",None),
("Transition to a 6-figure career","60 hours of jam-packed video training covering:",["Waterfall and Agile theory","Step-by-step walkthrough of Waterfall and Agile in detail with done-for-you templates, docs and plans, all accessible through our online eLearning platform"]),
("A full year of coaching with a senior PM coach","20-minute 1-on-1 calls with your coach, plus a 45-minute group call with your coach every week, for 12 months:",["Weeks 1 to 6: a 1-on-1 every week","Weeks 7 to 30: a 1-on-1 every 2 weeks","Weeks 31 to 52: a 1-on-1 once a month","Every week: a 45-minute group check-in with your coach"]),
("We write your resume and train you for interviews","Our team writes your resume with you, then coaches you 1-on-1 until you're ready to walk into any PM interview:",["3 hrs 1-on-1 resume writing by our team","3 hrs 1-on-1 interview coaching and job preparation","1 hr of job applications","12 guided modules on how and where to apply for jobs","How to write resumes using AI and Nick's 18-year experience to get interviews","Close interviews by mastering psychology, personalities and the art of persuasion"]),
("Waterfall and Agile project simulators","20 hours of step-by-step interactive training on Waterfall and Agile Scrum simulated projects, including done-for-you filled templates, 8 weeks of hands-on video training, docs and plans, all accessible through our online eLearning platforms.",None),
("Your 12-page personality report","Discover your own personality and the people around you: what they are, how to recognize each one, understand what people want and always get along with them, with no stress or tension in meetings, interviews and conversations. We've taken the best in psychology, productivity, mindset and relationships and combined it with Nick's 18-year practice to give you a solid start and foundation to build on.",None),
("Mastering personalities and yourself","10 hours of jam-packed video training covering:",["How to identify every personality at a workplace","How to communicate with each personality and win","How to overcome challenges in life","Step-by-step walkthrough"]),
("Master project management tools","Master tools from beginner to expert level: Microsoft Project, JIRA and Confluence through comprehensive video tutorials.",None),
("Your first 90 days as a PM","Once you get your job as a project manager, Nick walks you step by step through how to do each task and activity, from the moment you get your laptop to planning meetings, writing documents and managing teams. Built for newbies as well as pros.",None),
("Weekly LIVE workshop and Q&A","Interact with Nick on a weekly basis: ask questions, get help, and join LIVE workshop sessions walking you step by step through a typical day as a project manager, and through all project phases from Waterfall to Agile.",None),
("132 hours of weekly workshop and Q&A calls","Previously recorded weekly workshop and Q&A calls related to the program, with Nick sharing his experience on projects, resumes, interviews and personality mastery.",None),
("Full MS Project 2021 license ($670 value)","A lifetime license for Microsoft Project 2021 so you can practice all of the simulated projects we have prepared for you in this program, and master the tool used 99% of the time in project management.",None)]
VN=("24/7 Virtual Nick","An AI trained on almost everything Nick knows about project management. Ask it anything, day or night, and get answers built on his 18 years of real projects.",None)
VII=("Virtual interactive interviews","Practice answering real PM interview questions face-to-face with an interactive AI avatar so you build real confidence before talking to hiring managers.",None)
mods=[("1. Theory and hands-on training",[
("Onboarding blueprint call with our expert team","Leverage our extensive experience guiding students to the finish line. We'll look at your current life and devise a plan for how you'll master the material, and when you'll be ready to start interviewing for your job. On average most students are ready in 20 to 24 weeks."),
("Module 1: Mindset","Master your own self. Learn how to always be a winner, love what you do with passion, and have no stress. We've taken the best in psychology, productivity, mindset and relationships and combined it with Nick's 18-year practice to give you a solid start and a foundation to build on."),
("Module 2: Mastering personalities","Be able to understand what people want and how to always get along well, with the same foundation in psychology, productivity, mindset and relationships combined with Nick's 18-year practice."),
("Module 3: PM foundation","Get familiar with the basics of project management and what they are. Learn key concepts that will be valuable later in all other modules."),
("Module 4: Theory, Waterfall","Learn the theory of Waterfall-based projects. Instead of reading hundreds of pages of dry theory, we've made it fun, interesting and easy to consume in video format that still follows all PMI industry standards."),
("Module 5: Theory, Agile","Learn the theory of Agile-based projects through comprehensive video walkthroughs of all terminology, ceremonies, members of the Agile team and more. The module follows all Agile industry standards, more specifically the Scrum framework."),
("Module 6: Practice knowledge with simulators","Unlike project management trainings focused on theory and certificates, we emphasize learning the actual hands-on skills of this profession. That's why we created both Waterfall and Agile life-like project simulators, so you master all of the steps, practice them, and feel confident doing the job."),
("Module 7: Learn to use the tools","Learn MS Project, JIRA and Confluence from beginner to expert level: how to create, manage and run projects using the tools, and how to organize and manage documents and conversations."),
("Your first 90 days as a PM","The key section of the program explaining step by step how and what to do in the first 90 days once you get a job as a project manager: what questions to ask, how to start organizing meetings, write documents, get teams doing the work, collaborate, and get the project off the ground. Nick shares experiences and angles from his 18-year career in project management across virtually every industry."),
("132 hours of weekly workshop and Q&A calls","Previously recorded weekly workshop and Q&A calls related to the program, with Nick sharing his experience on projects, resumes, interviews and personality mastery.")]),
("2. Weekly coaching calls",[("LIVE workshops and weekly Q&A with Nick","Each week Nick walks students through real-life job scenarios as a project manager, so the knowledge in this program is well understood. Students ask general and specific questions during the call, and all answers are addressed. Calls last 2 hours each week.")]),
("3. A full year of coaching by a senior PM",[("20-minute 1-on-1 calls","Weekly for your first 6 weeks, every 2 weeks from week 7 to week 30, and once a month from week 31 to week 52. You book your own slot from your coach's calendar."),("45-minute weekly group check-in","Every week for the full year, a small group call with your coach: what you finished, what's next, where you're stuck, and one goal for the coming week.")]),
("4. 24/7 community access",[("Community","Access to a 24/7 project management community to connect and network with like-minded individuals, with access to exclusive training, merchandise and bonuses via community gamification.")]),
("5. Master resume and interviews",[
("Pre-interview, module 1: Build your perfect resume","Leverage Nick's 18-year proven resume template along with the latest AI tools to sound like a pro: top summary, keywords, compelling experience, top accomplishments, and ATS optimization for max exposure."),
("Module 2: Optimize your LinkedIn profile","Get more recruiters and employers to find you using the latest social media and search engine optimization trends and tactics."),
("3 hr done-for-you resume writing","Our team will sit down with you and craft a winning resume to help you get traction and interviews."),
("Interview, module 3: Gathering intelligence on interviewers and company","An easy way to leverage the latest AI tools to understand who's interviewing you, how to prepare, what to say, what they expect, and what to ask."),
("Module 4: The secrets behind being \"in the zone\" for any interview","Modern psychology and bio hacks proven to pave your way to success, from morning routine to the interview, with a comprehensive checklist."),
("Module 5: Visual cues that signal \"I'm the best candidate for you\"","Great resources to help you find out what to wear to the interview."),
("Module 6: Mastering personalities is the key to winning interviews","What they are, how to identify them and use them in interviews: interviewers, decision makers, task-oriented people, people-oriented people, senior management and more."),
("Module 7: The best first impression formulator","The initial handshake and online greeting breakdown."),
("Module 8: The interest magnet","\"Elevator to the interview room\" types of conversations with the interviewer."),
("Module 9: The interview secrets that helped me close 95% of interviews","How to know exactly what the interviewer wants, use it to your advantage, and close on the spot."),
("Module 10: The art of answering questions","Learn how to answer interview questions with confidence, even tough ones."),
("Module 11: The \"journey\" interview closing method","Know exactly what to say and how to say it, with a powerful, passionate and inspirational verbal pitch."),
("Module 12: Post-interview tips","Tips that help you increase your chances of getting hired."),
("3 hr done-for-you interview coaching","Our team takes you step by step through what an interview is going to be like, walking you through all scenarios and teaching you how to land the job by applying the latest psychology, influence and PM buzz words.")])]
tq=[("Naveen","naveen","I have been looking for something that is practical, and very interactive. I must say that this program was without a category. The fact that you can speak to Nick direct and attend live workshops was key!"),
("Tom","tom","In 2019 I wanted to change my career from being an IT engineer to becoming a project manager. Luckily I found this training which actually coached me how to manage everything, and landed me a job."),
("Lorena",None,"Having been initially an accidental project manager and now in the career for 8 years working on waterfall projects, I wanted to get up to speed on agile and hybrid projects. This training was the game changer."),
("Vadim","vadim","This training gave me the exact A to Z of how to manage any project. Hands-on training with templates, project simulators, and much more is what I needed in order to transition into this career. This has it all.")]
IMG='https://raw.githubusercontent.com/korgix3000/pmr/d52f7b9f3a66afea436525debcb9101b02eb3ba5/launchpad/img/%s.jpg'
def card(t,p,l):
    s='<div class="card"><h3>%s</h3>'%E(t)
    if p: s+='<p>%s</p>'%E(p)
    if l: s+='<ul>'+''.join('<li>%s</li>'%E(x) for x in l)+'</ul>'
    return s+'</div>'
def build(plan,vii,fn,vn=False):
    items=inc+([VII] if vii else [])+([VN] if vn else [])
    short=[t for t,_,_ in items]
    body='''<section class="top" style="padding-bottom:50px"><div class="wrap">
<div class="brand" style="text-align:left">PROJECT MANAGEMENT REVOLUTION</div>
<div class="cogrid">
<div class="co-intro">
<p class="eyebrow">Project Management Accelerator</p>
<h1 style="text-align:left">Become a $100K+ PM</h1>
<p class="lede" style="margin-left:0;text-align:left">Everything you need to go from where you are today to your first project manager role. A full 12-month program: we write your resume, train you for interviews, and coach you every week for a year.</p>
</div>
<div class="co-form">
<div class="coform" id="pmr-checkout"></div>
<p class="secure">Secure checkout powered by Whop</p>
</div>
<div class="co-det">
<p class="eyebrow" style="margin-top:26px;text-align:left">What's included</p>
<ul class="inc">'''+''.join('<li>%s</li>'%E(t) for t in short)+'''</ul>
<div class="card coach"><img alt="Nick Stekovic" src="https://files.leadconnectorhq.com/file/68bfb976a2027bada6629583/nickstekovicmainpage4.png"><p><b>Nick Stekovic</b>18 years as a project manager, 500+ projects managed</p></div>
</div>
</div></div></section>
<section><div class="wrap">
<div class="center"><p class="eyebrow">Here's everything you'll get</p><h2>Inside the Project Management Accelerator</h2></div>
<div class="feats">'''+''.join(card(*x) for x in items)+'''</div>
</div></section>
<section><div class="wrap narrow mods">
<div class="center" style="margin-bottom:28px"><p class="eyebrow">In detail</p><h2>What you'll get, module by module</h2></div>
'''+''.join('<details class="card"><summary>%s</summary><div class="a">%s</div></details>'%(E(h),''.join('<p><b>%s</b><br>%s</p>'%(E(a),E(b)) for a,b in rows)) for h,rows in mods)+'''
</div></section>
<section><div class="wrap">
<div class="center"><p class="eyebrow">Student stories</p><h2>What students say</h2></div>
<div class="feats">'''+''.join('<div class="card tq"><div class="who">%s<b>%s</b></div><p>"%s"</p></div>'%(('<img alt="%s" src="%s">'%(n,IMG%i)) if i else '<div class="ini">%s</div>'%n[0],n,E(q)) for n,i,q in tq)+'''</div>
<div class="cta"><a class="btn" href="#pmr-checkout" onclick="document.getElementById('pmr-checkout').scrollIntoView({behavior:'smooth',block:'center'});return false">Become a $100K+ PM<small>Start right now</small></a></div>
</div></section>
<section><div class="wrap">
<div class="card guar">
<p class="eyebrow center">Our guarantee</p>
<p>When I'm buying stuff, I'd like to know what I'm buying before I commit to it, so having a solid guarantee always gives more confidence in the product.</p>
<p>Like my dad says, "Whatever you're offering you've got to justify it by standing behind it 100%, otherwise what's the point!"</p>
<p>The Accelerator is a full 12-month program. So here's what I'm proposing: if you attend your weekly calls for the full year, you go through all of the modules, and you're actively applying for jobs, and you still haven't landed a project manager role by the end of your 12 months, I, Nick Stekovic, and the team will sit down with you, review where you are, and agree on a plan to keep working together until you get there.</p>
<p style="margin:0">After all, landing the job is the whole goal.</p>
</div></div></section>'''
    tail='''<script src="https://cdn.whop.com/elements/amber/elements.js" data-whop-elements></script>
<script>
(function(){var n=0;(function go(){if(!window.WhopElements){if(n++<75)setTimeout(go,200);return}
var box=document.getElementById('pmr-checkout');if(!box||box.children.length)return;
window.WhopElements().checkout.create({plan:'%s',returnUrl:'https://projectmanagementrevolution.com/welcome-accelerator',onComplete:function(){location.href='/welcome-accelerator?status=succeeded'}}).create('checkout').mount('#pmr-checkout');})();})();
</script>'''%plan
    open(fn,'w').write(page(body,tail))
build('plan_lC0RHp9VgzAXy',True,'acc_checkout7k.html',True)
build('plan_fVRr5K5pxubnd',False,'acc_checkout4k.html')
build('plan_fVRr5K5pxubnd',True,'acc_checkout6k.html',True)
import re
for f in ['acc_checkout7k.html','acc_checkout4k.html','acc_survey.html','acc_booked.html']:
    s=open(f).read(); t=re.sub(r'<[^>]+>',' ',s)
    print(f,len(s),[c for c in set(t) if ord(c)>127], '—' in t or '–' in t)
