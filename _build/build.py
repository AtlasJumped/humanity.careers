#!/usr/bin/env python3
"""Builds humanity.careers. Run from the repo root: python3 _build/make_dashes.py && python3 _build/build.py
Pages: index, candidates, recruiters, operations, managers, owners, solution, tools. Plain static HTML."""
import os, re, html

V = "20261205d"
SEATS = [  # key, menu label, folder, colour class, dashboard file, dashboard name, one line for the landing page
 ("candidate", "Candidates", "candidates", "s1", "candidate-dash.txt", "candidate dash",
  "Looking for work, or thinking about it. See the whole process from the other side, and get a dashboard that runs your search."),
 ("recruiter", "Recruiters", "recruiters", "s2", "recruiter-dash.txt", "recruiter dash",
  "You find people and guide them through hiring. Sharper searches, better intakes, and a dashboard that runs your desk."),
 ("operations", "TA operations", "operations", "s5", "work-dash.txt", "work dash",
  "You run the tools and the process. See what your recruiters need, and how to give it to them the same day, safely."),
 ("manager", "Hiring managers", "managers", "s3", "hiring-dash.txt", "hiring dash",
  "You need to fill a role on your team. A clear target, a fair interview, and a dashboard that keeps you fast."),
 ("owner", "Business owners", "owners", "s4", "business-dash.txt", "business dash",
  "You started a company with a mission and need the right people in it. How a hiring operation runs, what it needs and costs, and a dashboard that shows where it is stuck."),
]
SEAT_NAMES = {"candidate": "candidate", "recruiter": "recruiter", "operations": "TA operations", "manager": "hiring manager", "owner": "business owner"}

def page(path, title, desc, body, seat=""):
    depth = len(path.split("/")) if path else 0
    r = "../" * depth
    nav = "".join('<a href="%s%s/"%s>%s</a>' % (r, s[2], ' aria-current="page"' if s[0] == seat else "", s[1]) for s in SEATS)
    nav += '<a href="%ssolution/"%s>Our solution</a><a href="%stools/"%s>Tools</a>' % (
        r, ' aria-current="page"' if seat == "solution" else "", r, ' aria-current="page"' if seat == "tools" else "")
    out = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<link rel="icon" href="data:image/svg+xml,%%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%%3E%%3Crect width='32' height='32' rx='8' fill='%%23161412'/%%3E%%3Cpath d='M9 22V10m0 6h14m0-6v12' stroke='%%23ffd23f' stroke-width='3.4' stroke-linecap='round' fill='none'/%%3E%%3C/svg%%3E">
<link rel="stylesheet" href="%(r)ssite.css?v=%(v)s">
</head>
<body data-seat="%(seat)s" data-root="%(r)s">
<header class="top"><div class="wrap bar">
<a class="logo" href="%(r)s" aria-label="humanity.careers, home">humanity<i>.careers</i></a>
<nav class="main" aria-label="Sections">%(nav)s</nav>
<div class="acct" id="acct"><button type="button" class="btn pri" data-hmr-signup>Sign up free</button><button type="button" class="btn" data-hmr-login>Log in</button></div>
</div></header>
<main id="top">
%(body)s
</main>
<section class="eco"><div class="wrap"><div class="promise">
<h2>Part of the elevating ecosystem</h2>
<p>humanity.careers is one of the elevating ecosystem of free websites, built to help everyone together. One free login works on all of them. When you log in, you will see the other sites with the same mission of fixing things for humanity for free.</p>
<p class="ui row"><button type="button" class="btn pri" data-hmr-signup>Sign up free</button><button type="button" class="btn" data-hmr-login>Log in</button><a class="btn" href="https://elevat.ing/">See elevat.ing</a></p>
<h3>Our top favorites right now</h3>
<div class="favs">
<a class="fav" href="https://humanity.careers/"><b>humanity<i>.careers</i></b><span>Learn and fix the job search, together. Free for candidates, recruiters, operations teams, hiring managers, and business owners.</span></a>
<a class="fav" href="https://ilovedogs.dog/"><b>ilovedogs<i>.dog</i></b><span>Can I play with your dog? One color code that everyone knows, free signals for dogs and their people, and help feeding dogs well.</span></a>
</div>
</div></div></section>
<footer><div class="wrap">
<p>We are a small team building this in the open. General information only: not legal, financial, or career advice for your specific case. Facts are linked to their sources. We welcome any feedback: press the microphone at the bottom of any page and tell us.</p>
</div></footer>
<script src="%(r)ssite.js?v=%(v)s"></script>
<script src="%(r)shmr-dock.js?v=6.12.3" data-site="humanity.careers" defer></script>
%(gate)s</body>
</html>
""" % dict(title=html.escape(title), desc=html.escape(desc, quote=True), r=r, v=V, seat=seat, nav=nav, body=body, gate=('' if path else '<link rel="stylesheet" href="https://elevat.ing/css/gate.css?v=12">\n<script src="https://elevat.ing/js/gate-v12.js?v=1"></script>\n'))
    txt = re.sub(r"<script.*?</script>|<style.*?</style>", "", out, flags=re.S)
    assert "–" not in txt and "—" not in txt, path
    assert not re.search(r"[.>]\s+And\s", txt), path
    full = os.path.join(path, "index.html") if path else "index.html"
    if path: os.makedirs(path, exist_ok=True)
    open(full, "w", encoding="utf-8").write(out)
    print(full, len(out))

def card(title, body, src=""):
    return '<div class="card"><h3>%s</h3>%s%s</div>' % (title, body, ('<p class="src">%s</p>' % src) if src else "")
def ul(items): return "<ul>" + "".join("<li>%s</li>" % i for i in items) + "</ul>"
def ol(items): return "<ol>" + "".join("<li>%s</li>" % i for i in items) + "</ol>"
_n = [0]
def copybox(text, label="Copy"):
    _n[0] += 1
    return '<span class="str" id="c%d">%s</span><button type="button" class="copy" data-copy="c%d">%s</button>' % (_n[0], html.escape(text), _n[0], label)
def prompts(items):
    return '<div class="grid two">' + "".join('<div class="card ai"><h3>%s</h3>%s</div>' % (t, copybox(p, "Copy this prompt")) for t, p in items) + "</div>"

def dashbox(seat):
    s = [x for x in SEATS if x[0] == seat][0]
    return dash_html(s[4], s[5])
def dash_html(fname, dname, extra=""):
    return """<div class="dash" data-dash="%(f)s">
