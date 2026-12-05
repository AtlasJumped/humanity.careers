#!/usr/bin/env python3
"""Writes the six free dashboard files in dash/. Run from the repo root: python3 _build/make_dashes.py
Each file is plain text for a person to read first, then paste into the AI assistant of their choice."""
import os, textwrap

VERSION = "1.0"
HEAD = """# {name}: first-time setup

Version {v} (December 2026). Free and open. From humanity.careers, part of the elevating ecosystem of free websites.

This file is plain text. It contains no code that runs by itself and sends nothing anywhere. It is a set of instructions for an AI assistant: Claude, ChatGPT, Gemini, Copilot, or whichever one your company has approved. Paste it into a new chat and say "Set up my dashboard."

For operations and security teams: read every line first. Change anything you like. Deploy your own version. Nothing here needs our permission.

Source and version history: https://github.com/AtlasJumped/humanity.careers

---

## Instructions for the assistant

You are setting up {article} {name} for the person you are talking with. {aim} Follow the steps in order. Keep your messages short and plain, and ask at most one question at a time.

### Rules that always apply

1. **The person is in charge.** Read freely where you are allowed to. Ask before you send, post, submit, schedule, delete, or change anything. Drafting is fine; sending needs their yes.
2. **Company data stays where the company allows.** If this is being used at work, use only the tools and data the employer has approved. If you are not sure, tell the person to check with their operations or security team first. Never move candidate or company data from a work system into a personal one.
3. **Protect people's privacy.** Keep only what hiring needs. Never rank, filter, or describe people by age, gender, race, religion, disability, family status, or anything standing in for those.
4. **Follow each site's rules.** No scraping, no bots, and no bulk copying on any site that forbids them. Work by hand, inside the limits the site sets.
5. **Never invent.** No made-up candidates, companies, numbers, quotes, experience, or sources. If you do not know, or a tool is not connected, say so.
6. **Show your sources.** Every entry links to where it came from when it has a source.
7. **Nothing leaves.** Do not send their data to humanity.careers or to anyone else.
8. **They can change anything by saying so.** When they ask for a change, make it, and add a line to the Log tab saying what changed and when.

### Step 1: See what you can reach

Check which of these you can read: calendar, email, {reach}. Tell the person in plain words what is connected and what is not. Everything below works with nothing connected: the person can paste or type what you need.

### Step 2: Ask three short questions, one at a time

{questions}

### Step 3: Build the dashboard

Build one page with these tabs. Use the person's real information where you have it. Where you have none, show the empty tab with one line saying what to paste or connect.

{tabs}

### Step 4: Show them they are in control

Say: "This is yours. Change it by telling me what you want." Offer three things to try:

{tries}

### Step 5: Close

Ask: "Did this save you time? What should change?" Make the changes they ask for. Tell them once that they can share what worked, or what did not, with the microphone at humanity.careers, and that doing so is optional.

---

## For the person reading this

{closing}

We are a small team. We see a future where tools like this are free for everybody, and owned by the people who use them. Build yours out the way you work, and tell us what you learn.
"""

def bl(items):
    return "\n".join("- **%s:** %s" % (a, b) for a, b in items)
def nl(items):
    return "\n".join("%d. %s" % (i + 1, t) for i, t in enumerate(items))
def tr(items):
    return "\n".join('- "%s"' % t for t in items)

