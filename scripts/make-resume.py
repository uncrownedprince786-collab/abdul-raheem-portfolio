"""Generates public/Abdul-Raheem-Resume.pdf.

Run from the repo root:  python scripts/make-resume.py
Needs: pip install reportlab
Edit the copy below and re-run to update the downloadable CV on the site.
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                                Spacer, Table, TableStyle, KeepTogether)

OUT = "public/Abdul-Raheem-Resume.pdf"

NAVY = colors.HexColor("#102A43")
GREY = colors.HexColor("#4A5B6E")
RULE = colors.HexColor("#C8D3DF")
GOLD = colors.HexColor("#B9873F")

name_s = ParagraphStyle("name", fontName="Helvetica-Bold", fontSize=21,
                        textColor=NAVY, leading=24, spaceAfter=2)
role_s = ParagraphStyle("role", fontName="Helvetica", fontSize=11.2,
                        textColor=GOLD, leading=14, spaceAfter=5)
meta_s = ParagraphStyle("meta", fontName="Helvetica", fontSize=8.6,
                        textColor=GREY, leading=12.5)
h2_s   = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=10,
                        textColor=NAVY, leading=12, spaceBefore=9, spaceAfter=3)
body_s = ParagraphStyle("body", fontName="Helvetica", fontSize=9.1,
                        textColor=colors.HexColor("#22313F"), leading=12.6,
                        spaceAfter=2)
job_s  = ParagraphStyle("job", fontName="Helvetica-Bold", fontSize=9.8,
                        textColor=NAVY, leading=12.5)
when_s = ParagraphStyle("when", fontName="Helvetica", fontSize=8.5,
                        textColor=GREY, leading=12.5, alignment=2)
bul_s  = ParagraphStyle("bul", fontName="Helvetica", fontSize=9.1,
                        textColor=colors.HexColor("#22313F"), leading=12.4,
                        leftIndent=9, bulletIndent=0, spaceAfter=1.2)

doc = BaseDocTemplate(OUT, pagesize=A4,
                      leftMargin=16*mm, rightMargin=16*mm,
                      topMargin=13*mm, bottomMargin=13*mm,
                      title="Abdul Raheem - Technical Project Manager & Product Architect",
                      author="Abdul Raheem")
doc.addPageTemplates([PageTemplate(id="p", frames=[
    Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="f")])])

S = []
def rule():
    t = Table([[""]], colWidths=[doc.width], rowHeights=[0.7])
    t.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), RULE)]))
    return t

def h2(txt):
    return KeepTogether([Paragraph(txt.upper(), h2_s), rule(), Spacer(1, 4)])

def job(title, org, when, place):
    t = Table([[Paragraph(f"{title} &nbsp;&bull;&nbsp; {org}", job_s),
                Paragraph(when, when_s)]],
              colWidths=[doc.width*0.70, doc.width*0.30])
    t.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "TOP"),
                           ("LEFTPADDING", (0,0), (-1,-1), 0),
                           ("RIGHTPADDING", (0,0), (-1,-1), 0),
                           ("TOPPADDING", (0,0), (-1,-1), 0),
                           ("BOTTOMPADDING", (0,0), (-1,-1), 1)]))
    out = [t]
    if place:
        out.append(Paragraph(place, meta_s))
    out.append(Spacer(1, 2.5))
    return out

def bullets(items):
    return [Paragraph(i, bul_s, bulletText="\u2022") for i in items]

S.append(Paragraph("Abdul Raheem", name_s))
S.append(Paragraph("Technical Project Manager &nbsp;&bull;&nbsp; Product Architect", role_s))
S.append(Paragraph(
    "+92 331 6693499 &nbsp;|&nbsp; contactabdulraheem@gmail.com<br/>"
    "linkedin.com/in/abdul-raheem-3489b3107 &nbsp;|&nbsp; abdulraheem-pm.vercel.app<br/>"
    "Open to remote roles worldwide &nbsp;|&nbsp; open to relocation", meta_s))
S.append(Spacer(1, 7))

S.append(h2("Profile"))
S.append(Paragraph(
    "Technical Project Manager and Product Architect with 8 years delivering web, mobile, SaaS "
    "and e-commerce products for international clients. I run requirement-gathering sessions with "
    "clients, turn what they say into user flows and approved mockups, then own the build plan that "
    "turns those designs into shipped functionality. Increasingly that includes agentic automation "
    "and AI-integrated applications. Started in QA, so release quality is built into how I plan, "
    "not inspected at the end.", body_s))

S.append(h2("Core skills"))
S.append(Paragraph(
    "Product Architecture &bull; Technical Project Management &bull; Requirements Gathering &amp; Analysis "
    "&bull; Product Management &bull; Agentic AI &bull; AI Agents &bull; AI-Integrated Application Delivery "
    "&bull; Agile &amp; Scrum (Scrum Master) &bull; Sprint Planning &amp; Backlog Management &bull; "
    "Wireframing &amp; Prototyping &bull; QA Strategy &amp; UAT &bull; Release Management &bull; "
    "Stakeholder &amp; Client Management &bull; Business Process Automation &bull; "
    "Cross-functional Team Leadership &bull; SDLC", body_s))

S.append(h2("Experience"))

S += job("Scrum Master &amp; Product Architect", "DG Group",
         "Aug 2025 &ndash; Present", "Sialkot, Pakistan &bull; Hybrid")
S += bullets([
 "Act as Product Architect on client engagements: run requirement-gathering sessions, translate them "
 "into user flows, mockups and testable specs, and take designs through client approval before "
 "production code starts.",
 "Own the build plan that turns approved mockups into working functionality, feature by feature, so "
 "delivered scope matches signed-off scope.",
 "Design and deliver AI inside client products &mdash; multi-step agentic workflows that decide and call "
 "the right tools, in-product assistants, and automations that replace manual triage.",
 "Run sprint planning, daily stand-ups, reviews and retrospectives; own the team's Jira board, sequence "
 "work around cross-team dependencies and remove blockers.",
])
S.append(Spacer(1, 5))

S += job("Product Manager &amp; QA Lead", "Braincell",
         "Aug 2024 &ndash; Jul 2025", "Saudi Arabia &bull; Fully remote")
S += bullets([
 "Owned delivery priorities across development and QA for a Saudi software company, keeping both teams "
 "aligned on requirements and sprint goals.",
 "Reworked the QA workflow and test process so defects were caught before release, supporting more "
 "reliable releases.",
 "Identified workflow bottlenecks between development and QA and fixed the hand-offs, shortening "
 "development cycles.",
 "Ran daily Scrum, sprint planning and retrospectives; tracked commitments and backlog progress in YouTrack.",
])
S.append(Spacer(1, 5))

S += job("Project Manager", "Karigar Web Solutions",
         "Aug 2020 &ndash; Jul 2024", "Sialkot, Pakistan &bull; On-site")
S += bullets([
 "Managed 50+ international client projects across web platforms, mobile apps, Chrome extensions and "
 "AI applications.",
 "Product Architect on the Shorex recycling logistics platform: ran client discovery, designed "
 "role-based mockups and flows for customers, drivers and warehouse teams, took them through approval, "
 "then delivered mobile apps plus admin dashboards with role-based access, rollout and post-launch support.",
 "Delivered an end-to-end SaaS property rental platform for a Saudi client valued at over $50,000, "
 "shipping a working MVP in six months.",
 "Collaborated with a 20-member cross-functional team of developers, designers and QA engineers to "
 "manage progress, resolve blockers and maintain visibility.",
 "Introduced structured Agile Scrum practices, improving team coordination and making delivery more predictable.",
 "Awarded a Best Performance Certificate for delivering complex client solutions under tight timelines.",
])
S.append(Spacer(1, 5))

S += job("Project Manager", "TechnoSofts",
         "Jan 2019 &ndash; Jul 2020", "Sialkot, Pakistan &bull; On-site")
S += bullets([
 "Joined in QA, focused on software quality, testing and catching issues before delivery; progressed "
 "into project management.",
 "Managed delivery of 10+ custom WordPress e-commerce layouts and backend solutions for international "
 "clients, from discovery through development, testing and deployment.",
 "Maintained project visibility through backlog management, milestone tracking and regular client demos.",
])

S.append(h2("Selected projects"))
S += bullets([
 "<b>Shorex Recycling Platform</b> (Karigar Web Solutions) &mdash; Product Architect and delivery lead. "
 "Client discovery through role-based mockups and approval to shipped mobile apps and admin dashboards.",
 "<b>SaaS Property Rental Platform</b> &mdash; $50,000+ end-to-end build for a Saudi client, covering "
 "billing, user management, payments and analytics.",
 "<b>Doubdt Mind Educational Platform</b> &mdash; multi-role platform (Laravel backend, React admin panel); "
 "defined roles, permissions and core learning flows across a distributed team.",
])

S.append(h2("Products built and shipped"))
S.append(Paragraph(
    "Self-directed products, built with the help of AI and held to the same code review and testing "
    "standard as client work.", body_s))
S += bullets([
 "<b>Fletch</b> &mdash; free Windows download manager; multi-connection downloads with adaptive "
 "segmentation, server back-off handling and crash-safe resume.",
 "<b>Freelance Copilot</b> &mdash; agentic workflow that gathers, scores and ranks Upwork and Freelancer jobs.",
 "<b>AI Hackathons</b> &mdash; live directory tracking 117 hackathons and $3.67M in prize value.",
 "<b>Ace the PMP</b> &mdash; free adaptive prep platform for the 2026 PMP exam.",
])

S.append(h2("Tools"))
S.append(Paragraph("Jira &bull; Azure DevOps &bull; YouTrack &bull; Confluence &bull; Trello &bull; Slack", body_s))

S.append(h2("Certifications"))
S.append(Paragraph("Scrum Master &mdash; APMG International &nbsp;&bull;&nbsp; "
                   "Google Project Management &nbsp;&bull;&nbsp; "
                   "Best Performance Certificate &mdash; Karigar Web Solutions", body_s))

S.append(h2("Education"))
S += job("Software Engineering, Information Technology", "Superior College",
         "Aug 2014 &ndash; Dec 2018", None)

doc.build(S)
print("built", OUT)