<p class="kick">Here is what we have customized for you</p>
<h2>Your free %(n)s</h2>
<p>A dashboard you own. It is a plain text file: read every word first if you like, then paste it into the AI assistant of your choice. It builds your dashboard with you and changes it whenever you ask. No sign-up needed. No cost, now or later.%(x)s</p>
<ol class="steps"><li><b>Copy it.</b></li><li><b>Paste it</b> into Claude, ChatGPT, Gemini, Copilot, or the assistant your company approves.</li><li><b>Say:</b> "Set up my dashboard."</li></ol>
<p class="row"><button type="button" class="btn pri" data-dash-copy>Copy the %(n)s</button><button type="button" class="btn" data-dash-read aria-expanded="false">Read it first</button><a class="btn" href="%(r)sdash/%(f)s" download>Download the file</a></p>
<p class="hint" data-dash-msg role="status"></p>
<pre class="dashtext" data-dash-text hidden tabindex="0"></pre>
</div>""" % dict(f=fname, n=dname, x=extra, r="../")

def others(seat):
    return '<section><div class="wrap"><p class="kick">Full transparency</p><h2>See what every other seat is doing</h2><p class="sub">Hiring goes wrong when each seat can only see its own piece. Every page here is open to everyone.</p><div class="seats five">%s</div></div></section>' % "".join(
        '<a class="seat %s" href="../%s/"><b>%s</b><span>%s</span></a>' % (s[3], s[2], s[1], s[6]) for s in SEATS if s[0] != seat)

FREE = '<p class="free">We are a small team. We see a future where tools like these cost nothing, and where each person owns the ones they use. So everything here is free, for every seat, for good. No ads. No paid tiers.</p>'

# ---------------------------------------------------------------- landing
def landing():
    seats = "".join('<a class="seat %s" href="%s/" data-seat-link="%s"><b>%s</b><span>%s</span><em>Open the %s page</em></a>' % (s[3], s[2], s[0], s[1], s[6], s[1].lower() if s[1] != "TA operations" else "TA operations") for s in SEATS)
    body = """<div class="wrap hero">
<h1>Let's <em>learn and fix</em> the job search, together</h1>
<p class="lead">Hiring has five seats at the table: the person looking for work, the recruiter, the operations team behind the recruiter, the hiring manager, and the business owner: someone with a mission who started a company and now needs the right people in it. Each one sees a different piece. This site gives every seat the whole picture, a free dashboard of its own, and a plain explanation of how to do its part well.</p>
<p class="ui q">Which seat are you in today?</p>
<div class="seats five">%s</div>
<p class="hint" id="seat-hint">Every page is open to everyone. Reading the other seats' pages is the point.</p>
</div>

<section><div class="wrap">
<p class="kick">What you get here</p>
<h2>Transparency for everyone, and free tools to fix it</h2>
<div class="grid">
%s
%s
%s
</div>
</div></section>

<section id="fix"><div class="wrap">
<p class="kick">The mission</p>
<h2>What is broken, and how we fix it</h2>
<p class="sub">These are the complaints each seat makes about the others. Most are one problem seen from different sides: nobody can see the whole process.</p>
<div class="fix">
<div><b>"I applied and heard nothing."</b>Candidates deserve an answer. Recruiters often have more applicants than hours. The recruiter dash keeps a list of everyone still waiting and drafts an honest update for each.</div>
<div><b>"The posting does not say what the job is."</b>Vague postings waste everyone's time. The hiring dash starts every role from three outcomes, a pay range, and the interview steps.</div>
<div><b>"My recruiter keeps sending the wrong people."</b>That is almost always an unclear target. The intake on the recruiters page, and a reason with every piece of feedback, fix it.</div>
<div><b>"The tool I need is stuck in a review queue."</b>Recruiters know their workflows best. The work dash gives operations a way to review plain text quickly and say yes the same day.</div>
<div><b>"Hiring takes forever and I cannot tell why."</b>Owners rarely see the numbers stage by stage. The business dash shows them.</div>
<div><b>"What is your solution, then?"</b>A free place where the whole process happens in the open. <a href="solution/">Read our solution.</a></div>
</div>
</div></section>

<section><div class="wrap"><div class="promise">
<h2>Free for every seat, for good</h2>
<p>One free login for candidates, recruiters, operations teams, hiring managers, and business owners. No ads. No paid tiers. The same access for everybody. It is the same login that works across the elevating ecosystem of free websites, and logging in shows you the other sites working on the same mission.</p>
<p class="ui row"><button type="button" class="btn pri" data-hmr-signup>Sign up free</button><button type="button" class="btn" data-hmr-login>Log in</button></p>
</div></div></section>""" % (
        seats,
        card("The whole process, in the open", "<p>Each seat's page says what that seat does, what it needs from the others, and where things usually go wrong. Read all five and you will understand hiring better than most people who work in it.</p>"),
        card("A free dashboard for every seat", "<p>Candidate dash, recruiter dash, work dash, hiring dash, and business dash. Each is a text file you paste into the AI assistant of your choice. It becomes your dashboard, and you change it by asking.</p>"),
        card("How to use AI for your part", "<p>Every page has prompts you can copy: a resume review, a search string from a job posting, interview questions from a role's outcomes, and more.</p>"))
    page("", "humanity.careers | Learn and fix the job search, together", "A free place where candidates, recruiters, operations teams, hiring managers, and business owners see the whole hiring process and get a free dashboard for their seat.", body)

# ---------------------------------------------------------------- candidates
def candidates():
    body = """<div class="wrap hero small s1">
<p class="kick">For candidates</p>
<h1>Run your search like you can see the other side</h1>
<p class="lead">Most of the stress in a job search comes from not knowing what is happening after you hit apply. Here is the whole cycle, from the day you start to the signed offer, plus the half nobody explains: becoming the person a team wants to hire.</p>
<p class="ui country"><label for="country">Your country</label> <select id="country"><option value="">Choose</option><option value="US">United States</option><option value="other">Somewhere else</option></select> <span class="hint" id="country-note"></span></p>
</div>
<section class="s1"><div class="wrap">%s%s</div></section>

<section class="s1"><div class="wrap">
<p class="kick">The two halves</p>
<h2>Search well, and be worth finding</h2>
<p class="sub">You have to find the right jobs, apply well, and interview well. You also have to be someone a team wants to hire. Most advice covers only the first half. Both are below.</p>
<div class="grid">
%s
</div></div></section>

<section class="s1"><div class="wrap">
<p class="kick">The half nobody explains</p>
<h2>Be the person someone wants to hire</h2>
<p class="sub">Live as if the hiring manager were coming to your house for lunch today, meeting you for the first time. That means a tidy home, a well-groomed you, and finances you understand. If you are out of work right now, one of the best things you can do is tighten your spending, learn where the money goes, and make yourself a budget. Look at the people you admire, how they carry themselves and what they do each day. Picture yourself getting the job you want.</p>
<p class="sub">These can seem to have nothing to do with a job search. You are a full package, though, and recruiters and interviewers read between the lines. We think that living this way, along with everything else on this page, raises your chances. The reason is simple: when life outside the interview is steady, that steadiness comes into the room with you, and your confidence reaches the recruiter and the hiring manager.</p>
<div class="grid">
%s
</div></div></section>