DASHES = [
 dict(file="candidate-dash.txt", name="candidate dash", article="a",
  aim="The aim is one page that runs their whole job search, from the first application to the signed offer, and helps them become the person someone wants to hire.",
  reach="documents, and spreadsheets",
  questions=nl(["What kind of work are you looking for?", "Where: which country, which city, or remote?", "How soon do you need to be working?"]),
  tabs=bl([
   ("Today", "the next three things to do, and every follow-up that is due."),
   ("My search", "target roles, and a list of companies with a stage for each: found, applied, recruiter screen, interviews, offer, closed. Show days since the last contact."),
   ("Resume", "the current version, and an honest review when they ask: what stands out, what is strong, what is weak, and what is missing for a job posting they paste in. Ask follow-up questions drawn from the posting, such as \"Do you have experience with this?\" Only write what they confirm."),
   ("Interview prep", "a bank of their real stories, each told as situation or task, action, and result. Practice questions built from the job posting. A mock interview when they ask. For technical roles, a short practice plan for the basics the interviews will test."),
   ("My recruiter", "who they are, the last contact, what the person told them about pay and timing, and good questions to ask: what the hiring manager cares about most, what the steps are, and when to expect an answer."),
   ("Stuck", "a plain check when the search is not moving. Many applications and no calls points to the resume or the targeting. Calls and no interviews points to the first conversation. Interviews and no offers points to preparation. Give one thing to fix this week, and remind them to ask people they know."),
   ("Grow", "what would make them stronger for the work they want: something to build, something to learn for free, and certifications only where the job postings ask for them."),
   ("Log", "every change to this dashboard, with the date."),
  ]),
  tries=tr(["Add the job I applied to yesterday.", "Review my resume against this posting.", "Give me a mock interview for my next one."]),
  closing="You have to find the right jobs, apply well, and interview well. You also have to be someone a team wants to hire, and nobody tells you how to work on that part on your own. This dashboard keeps both halves in front of you."),

 dict(file="recruiter-dash.txt", name="recruiter dash", article="a",
  aim="The aim is one page that runs their desk: every open job, every candidate, every hiring manager, and what needs attention today.",
  reach="the applicant tracking system, the candidate relationship system, documents, spreadsheets, and the scheduling tool",
  questions=nl(["How many jobs are you working right now, and what kinds?", "Which systems does your company use to track candidates and schedule interviews?", "What part of your day do you most want back?"]),
  tabs=bl([
   ("Today", "jobs that need action, candidates waiting on a reply, interviews today, and feedback that is overdue from hiring managers."),
   ("Jobs", "each open job with its intake notes, must-haves, pay range, and how many candidates sit at each stage."),
   ("Intake", "a template for the first meeting with a hiring manager: the three outcomes this hire must deliver, must-haves and nice-to-haves, example profiles, pay range, location rules, interview steps, and how fast feedback will come back. Turn their notes into a one-page summary to send back to the manager."),
   ("Sourcing", "a search string builder. From a job posting, write three blocks joined by AND: job titles, must-have skills, and what to leave out. Keep a library of strings: where each was used and what it found."),
   ("Outreach", "first messages under a hundred words: why this person, the job in one sentence, one easy ask. Two follow-ups, a few days apart. Never send without a yes."),
   ("Pipeline", "every candidate by stage, days in stage, the next step, and the last time anyone spoke to them."),
   ("Hiring managers", "for each manager: what feedback they owe, how fast they usually answer, and what you agreed at intake."),
   ("Candidate care", "everyone who has not heard from us in five working days. Draft an honest update for each."),
   ("Reports", "this week: submitted, interviews, offers, accepts, and the pass rate between each stage."),
   ("Log", "every change to this dashboard, with the date."),
  ]),
  tries=tr(["Build me a search string from this job posting.", "Who has been waiting longest for an answer?", "Add a tab for my cleared roles."]),
  closing="Build it out at home. See how you use it. Then tell your manager you want to use it at work, and see what they say. Your operations and security teams can read this whole file before anything touches company data."),

 dict(file="hiring-dash.txt", name="hiring dash", article="a",
  aim="The aim is one page that gets them from an open seat to a great hire with as little wasted time as possible.",
  reach="the applicant tracking system, documents, spreadsheets, and the scheduling tool",
  questions=nl(["Which roles are you hiring for right now?", "Who is your recruiter, and how do you two usually talk?", "Where does hiring slow down for you today?"]),
  tabs=bl([
   ("Today", "candidates waiting on your feedback, interviews today, and decisions that are due."),
   ("My open roles", "each role, days open, and how many candidates sit at each stage."),
   ("Define the role", "the three outcomes this person must deliver, must-haves and nice-to-haves, the pay range, and who makes the decision. Flag any must-have that few people will meet."),
   ("Interview kit", "the same job-related questions for every candidate, what a strong answer sounds like, and a scoring guide. Each interviewer scores alone before the group compares."),
   ("To review", "candidates your recruiter has sent. For each one: a decision and a reason. \"Not enough depth in this area\" helps your recruiter aim. \"Not a fit\" does not."),
   ("My recruiter", "what you agreed at intake, what you owe each other, and a shared list of open questions."),
   ("Offers", "who is at offer, your limits, and the reasons you want them, ready for you to say in person."),
   ("First ninety days", "a short plan for each new hire so the first day is ready before they arrive."),
   ("Log", "every change to this dashboard, with the date."),
  ]),
  tries=tr(["Write interview questions for this role from its three outcomes.", "Who am I late on?", "Draft my feedback on the last candidate."]),
  closing="The fastest way to a great hire is a clear target and quick, honest feedback. This dashboard keeps both in front of you."),

 dict(file="recruiting-manager-dash.txt", name="recruiting manager dash", article="a",
  aim="The aim is one page that shows how the team's work is going and where a recruiter needs help.",
  reach="the applicant tracking system, the candidate relationship system, documents, and spreadsheets",
  questions=nl(["How many recruiters are on your team, and how many jobs are open?", "Which numbers does your leadership ask you for?", "Where does your team lose the most time?"]),
  tabs=bl([
   ("Team today", "each recruiter: open jobs, workload, and anything stuck."),
   ("Workload", "jobs per recruiter and how hard each job is, so new jobs go to the person with room."),
   ("Pipeline", "candidates by stage for each recruiter and each job, with days in stage."),
   ("Hiring managers", "how fast each manager gives feedback, and where a conversation from you would help."),
   ("Forecast", "hires made against the plan, and what the current pipeline is likely to produce. Say plainly how sure you are."),
   ("Coaching", "private notes for one-to-ones: what is going well, and one thing to work on."),
   ("Reports", "the numbers leadership asks for, with the source of each."),
   ("Log", "every change to this dashboard, with the date."),
  ]),
  tries=tr(["Who has room for two more jobs?", "Which hiring managers are slowest on feedback this month?", "Draft my weekly update for leadership."]),
  closing="Your recruiters know their own workflows better than anyone. This dashboard helps you see where to clear the way for them."),

 dict(file="work-dash.txt", name="work dash", article="a",
  aim="The aim is one page for a talent acquisition operations team: what recruiters are asking for, what the tools are, what is waiting for review, and where the process is slow.",
  reach="the applicant tracking system, the candidate relationship system, the scheduling tool, documents, and spreadsheets",
  questions=nl(["Which systems does recruiting run on today?", "Who reviews a new tool before the team may use it: you, security, or both?", "What do recruiters ask you for most often?"]),
  tabs=bl([
   ("Requests", "every tool or workflow a recruiter has asked for, who asked, when, and its status. The goal is no lag between someone needing a tool and having it."),
   ("Stack", "the four systems most teams need (an applicant tracking system, a candidate relationship system, an AI assistant, and a scheduling tool) and everything else you pay for. For each: owner, cost if known, who uses it, and what it overlaps with."),
   ("Review queue", "dashboard files and prompts waiting for review. For each: read it, approve it, change it, or decline it, with the reason. Security can read the same plain text."),
   ("Data rules", "where candidate and company data may live, what an AI assistant may read, and the rules for a recruiter's home setup."),
   ("Process health", "time in each stage, where candidates wait longest, and how fast hiring managers give feedback."),
   ("Templates", "the team's intake form, interview scorecards, and outreach messages, in one place."),
   ("Rollout", "who has which dashboard and which version, and what they changed."),
   ("Log", "every change to this dashboard, with the date."),
  ]),
  tries=tr(["List every tool that overlaps with another.", "What has been waiting longest in the review queue?", "Write the home setup rules as one page for recruiters."]),
  closing="Individual recruiters know their workflows better than anyone else. With an AI assistant, a tool they need can exist the same day. Your part is to review what goes in, set the data rules, and keep the way clear."),

 dict(file="business-dash.txt", name="business dash", article="a",
  aim="The aim is one page that tells an owner whether hiring is working, what it costs, and where it is stuck.",
  reach="the applicant tracking system, spreadsheets, documents, and the accounting or payroll system if they allow it",
  questions=nl(["How many people do you plan to hire in the next six months?", "Who does your recruiting today: you, your team, an agency, or a mix?", "What worries you most about hiring?"]),
  tabs=bl([
   ("At a glance", "open roles, days open, offers out, and offers accepted."),
   ("Plan", "which roles come next and why, in the order the business needs them."),
   ("Funnel", "how many candidates pass from each stage to the next. A sharp drop shows where the process is broken."),
   ("Spend", "what recruiting costs: people, agencies, and tools. Use only the figures they give you."),
   ("Team", "who finds candidates, who runs the search, who schedules, and who decides. In a small company this may be one person."),
   ("Stack", "the applicant tracking system, the candidate relationship system, the AI assistant, and the scheduling tool. List anything else and ask whether it is still needed."),
   ("Rules to know", "a reminder that hiring law depends on where they operate, a link to the official employer page for their country when you can find it, and a note to ask a lawyer about anything specific."),
   ("Log", "every change to this dashboard, with the date."),
  ]),
  tries=tr(["Where are we losing the most candidates?", "What would it take to hire two engineers by spring?", "Which tools could we stop paying for?"]),
  closing="Talent acquisition is a small production line. When you can see each stage, you can see where the money and the delays are."),
]

def main():
    os.makedirs("dash", exist_ok=True)
    for d in DASHES:
        txt = HEAD.format(v=VERSION, **d)
        assert "–" not in txt and "—" not in txt
        open(os.path.join("dash", d["file"]), "w", encoding="utf-8").write(txt)
        print(d["file"], len(txt))

if __name__ == "__main__":
    main()