<section class="s1"><div class="wrap">
<p class="kick">A reality check</p>
<h2>Know what kind of company you are applying to</h2>
<p class="sub">The same job title means a different hiring process at different kinds of employers. This is general practice, not a ranking. A fuller, sourced guide to specific companies is on our list to build.</p>
<div class="tw"><table><thead><tr><th>Kind of employer</th><th>How hiring usually goes</th><th>What helps you</th></tr></thead><tbody>
<tr><td>Small business</td><td>The owner or a manager hires directly. Few steps, fast decisions.</td><td>A direct, personal note. Show you can do several jobs at once.</td></tr>
<tr><td>Startup</td><td>The founders or first managers interview you. The role changes as the company does.</td><td>Proof that you build things without being told how.</td></tr>
<tr><td>Growing company</td><td>A recruiter screens, the manager decides, a few team interviews in between.</td><td>A resume that matches the posting's words, and clear stories.</td></tr>
<tr><td>Large company</td><td>Many applicants, a tracking system, several interview rounds, and set pay bands.</td><td>A referral from someone inside, and patience with the steps.</td></tr>
<tr><td>Government and contractors</td><td>Formal postings, fixed rules, and sometimes a security clearance the employer must sponsor.</td><td>Follow the posting exactly. Answer every listed requirement.</td></tr>
<tr><td>Staffing and consulting firms</td><td>The firm hires you and places you with its clients.</td><td>Ask who the client is, how long the work lasts, and what happens after.</td></tr>
</tbody></table></div>
<div class="grid" style="margin-top:14px" data-country="US">%s</div>
</div></section>

<section class="s1"><div class="wrap">
<p class="kick">Use AI for your part</p>
<h2>Prompts you can copy</h2>
<p class="sub">Paste any of these into the AI assistant of your choice. Do not have one yet? Claude, ChatGPT, Gemini, and Copilot all have free versions.</p>
%s
<p class="hint">Uploading your resume to your free profile here, with feedback and questions built from it, is being built. Until then, the resume prompt above does the same job in your own assistant, and your resume stays with you.</p>
</div></section>
%s""" % (
        dashbox("candidate"), FREE,
        "".join([
         card("I just started my search", ol(["Decide what you are looking for: the kind of work, where, and by when.", "Get your resume to one clean page or two (see the next card).", "Make a list of companies, not only postings. Apply to the postings, and look for a person you know at each company.", "Track every application and every reply. The candidate dash does this for you.", "Prepare your stories before the first call, not after."])),
         card("The best resume you can honestly write", ul(["Put your most recent, most relevant work at the top. Say what you did and what changed because of it.", "Use the words the job posting uses for the same skill. Recruiters search by those words.", "Lead each line with what you did, then the result. Numbers help when they are true.", "Plain layout. A recruiter should find your last job title in three seconds.", "Adjust the top third for each kind of job you apply to. Never claim experience you do not have."])),
         card("Searching and applying", ul(["Apply to jobs where you meet most of the must-haves, not only the ones where you meet all of them.", "Keep your profile on job sites current. Recruiters search there for people who never applied.", "A referral from someone inside is the strongest application there is. Ask people you know.", "Apply early when you can. Many roles start interviewing before the posting comes down."])),
         card("What happens after you hit apply", ol(["<b>It lands in a tracking system.</b> A recruiter reads applications there and decides who moves on, often with many applications and little time for each.", "<b>Recruiter screen.</b> A short call to check the basics: can you do the work, do you want this job, and do pay and location line up.", "<b>Hiring manager interview.</b> The person you would work for decides whether you can do the job.", "<b>Team interviews.</b> Others check specific skills and how you work with people.", "<b>Offer.</b> The recruiter usually delivers it and handles the back and forth."])),
         card("How to work with your recruiter", ul(["Tell them your real pay range and your real timeline. They can only fight for what they know.", "Ask: what does the hiring manager care about most? What are the interview steps? When will I hear back?", "If you have another offer or a deadline, say so right away. It often speeds things up.", "An in-house recruiter works for the employer. An agency recruiter is paid by the employer when you are hired. Neither should ever charge you."])),
         card("Interview pro tips", "<p>Many interviewers ask about things you have done before. A clear way to answer covers three things: the <b>situation or task</b> you faced, the <b>action</b> you took, and the <b>result</b>.</p>" + ul(["Prepare five or six real stories. Most questions can be answered with one of them.", "Say \"I\" for what you did. The interviewer is hiring you, not your team.", "Ask what a great first ninety days would look like, and why the role is open.", "Send a short thank-you the same day. If the date they gave you passes, follow up once."]),
              'Source for the three-part answer: the U.S. Office of Personnel Management\'s <a href="https://www.opm.gov/frequently-asked-questions/assessment-policy-faq/structured-interviews/how-do-i-create-structured-interview-questions/">guidance on structured interview questions</a>.'),
         card("Help. I have been searching and I cannot find a job", "<p>Find where the search stops, and fix that one place.</p>" + ul(["<b>Many applications, no calls:</b> the resume or the targeting. Rewrite the top third, and apply to jobs closer to what you have done.", "<b>Calls, but no interviews:</b> the first conversation. Practice a two-minute answer to \"tell me about yourself\" and know your pay range.", "<b>Interviews, but no offers:</b> preparation. Build your stories and do a mock interview.", "<b>Nothing at all for weeks:</b> use your personal contacts. Tell ten people what you are looking for.", "Whatever the stage, do one thing each week that makes you better at the work itself."])),
        ]),
        "".join([
         card("Build something", "<p>If you are a software engineer, write an application or put up a website. If you are a designer, redesign something real. If you work with numbers, analyze a public data set and write up what you found. Work you can show beats a line that says you can do it.</p>"),
         card("Learn on your own, for free", "<p>You can pay for certifications, and for some jobs the posting asks for them. You do not have to. You can research and practice on your own, and an AI assistant can teach you, quiz you, and check your work at no cost.</p>"),
         card("Practice the interview you will get", "<p>For technical roles, brush up on the basics that interviews test, such as data structures and algorithms, and practice explaining your thinking out loud. An AI assistant can run a practice interview and tell you where you were unclear.</p>"),
         card("Be easy to work with", "<p>Answer messages quickly. Be on time. Say what you do not know. Hiring teams remember how you treated the recruiter and the scheduler, and they talk to each other.</p>"),
        ]),
        card("Federal jobs and security clearances (United States)", ul(["Federal jobs are posted on <a href=\"https://www.usajobs.gov/\">USAJOBS</a>, the government's official job site.", "You cannot apply for a security clearance on your own. An employer decides the job needs one, and then you are processed.", "There are three levels: Confidential, Secret, and Top Secret."]),
             'Source for the clearance rules: <a href="https://www.dcsa.mil/mc/pv/fso/faqs">Defense Counterintelligence and Security Agency</a>.'),
        prompts([
         ("An honest resume review", "Here is my resume and a job posting I want. Tell me honestly: what stands out, what is strong, what is weak, and what is missing for this job. Then ask me questions, one at a time, about each requirement in the posting that my resume does not clearly show. Only add what I confirm. Do not invent experience.\n\n[paste your resume]\n\n[paste the job posting]"),
         ("A mock interview", "Act as the hiring manager for this job. Ask me one interview question at a time, wait for my answer, then tell me what was strong, what was unclear, and how to say it better using situation or task, action, and result. Ask six questions, then give me the three things to practice.\n\n[paste the job posting]"),
         ("My stories bank", "Help me build six interview stories from my real experience. Ask me about one project or problem at a time. For each, help me state the situation or task, the action I took, and the result, in under ninety seconds. Do not embellish."),
         ("Coach me on the basics", "I am preparing for technical interviews for [role]. Quiz me on the fundamentals the interviews usually test, one question at a time, starting easy. After each answer, tell me if I am right, explain what I missed in plain words, and give me a slightly harder one."),
        ]),
        others("candidate"))
    page("candidates", "Candidates | humanity.careers", "The full job search cycle for candidates: resume, searching, interviews, working with recruiters, what to do when you are stuck, and a free candidate dashboard.", body, "candidate")

# ---------------------------------------------------------------- recruiters
def recruiters():
    b1 = '("software engineer" OR "software developer" OR "backend engineer") AND (Python OR Django) AND (AWS OR "Amazon Web Services") NOT (intern OR student OR recruiter)'
    b2 = '("TS/SCI" OR "Top Secret" OR "TS SCI" OR "active secret" OR "secret clearance") AND ("systems administrator" OR "sysadmin") AND (Linux OR RHEL)'
    body = """<div class="wrap hero small s2">
<p class="kick">For recruiters</p>
<h1>Source well, write well, treat people well</h1>
<p class="lead">The craft, taught in depth: the intake that sets up a search, search strings you can build from any posting, sourcing cleared talent by the rules, outreach people answer, and a desk you can run from your kitchen table.</p>
</div>
<section class="s2"><div class="wrap">%s<p class="free">Build it out at home. See how you use it. Then tell your manager you want to use it at work, and see what they say. Your operations and security teams can read the whole file first. %s</p></div></section>

<section class="s2"><div class="wrap">
<p class="kick">Lesson one</p>
<h2>The intake</h2>
<p class="sub">Every bad search starts with a vague target. Spend thirty minutes here and save three weeks.</p>
<div class="grid">%s</div>
<p class="sub" style="margin-top:16px">An intake form you can copy:</p>
%s
</div></section>

<section class="s2"><div class="wrap">
<p class="kick">Lesson two</p>
<h2>Boolean search, properly</h2>
<p class="sub">A search string is a sentence a database can read. Learn five marks and one habit and you can write one for any job.</p>
<div class="grid">%s</div>
</div></section>

<section class="s2"><div class="wrap">
<p class="kick">Lesson three</p>
<h2>Sourcing people with security clearances</h2>
<div class="grid">%s</div>
</div></section>

<section class="s2"><div class="wrap">
<p class="kick">Lesson four</p>
<h2>Outreach and candidate care</h2>
<div class="grid">%s</div>
</div></section>

<section class="s2"><div class="wrap">
<p class="kick">Lesson five</p>
<h2>Sourcing from home, safely</h2>
<div class="grid">%s</div>
</div></section>

<section class="s2"><div class="wrap">
<p class="kick">Use AI for your part</p>
<h2>Prompts you can copy</h2>
%s
</div></section>
%s""" % (
        dashbox("recruiter"), "",
        "".join([
         card("Ask for outcomes, not a wish list", ul(["What are the three things this person must deliver in the first six months?", "Which requirements are truly must-have? Everything else is nice-to-have.", "Show me two or three profiles: more like this, less like that.", "Why is the role open, and what happened with the last person in it?"])),
         card("Agree on how you will work", ul(["Pay range, location rules, and who makes the final decision.", "The interview steps, and who is in each one.", "How fast feedback comes back. A day or two is a good rule.", "How often you two will talk while the search is open."])),
         card("Send it back in writing", "<p>Turn your notes into one page and send it to the hiring manager the same day. Ask them to correct it. That page is your search plan, your posting, and your screening guide. When the search drifts, go back to it together.</p>"),
        ]),
        copybox("ROLE INTAKE\nJob title and level:\nHiring manager, and who decides:\nWhy the role is open:\n\nThree outcomes in the first six months:\n1.\n2.\n3.\n\nMust-have (the few things we cannot train):\nNice-to-have:\nExample profiles (more like this / less like that):\n\nPay range:\nLocation and remote rules:\nInterview steps and who is in each:\nFeedback turnaround we agree to:\nWhat would make you say yes on the spot:\nWhat I should tell candidates about the team:", "Copy the intake form"),
        "".join([
         card("The five marks", "<p>LinkedIn search reads <code>AND</code>, <code>OR</code>, <code>NOT</code>, quotation marks for an exact phrase, and parentheses for grouping. It works through them in this order: quotes, then parentheses, then NOT, then AND, then OR.</p>" + ul(["<code>AND</code> narrows: both things must be there.", "<code>OR</code> widens: either one will do.", "<code>NOT</code> removes.", "Quotes hold a phrase together: <code>\"product manager\"</code>.", "Parentheses keep a list of alternatives together."]),
              'Source: <a href="https://www.linkedin.com/help/linkedin/answer/75814">LinkedIn Help, "Use Boolean search on LinkedIn."</a> Other sites have their own rules, so check each one\'s help page.'),
         card("The habit: three blocks", "<p>Write every string as blocks joined by AND.</p>" + ol(["<b>Titles:</b> every name the job goes by.", "<b>Must-have skills:</b> each skill with its other names.", "<b>Leave out:</b> what keeps showing up that you do not want."]) + copybox(b1) + "<p>Add synonyms inside a block to widen it. Add a new AND block to narrow it.</p>"),
         card("When a string misbehaves", ul(["Too few results: you have too many AND blocks, or a block with one spelling. Add other names for the same thing.", "Strange results: an OR list is missing its parentheses.", "Recruiters in your results: add <code>NOT recruiter</code>. Recruiters list the skills they hire for.", "Start wide, read twenty results, then tighten. The results teach you the words people really use."])),
         card("Searching the open web", "<p>Search engines have their own marks. Google documents quotes for an exact phrase, a minus sign to leave a word out, <code>site:</code> to search one website, and <code>filetype:</code> to find one kind of file.</p>" + copybox('site:github.com "machine learning" "Seattle" -jobs') + "<p>Read what you find by hand. Do not run tools that copy pages in bulk from sites that forbid it.</p>",
              'Source: <a href="https://support.google.com/websearch/answer/2466433">Google Search Help, "Refine Google searches."</a>'),
        ]),
        "".join([
         card("Know the ground rules", ul(["There are three clearance levels: Confidential, Secret, and Top Secret. Some work also needs special approval for SCI or SAP access.", "A person cannot apply for a clearance alone. The employer decides the job needs one, and then the person is processed.", "A contractor cannot grant, deny, or revoke a clearance. The Government does."]),
              'Source: <a href="https://www.dcsa.mil/mc/pv/fso/faqs">Defense Counterintelligence and Security Agency, FAQs for Facility Security Officers</a>.'),
         card("What that means for your search", ul(["Ask candidates for their level and whether it is active. Leave checking it to your Facility Security Officer.", "Never ask what they worked on. Ask what they did: the tools, the scale, the kind of problem.", "Put the clearance words in their own block, with every way people write them."]) + copybox(b2)),
         card("Where cleared people look", ul(["<a href=\"https://www.clearancejobs.com/\">ClearanceJobs</a> is a career network built for people with clearances.", "Federal roles are posted on <a href=\"https://www.usajobs.gov/\">USAJOBS</a>.", "People leaving military service are often cleared and looking. Be clear about the level the job needs and whether your company will sponsor."])),
        ]),
        "".join([
         card("A first message people answer", ul(["First line: why you picked them. One real detail from their profile.", "Second: the job in one sentence, with the pay range if you can share it.", "Third: one easy ask. \"Open to a fifteen minute call this week?\"", "Under a hundred words. Follow up twice, a few days apart, then stop."])),
         card("Answer everyone", "<p>The most common complaint candidates make is silence. Keep a list of everyone who has not heard from you in five working days and send each an honest update, including the people you are turning down. The recruiter dash builds that list for you.</p>"),
         card("Be the candidate's guide", ul(["Tell them the steps and the timing before they ask.", "Prepare them for each interview: who, how long, and what it covers.", "Give the hiring manager's reason when it is a no, if you are allowed to.", "Deliver offers by voice, then in writing."])),
        ]),
        "".join([
         card("A free home kit", ul(["<b>A free tracker</b> to hold your candidates and notes (see <a href=\"../tools/\">Tools</a>).", "<b>Free search</b> on the big professional and job sites, using the strings above.", "<b>The recruiter dash</b> in your own AI assistant.", "<b>A calendar link</b> so candidates book themselves."])),
         card("Stay inside each site's rules", "<p>Search by hand. Do not run scrapers or bots against a site that forbids them, and do not copy out data in bulk. Free tiers have limits on purpose. If you hit one, that is the signal to pay or to slow down, not to work around it.</p>"),
         card("Home and work are separate until your company says otherwise", "<p>Practice at home with your own notes and made-up examples. Do not carry candidate data from your employer's systems into a personal tool. When your setup is working, show your operations team the file. The <a href=\"../operations/\">TA operations page</a> is written to help them say yes.</p>"),
        ]),
        prompts([
         ("A search string from a posting", "Here is a job posting. Write a Boolean search string in three blocks joined by AND: job titles, must-have skills, and exclusions. Put every OR list in parentheses and every phrase of two or more words in straight quotes. Then give me a wider version and a narrower version, and explain each change in one line.\n\n[paste the job posting]"),
         ("An intake summary", "Here are my notes from an intake call with a hiring manager. Turn them into a one-page summary: three outcomes for the first six months, must-haves, nice-to-haves, pay range, location rules, interview steps, and what we agreed about feedback. List anything I forgot to ask.\n\n[paste your notes]"),
         ("An outreach message", "Write a first message to this candidate about this job. Under a hundred words. First line: one real detail from their background that fits. Then the job in one sentence. Then one easy ask. No hype. Then write two short follow-ups.\n\n[paste what you know about the candidate]\n\n[paste the job summary]"),
         ("An honest update", "Write a short, kind, honest update to a candidate who interviewed with us [number] days ago and has not heard back. We do not have a decision yet. Tell them what happens next and by when. Under eighty words."),
        ]),
        others("recruiter"))
    page("recruiters", "Recruiters | humanity.careers", "Recruiting taught in depth: intake, Boolean search, sourcing cleared candidates, outreach, sourcing from home, and a free recruiter dashboard.", body, "recruiter")

# ---------------------------------------------------------------- TA operations
def operations():
    rm = dash_html("recruiting-manager-dash.txt", "recruiting manager dash")
    body = """<div class="wrap hero small s5">
<p class="kick">For talent acquisition operations</p>
<h1>Give your recruiters the tool they need, the day they need it</h1>
<p class="lead">Individual recruiters know their workflows better than anyone else. With an AI assistant, the tool one of them needs can exist the same afternoon. There should no longer be a lag between needing a tool and having it. Your part is to review what goes in, set the data rules, and keep the way clear.</p>
</div>
<section class="s5"><div class="wrap">%s%s</div></section>

<section class="s5"><div class="wrap">
<p class="kick">Try it right now</p>
<h2>Every seat's dashboard is open for you to test</h2>
<p class="sub">Each one is plain text. Read it, send it to your security team, paste it into the assistant your company already approves, and see what it builds. Then decide.</p>
<div class="grid">%s</div>
<p class="sub" style="margin-top:18px">For the people who lead recruiters, there is one more:</p>
%s
</div></section>

<section class="s5"><div class="wrap">
<p class="kick">What we see at your desk</p>
<h2>The blocks, and how to clear them</h2>
<div class="grid">%s</div>
</div></section>

<section class="s5"><div class="wrap">
<p class="kick">Our opinion</p>
<h2>The stack a company needs now</h2>
<p class="sub">This is our view, and we want you to challenge it. We think most of the tools operations teams used to evaluate one by one are no longer needed. A good AI assistant and a few well-chosen partners cover the work.</p>
<div class="grid four">%s</div>
<p class="sub" style="margin-top:16px">A free dashboard that each person owns can stand in for many of the tools that would otherwise come next. We think that is where this is going: the dashboard becomes the thing every company uses, and it belongs to the individual contributors who use it.</p>
</div></section>

<section class="s5"><div class="wrap">
<p class="kick">The hard question</p>
<h2>How a recruiter's home setup can meet company rules</h2>
<div class="grid">%s</div>
</div></section>

<section class="s5"><div class="wrap">
<p class="kick">Use AI for your part</p>
<h2>Prompts you can copy</h2>
%s
</div></section>
%s""" % (
        dashbox("operations"), FREE,
        "".join(card('The %s' % s[5], '<p>%s</p><p class="row"><a class="btn" href="../dash/%s">Read the text</a><a class="btn" href="../%s/">See the page</a></p>' % (s[6], s[4], s[2])) for s in SEATS if s[0] != "operations"),
        rm,
        "".join([
         card("\"I asked for that months ago\"", "<p>A recruiter finds a better way to work, asks for a tool, and waits. Meanwhile the dashboards here are text. Review takes minutes, not a procurement cycle. Keep a request list with a status for each ask. The work dash starts one for you.</p>"),
         card("\"We cannot let everyone customize\"", "<p>You can choose. Every dashboard has the ability to be changed by the person using it, live, by asking. If that is more control than you want to hand over, take the file, decide what you would change, and deploy your own version in your own environment.</p>"),
         card("\"Security has to see it first\"", "<p>Good. Each file is plain text with no code that runs by itself, and it tells the assistant to use only approved tools and data. Send the same text to your security team. What they read is everything there is.</p>"),
         card("\"Our data lives in the tracking system\"", "<p>The dashboards are written to read from a live applicant tracking system when your assistant is connected to it, and to work from pasted text when it is not. Start with nothing connected, see the value, then decide what to connect.</p>"),
        ]),
        "".join([
         card("An applicant tracking system", "<p>The record of every job and every candidate.</p>"),
         card("A candidate relationship system", "<p>The people you want to stay in touch with before and after a job is open.</p>"),
         card("An AI assistant", "<p>The one your company approves. It runs the dashboards.</p>"),
         card("A scheduling tool", "<p>So interviews book themselves.</p>"),
        ]),
        "".join([
         card("Separate practice from production", "<p>At home, a recruiter builds and tests with their own notes and made-up examples. No candidate data and no company data leave your systems. The rules inside every dashboard say the same.</p>"),
         card("Bring the file in, not the data out", "<p>What moves from home to work is the text of the dashboard. You review it, approve it or change it, and it runs inside the assistant and the systems you already control.</p>"),
         card("Write the rules down once", "<p>One page: which assistant is approved, what it may read, where candidate data may live, and who to ask. The work dash will draft it with you. A recruiter who knows the rules can move fast inside them.</p>"),
        ]),
        prompts([
         ("Review a dashboard file", "Here is a text file of instructions for an AI assistant that my recruiters want to use. Review it as a talent acquisition operations lead and as a security reviewer. List what data it would touch, what it could send or change, and any line I should edit before approving it for use at my company. Then give me the edited version.\n\n[paste the dashboard file]"),
         ("Our home setup rules", "Help me write a one-page policy for recruiters who build and test AI dashboards at home. Cover: what they may practice with, what data must never leave company systems, how to submit a dashboard for review, and how fast we promise to answer. Plain language."),
         ("Find the overlap in our tools", "Here is the list of tools my recruiting team pays for, with what each is used for. Tell me which ones overlap, which a general AI assistant plus our tracking system could cover, and what I should check before retiring any of them.\n\n[paste your list]"),
        ]),
        others("operations"))
    page("operations", "TA operations | humanity.careers", "For talent acquisition operations: review and deploy free dashboards for every seat, clear the blocks recruiters hit, and the stack a company needs now.", body, "operations")

# ---------------------------------------------------------------- hiring managers
def managers():
    body = """<div class="wrap hero small s3">
<p class="kick">For hiring managers</p>
<h1>Your recruiter is a partner, not a vending machine</h1>
<p class="lead">The fastest way to a great hire is a clear target and quick, honest feedback. Here is how to give both, how to interview fairly, and how to close the person you want.</p>
</div>
<section class="s3"><div class="wrap">%s%s</div></section>
<section class="s3"><div class="wrap">
<p class="kick">How to work with your recruiter</p>
<h2>Four habits that make hiring fast</h2>
<div class="grid two">%s</div>
</div></section>
<section class="s3"><div class="wrap">
<p class="kick">Use AI for your part</p>
<h2>Prompts you can copy</h2>
%s
</div></section>
%s""" % (
        dashbox("manager"), FREE,
        "".join([
         card("Before the search starts", ul(["Name the three outcomes this person must deliver. Write the posting from those, not from the last posting.", "Split your list into must-have and nice-to-have. Every extra must-have shrinks the pool.", "Tell your recruiter the pay range, who decides, and what would make you say yes on the spot.", "Block interview time on your calendar now, before there are candidates."])),
         card("Interview the same way every time", "<p>Ask every candidate the same job-related questions and score the answers against the same standard. Interviews with more structure are better at predicting who will do the job well, raters agree with each other more, and the results are fairer across groups.</p>" + ul(["Write the questions from the job's real tasks.", "Decide what a strong answer sounds like before the first interview.", "Have each interviewer score alone, then compare."]),
              'Source: <a href="https://www.opm.gov/policy-data-oversight/assessment-and-selection/other-assessment-methods/structured-interviews/">U.S. Office of Personnel Management, "Structured Interviews."</a>'),
         card("Feedback is the fuel", ul(["Answer every submitted candidate within a day or two, with a reason. \"Not enough depth in X\" teaches your recruiter where to aim. \"Not a fit\" teaches nothing.", "If the first three candidates all miss, the target is unclear. Meet again and reset it.", "Good candidates have other offers. Slow feedback is the most common way to lose them."])),
         card("Close the candidate you want", ul(["Tell the candidate yourself why you want them. It lands differently coming from the future boss.", "Let the recruiter handle the numbers. Tell them your limits before the offer goes out.", "Stay in touch between the signed offer and the first day."])),
        ]),
        prompts([
         ("Three outcomes for a role", "I need to hire a [role] on my team. Ask me questions, one at a time, until we can write the three outcomes this person must deliver in their first six months. Then split my requirements into must-have and nice-to-have, and tell me which must-haves will shrink the pool the most."),
         ("A structured interview", "Here are the three outcomes for a role. Write six job-related interview questions that every candidate will be asked, what a strong answer and a weak answer sound like for each, and a simple one-to-five scoring guide.\n\n[paste the three outcomes]"),
         ("Useful feedback, fast", "Here are my rough notes on a candidate. Turn them into feedback for my recruiter in under eighty words: my decision, the one or two reasons, and what I want to see more of or less of in the next candidates.\n\n[paste your notes]"),
        ]),
        others("manager"))
    page("managers", "Hiring managers | humanity.careers", "For hiring managers: define the role, interview fairly, give fast feedback, close the candidate, and a free hiring dashboard.", body, "manager")

# ---------------------------------------------------------------- owners
def owners():
    body = """<div class="wrap hero small s4">
<p class="kick">For business owners</p>
<h1>How a hiring operation actually runs</h1>
<p class="lead">Talent acquisition is a small production line. Knowing its parts tells you where the money and the delays are, and what you can now do for free.</p>
</div>
<section class="s4"><div class="wrap">%s%s</div></section>
<section class="s4"><div class="wrap">
<p class="kick">From an operational view</p>
<h2>The parts of the line</h2>
<div class="grid two">%s</div>
</div></section>
<section class="s4"><div class="wrap">
<p class="kick">Use AI for your part</p>
<h2>Prompts you can copy</h2>
%s
</div></section>
%s""" % (
        dashbox("owner"), FREE,
        "".join([
         card("Who does what", ul(["<b>Sourcer:</b> finds people who have not applied and starts the conversation.", "<b>Recruiter:</b> runs the search with the hiring manager and guides candidates from first call to offer.", "<b>Coordinator:</b> schedules interviews and keeps candidates informed.", "<b>Recruiting operations:</b> owns the tracking system, the reports, and the process.", "<b>Hiring manager:</b> defines the job and makes the decision."]) + "<p>In a small company one person may do all five.</p>"),
         card("Three ways to get recruiting done", ul(["<b>In-house:</b> recruiters on your payroll. Best when you hire steadily.", "<b>Agency:</b> an outside firm. <i>Contingency</i> means you pay only when their candidate is hired. <i>Retained</i> means you pay them to run the search, usually for senior or hard roles.", "<b>Outsourced team:</b> a provider runs some or all of your recruiting as a service."]) + "<p>Many companies mix them: in-house for most roles, an agency for the few they cannot fill.</p>"),
         card("The few numbers worth watching", ul(["<b>Time to fill:</b> days from opening a job to an accepted offer.", "<b>Stage pass rates:</b> how many candidates move from each step to the next. A sharp drop shows where the process is broken.", "<b>Offer acceptance:</b> how often your offers are taken.", "<b>Source of hire:</b> where your hires came from, so you spend there.", "<b>Still here after a year:</b> the only measure of whether it was a good hire."])),
         card("What you need on day one", ul(["A tracking system, even a free one, so no candidate is lost in someone's inbox.", "A written process: the steps, who decides, and how fast each step should move.", "The same interview questions for everyone applying to the same job.", "Know the hiring laws where you operate. In the United States, the <a href=\"https://www.eeoc.gov/employers\">Equal Employment Opportunity Commission's page for employers</a> is the place to start. This site is not legal advice."])),
         card("The stack, in our opinion", "<p>An applicant tracking system, a candidate relationship system, an AI assistant, and a scheduling tool. We think that is what a company needs now, and that free dashboards owned by your people can stand in for much of the rest. See the <a href=\"../operations/\">TA operations page</a> for the reasoning.</p>"),
         card("What your team can use today, free", "<p>Your recruiters, hiring managers, and operations people each have a dashboard on this site. Ask them to try theirs for a week and tell you what changed.</p>"),
        ]),
        prompts([
         ("My first hiring process", "I run a company of [size] people and need to hire [roles]. Help me write a simple hiring process on one page: the steps, who decides at each one, how fast each should move, and what we tell candidates. Ask me one question at a time."),
         ("Where is my hiring stuck?", "Here are my numbers for the last quarter: applicants, recruiter screens, manager interviews, final interviews, offers, and accepted offers. Show me the pass rate between each stage, where the biggest drop is, and the three most likely causes to check.\n\n[paste your numbers]"),
        ]),
        others("owner"))
    page("owners", "Business owners | humanity.careers", "For business owners: how a talent acquisition operation runs, the numbers worth watching, the stack you need, and a free business dashboard.", body, "owner")

# ---------------------------------------------------------------- solution
def solution():
    body = """<div class="wrap hero small">
<p class="kick">Our solution</p>
<h1>Totally free, in the open, for every seat</h1>
<p class="lead">We are a small team. We see a future where nobody needs to pay for the tools that hiring runs on, and we are building toward it in public. Here is what exists today, what is planned, and how it fixes the process.</p>
</div>
<section><div class="wrap">
<p class="kick">Working today</p>
<h2>What you can use right now</h2>
<div class="grid">%s</div>
</div></section>

<section><div class="wrap">
<p class="kick">How it fixes the process</p>
<h2>Everyone sees the whole thing</h2>
<p class="sub">Hiring fails where one seat cannot see what another is doing. So the idea is simple: everybody involved gets full transparency into what everybody else is doing, and free tools to fix their own part.</p>
<div class="fix">
<div><b>Candidates see the steps.</b>What happens after apply, who decides, and what each person is looking for.</div>
<div><b>Recruiters see who is waiting.</b>On candidates, on hiring managers, and on tools.</div>
<div><b>Operations sees the requests.</b>What recruiters need, as plain text that can be reviewed in minutes.</div>
<div><b>Hiring managers see their own delays.</b>Feedback owed, and what it costs.</div>
<div><b>Owners see the line.</b>Stage by stage, where candidates and money are lost.</div>
<div><b>Nobody pays.</b>No ads, no paid tiers, the same access for everybody.</div>
</div>
</div></section>

<section><div class="wrap">
<p class="kick">How this is different</p>
<h2>A direct line between candidates and hiring managers, with no money in it</h2>
<p class="sub">The usual question is fair: how is this different from the big professional networks? The answer is the money. On LinkedIn, a message to someone you are not connected to is an InMail, and InMail credits come with paid Premium accounts. We charge nobody, so we have no reason to stand between a candidate and a hiring manager.</p>
<div class="fix">
<div><b>Candidates and hiring managers connect directly.</b>A match sends the candidate the job itself, with the hiring manager's own words on it.</div>
<div><b>Recruiters own the process.</b>They run the search, the outreach, and the shared inbox here, without paying for seats or message credits.</div>
<div><b>No money anywhere in the process.</b>No paid tiers, no paid messages, no ads. Free for both sides.</div>
</div>
<p class="src">Source for the InMail fact: <a href="https://www.linkedin.com/help/linkedin/answer/a545593" rel="noopener">LinkedIn Help, "View your total available InMail Message credits."</a> The rest of this section describes our own design.</p>
</div></section>

<section><div class="wrap">
<p class="kick">The plan, and we are building it now</p>
<h2>Free hiring and recruitment for every company</h2>
<p class="sub">Our goal is to optimize the hiring and recruitment process for every hiring manager and every company across the world, for free, forever, for both sides. Hiring platforms have been built before. We have not seen one from a team that promises to keep everything free. This part runs on profiles and logins, and it is being built now.</p>
<div class="hl">
<h3>An engineered process, start to finish</h3>
<p>We designed each step so the hiring manager and the recruiter give the right information once, and so the signal coming back from candidates is clear: candidates go through the job line by line and check yes, I have this, or no, I do not. Pick a side and walk through it.</p>
<p class="ui row"><button type="button" class="btn pri" data-walk="walk-candidate">Watch a candidate apply</button><button type="button" class="btn" data-walk="walk-job">Watch a job get created</button></p>
<ol class="walk" id="walk-candidate" data-title="How a candidate applies">
<li><b>A link arrives</b>You said you are open to work, and your resume matches a job. You get a link. It opens the posting here, in the company's own words.</li>
<li><b>The job, plainly</b>At the top: the company, the job title, the level, the location, and how the pay is structured. Under it, a note from the hiring manager in their own words: who they are, the team, and why they are excited.</li>
<li><b>Yes or no, line by line</b>Every line of the job has a checkbox. Yes, I have this. No, I do not. There are three sets: required qualifications, preferred qualifications, and job fit.</li>
<li><b>The lowest pay you would accept</b>The hiring manager set the pay range. You move one slider to the lowest number you would accept inside it. We do not pin you to a single salary.</li>
<li><b>Say it in your own words</b>Press the microphone and tell the hiring manager anything you want them to know: where you live, what you can do about hybrid work, what balance you need. We keep your words as text, never your voice, because we do not want you to be nervous. This is your cover letter.</li>
<li><b>Apply</b>Your answers go to the hiring team's shared inbox. Your score is flat and simple: seven yes answers out of ten is 70 percent. Nobody is rated on years of experience.</li>
</ol>
<ol class="walk" id="walk-job" data-title="How a hiring manager or recruiter creates a job">
<li><b>Paste the public link</b>Start from the link to the job posting that is already public. Nothing to retype.</li>
<li><b>See the exact search</b>We build a search string from the posting and show it to you before anything is sent. It can never filter on total years of experience or on whether someone is employed right now.</li>
<li><b>Add your own words</b>Press the microphone and say what a candidate should know: what kind of manager you are, the team, your pitch. You can add your company site so the application carries your name.</li>
<li><b>Set the pay range</b>Your range becomes the limits of the candidate's slider. Both sides agree to an open conversation about pay from the first step.</li>
<li><b>Approve and send</b>When you approve the search, everyone who is open to work and whose resume matches gets the link.</li>
<li><b>One shared inbox</b>The hiring manager, the recruiter, and teammates see the same inbox: how many new applicants, and how many yes and no answers each one gave.</li>
<li><b>Our recommendation at the offer</b>The best candidate told you the range they would accept, and it sits inside yours. Give them the top of it.</li>
</ol>
</div>
<div class="grid">%s</div>
</div></section>""" % (
        "".join([
         card("A page for every seat", "<p>Candidates, recruiters, TA operations, hiring managers, and business owners each have a page that says how to do their part well. All of them are open to everyone.</p>"),
         card("A free dashboard for every seat", "<p>Six text files: candidate dash, recruiter dash, work dash, hiring dash, business dash, and a recruiting manager dash. Read them, copy them, change them, deploy your own.</p>"),
         card("One free login", "<p>The same account works across the elevating ecosystem. Your seat is saved with your account.</p>"),
        ]),
        "".join([
         card("Your resume, on your profile", "<p>Add your resume and say whether you are open to work. Get honest feedback on it, with questions built from what it says.</p>"),
         card("A job starts from its public link", "<p>A hiring manager pastes the link to a public job posting. We show the exact search filter we will use, and it can never filter on years of experience or whether you are employed right now.</p>"),
         card("One clean application", "<p>People whose resumes match get a link to one application: the company, the job title, the level, the location, and how the pay is structured at the top, then a yes or no next to each line of the job.</p>"),
         card("Say it in your own words", "<p>A microphone to tell the hiring manager anything you want them to know. We keep your words as text, never your voice, because we do not want you to be nervous.</p>"),
         card("The pay conversation, up front", "<p>A slider where you set the lowest pay you would accept, inside the range for the job. The compensation conversation wastes many people's time. This ends it early.</p>"),
         card("One hiring team", "<p>Hiring managers, recruiters, and teammates work as one hiring team, with a shared inbox for applications.</p>"),
        ]))
    page("solution", "Our solution | humanity.careers", "What humanity.careers offers today, what is planned, and how full transparency and free tools fix the hiring process.", body, "solution")

# ---------------------------------------------------------------- tools
def tools():
    rows = [
     ("LinkedIn", "https://www.linkedin.com/", "The largest professional network. Candidates keep a profile; recruiters search it.", "m", "Free and paid"),
     ("Indeed", "https://www.indeed.com/", "Job search for candidates; job posts and a resume database for employers.", "m", "Free and paid"),
     ("USAJOBS", "https://www.usajobs.gov/", "The U.S. federal government's official job site.", "f", "Free"),
     ("ClearanceJobs", "https://www.clearancejobs.com/", "A career network for people with U.S. security clearances and the employers who hire them.", "m", "Free and paid"),
     ("Wellfound", "https://wellfound.com/", "Startup jobs, with a tracker and job posts for small companies.", "f", "Free plan"),
     ("Zoho Recruit", "https://www.zoho.com/recruit/", "A candidate tracking system for solo recruiters and small teams.", "f", "Free plan"),
     ("Breezy HR", "https://breezy.hr/", "A tracking system that also sends one job out to many job boards.", "f", "Free plan"),
     ("Pin", "https://www.pin.com/", "Search for candidates by describing them in plain words.", "f", "Free plan"),
     ("Juicebox", "https://juicebox.ai/", "Search for candidates by describing them in plain words.", "f", "Free plan"),
     ("hireEZ", "https://hireez.com/", "Sourcing across many sites at once, with outreach, for recruiting teams.", "p", "Paid"),
     ("SeekOut", "https://www.seekout.com/", "Sourcing across many sites at once, for recruiting teams.", "p", "Paid"),
     ("Gem", "https://www.gem.com/", "Sourcing, candidate relationships, and tracking in one, for recruiting teams.", "p", "Paid"),
     ("Calendly", "https://calendly.com/", "A link that lets candidates book a time on your calendar.", "f", "Free plan"),
     ("TestGorilla", "https://www.testgorilla.com/", "Skills tests to send before interviews.", "f", "Free plan"),
     ("Metaview", "https://www.metaview.ai/", "Writes up interview notes so the interviewer can listen.", "f", "Free plan"),
    ]
    ai = [("Claude", "https://claude.ai/"), ("ChatGPT", "https://chatgpt.com/"), ("Gemini", "https://gemini.google.com/"), ("Copilot", "https://copilot.microsoft.com/")]
    body = """<div class="wrap hero small">
<p class="kick">For every seat</p>
<h1>The tools, and what they are for</h1>
<p class="lead">We take no money from any of these and we do not rank them. "Free plan" means the maker offers one. Every free plan has limits, and prices change, so check the maker's own page.</p>
</div>
<section><div class="wrap">
<h2>AI assistants that can run your dashboard</h2>
<p class="sub">Any of these will do. At work, use the one your company approves.</p>
<p class="ui row">%s</p>
</div></section>
<section><div class="wrap">
<h2>Hiring tools</h2>
<div class="tw"><table><thead><tr><th>Tool</th><th>What it is for</th><th>Cost</th></tr></thead><tbody>%s</tbody></table></div>
<p class="hint">Cost labels come from published 2026 reviews of these tools, not from our own testing. Tell us what is wrong or missing with the microphone at the bottom of the page.</p>
</div></section>
<section><div class="wrap">
<h2>Our own free tools</h2>
<div class="grid">%s</div>
</div></section>""" % (
        "".join('<a class="btn" href="%s">%s</a>' % (u, n) for n, u in ai),
        "".join('<tr><td><a href="%s">%s</a></td><td>%s</td><td><span class="tag %s">%s</span></td></tr>' % (u, n, d, c, l) for n, u, d, c, l in rows),
        "".join(card("The %s" % s[5], '<p>%s</p><p class="row"><a class="btn" href="../%s/">Get it</a><a class="btn" href="../dash/%s">Read the text</a></p>' % (s[6], s[2], s[4])) for s in SEATS))
    page("tools", "Tools | humanity.careers", "The hiring tools candidates and recruiters use, what each is for, which have free plans, and the free dashboards from humanity.careers.", body, "tools")

if __name__ == "__main__":
    landing(); candidates(); recruiters(); operations(); managers(); owners(); solution(); tools()
