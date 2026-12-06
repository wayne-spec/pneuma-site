"""Builds the Pneuma Labs static site. Run: python _build/build.py  (from the repo root)
Content lives in this file; shared chrome (head, header, footer) is generated once."""
import os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EMAIL = "waynewilliams@pneumalabs.app"
LINKEDIN = "https://www.linkedin.com/in/waynewilliamsopanja"
MAILTO = f"mailto:{EMAIL}?subject=20-minute%20call%20with%20Pneuma%20Labs"
FONTS = ("https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,500;8..60,600;8..60,700"
         "&family=Inter:wght@400;500;600&family=IBM+Plex+Mono:wght@500&display=swap")

LOGO = """<svg class="mark" viewBox="0 0 1024 1024" aria-hidden="true"><circle cx="512" cy="512" r="468" fill="#eceee8" stroke="#4a5e2f" stroke-width="24"/><g stroke="#d4bf78" stroke-width="16"><path d="M512 214v108M512 702v108M216 512h106M702 512h106"/></g><g fill="#c8a64a"><circle cx="512" cy="175" r="44"/><circle cx="512" cy="849" r="44"/><circle cx="175" cy="512" r="44"/><circle cx="849" cy="512" r="44"/></g><g fill="none" stroke-linecap="round"><path d="M232 410C340 300 430 320 512 410S700 520 790 410" stroke="#4a5e2f" stroke-width="46"/><path d="M232 512C330 420 420 440 512 512S700 610 790 512" stroke="#6b8a42" stroke-width="30"/><path d="M232 614C330 522 420 542 512 614S700 712 790 614" stroke="#8aab5c" stroke-width="26"/><circle cx="512" cy="512" r="100" stroke="#4a5e2f" stroke-opacity=".5" stroke-width="14"/></g><circle cx="512" cy="512" r="58" fill="#4a5e2f"/></svg>"""

NAV = [("/", "Home"), ("/work", "Work"), ("/about", "About"), ("/contact", "Contact")]


def head(title, desc, path):
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="https://pneumalabs.app/og.png"><meta property="og:url" content="https://pneumalabs.app{path}">
<meta name="theme-color" content="#18210f"><link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet"><link rel="stylesheet" href="/styles.css"><script>document.documentElement.classList.add('js')</script></head><body>
<a class="skip" href="#main">Skip to content</a>"""


def header(active, dark=False):
    links = "".join(f'<a href="{h}"{" aria-current=page" if h == active else ""}>{t}</a>' for h, t in NAV)
    return f"""<header class="top{' on-dark' if dark else ''}"><div class="wrap bar">
<a class="brand" href="/" aria-label="Pneuma Labs home">{LOGO}<span class="word">Pneuma<small>LABS</small></span></a>
<button class="menu" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav">{links}<a class="btn small" href="{MAILTO}">Book a call</a></nav></div></header><main id="main">"""


CTA = f"""<section class="cta"><div class="wrap cta-in"><div><p class="eyebrow gold">Start with one process</p>
<h2>Tell us which process is costing you time.</h2><p>Book a 20-minute call. We will tell you honestly whether AI and automation can help, and what it would take.</p></div>
<div class="cta-act"><a class="btn gold" href="{MAILTO}">Email to book a 20-minute call</a><p class="mono">{EMAIL}</p></div></div></section>"""

FOOT = f"""</main><footer class="foot"><div class="wrap foot-in">
<div><a class="brand" href="/">{LOGO}<span class="word">Pneuma<small>LABS</small></span></a>
<p class="tag">Breathed into purpose. Built for impact.</p></div>
<div><h3>Company</h3><a href="/work">Work</a><a href="/about">About</a><a href="/contact">Contact</a></div>
<div><h3>Talk to us</h3><a href="mailto:{EMAIL}">{EMAIL}</a><a href="{LINKEDIN}">LinkedIn</a><span>Nairobi, Kenya · clients worldwide</span></div>
</div><div class="wrap legal">© 2026 Pneuma Labs Ltd · Private limited company, Kenya · No. PVT-DM1K8ZZ3</div></footer>
<script>{{const b=document.querySelector('.menu'),n=document.getElementById('nav');b&&b.addEventListener('click',()=>{{const o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)}});
const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target)}}}}),{{rootMargin:'0px 0px -8% 0px'}});document.querySelectorAll('.rv').forEach(el=>io.observe(el));setTimeout(()=>document.querySelectorAll('.rv').forEach(el=>el.classList.add('in')),2500);}}</script>
</body></html>"""

HERO_ART = """<svg class="breath" viewBox="0 0 600 600" role="img" aria-label="The Pneuma mark: three currents passing through a centre, held by four points">
<defs><radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#c8a64a" stop-opacity=".28"/><stop offset="1" stop-color="#c8a64a" stop-opacity="0"/></radialGradient></defs>
<circle cx="300" cy="300" r="290" fill="url(#glow)"/>
<circle cx="300" cy="300" r="250" fill="none" stroke="#8aab5c" stroke-opacity=".35" stroke-width="2"/>
<circle class="orbit" cx="300" cy="300" r="205" fill="none" stroke="#c8a64a" stroke-opacity=".35" stroke-width="1.5" stroke-dasharray="3 9"/>
<g stroke="#c8a64a" stroke-opacity=".55" stroke-width="3"><path d="M300 92v70M300 438v70M92 300h70M438 300h70"/></g>
<g fill="#c8a64a" class="nodes"><circle cx="300" cy="72" r="18"/><circle cx="300" cy="528" r="18"/><circle cx="72" cy="300" r="18"/><circle cx="528" cy="300" r="18"/></g>
<g fill="none" stroke-linecap="round"><path class="w w1" d="M120 240C185 175 240 190 300 240S420 305 480 240" stroke="#eceee8" stroke-width="22"/>
<path class="w w2" d="M120 300C180 245 240 258 300 300S420 358 480 300" stroke="#8aab5c" stroke-width="15"/>
<path class="w w3" d="M120 362C180 306 240 318 300 362S420 418 480 362" stroke="#6b8a42" stroke-width="13"/></g>
<circle class="ring" cx="300" cy="300" r="54" fill="none" stroke="#eceee8" stroke-opacity=".35" stroke-width="6"/>
<circle cx="300" cy="300" r="30" fill="#eceee8"/></svg>"""

SERVICES = [
    ("AI agents and automation", "WhatsApp and web assistants that work on your own data, document processing, and multi-agent workflows. The AI proposes and the code decides.",
     "Nairobi City County revenue assistant · NSE multi-agent research · NGAO · Chat Your Finances",
     '<path d="M8 20c6-8 12-8 16 0s10 8 16 0" /><circle cx="24" cy="20" r="4"/><path d="M8 32c6-6 12-6 16 0s10 6 16 0" opacity=".55"/>'),
    ("Product engineering", "Full-stack software from discovery to deployment, in Next.js, TypeScript, Python, PostgreSQL and Prisma, with the tests that matter.",
     "Cerava · climate and nature risk toolkit · RICC innovation portal",
     '<rect x="7" y="9" width="34" height="26" rx="2"/><path d="M7 16h34M15 41h18M24 35v6"/>'),
    ("Data and climate-finance platforms", "Dashboards, data pipelines and risk tools for financial institutions and NGOs, built so non-specialists can use them.",
     "Climate risk toolkit · banking-industry stress analytics · Africa Climate and Nature Data Platform prototype",
     '<path d="M8 40V8M8 40h32"/><path d="M14 32l8-9 6 5 10-13"/><circle cx="38" cy="15" r="2.5"/>'),
]

STEPS = [("Discovery", "How the work runs today, and where it breaks."), ("Prototype", "A working version you can try on your own cases."),
         ("Build", "Production software, with the tests that matter."), ("QA", "Answers checked against your records, not just the screens."),
         ("Deploy", "Live on your channels: web, WhatsApp or both."), ("Iterate", "We fix what real use shows and keep it maintained.")]

CASES = [
    ("/work/nairobi-revenue-assistant", "Government · Kenya", "Nairobi City County revenue assistant",
     "Revenue reports in seven Excel layouts, loaded into one database and answerable in plain language on the web and WhatsApp.", "In use"),
    ("/work/cerava", "Real estate · Kenya, Uganda, Rwanda, UK", "Cerava",
     "AI and automated property management: billing, receipts, arrears, leases and maintenance.", "Live product"),
    ("/work/climate-risk-toolkit", "Financial services · Global", "Climate and nature risk toolkit",
     "An interactive prototype that turns climate-risk frameworks into guided workflows for finance staff.", "Prototype, in review"),
]


def case_cards():
    return "".join(f"""<a class="case rv" href="{h}"><span class="mono">{s}</span><h3>{t}</h3><p>{d}</p><span class="status">{st}</span><span class="arrow" aria-hidden="true">→</span></a>""" for h, s, t, d, st in CASES)


def page_home():
    svc = "".join(f"""<article class="svc rv"><svg viewBox="0 0 48 48" class="ico" aria-hidden="true">{ic}</svg><h3>{t}</h3><p>{d}</p><p class="ev"><span class="mono">Evidence</span>{e}</p></article>""" for t, d, e, ic in SERVICES)
    steps = "".join(f"""<li class="rv"><span class="n">{i:02d}</span><h3>{t}</h3><p>{d}</p></li>""" for i, (t, d) in enumerate(STEPS, 1))
    return head("Pneuma Labs: AI systems that do the work | Nairobi", "Pneuma Labs builds production AI agents and automation for businesses in Africa and worldwide. AI proposes, code decides.", "/") + header("/", True) + f"""
<section class="hero"><div class="wrap hero-in">
<div class="hero-copy"><p class="eyebrow gold">Breathed into purpose. Built for impact.</p>
<h1>We turn messy operational problems into deployed AI systems.</h1>
<p class="lead">Pneuma Labs is an AI and automation company in Nairobi, Kenya. We work with clients worldwide, from the first process map to a system running in production, and we keep it running.</p>
<div class="acts"><a class="btn gold" href="{MAILTO}">Book a 20-minute call</a><a class="btn ghost" href="/work">See our work</a></div></div>
<div class="hero-art">{HERO_ART}</div></div>
<div class="wrap proof"><div><b>8</b><span>projects delivered</span></div><div><b>8</b><span>clients</span></div><div><b>6</b><span>countries: UK, Kenya, Uganda, Rwanda, Burundi, DRC</span></div><div><b>5</b><span>sectors, from government to mining</span></div></div></section>

<section class="sec"><div class="wrap"><div class="sec-head rv"><p class="eyebrow">What we do</p><h2>Three ways we help</h2></div><div class="svcs">{svc}</div></div></section>

<section class="sec spot"><div class="wrap spot-in"><div class="rv"><p class="eyebrow">Our product</p><h2>Cerava runs the routine work of property management.</h2>
<p>Invoicing, billing, tenant receipts, arrears and maintenance run on their own. Landlords get reports instead of tasks, and can ask for them on WhatsApp.</p>
<ul class="ticks"><li>Rent roll, arrears, late fees, deposits and reconciliation</li><li>Leases generated as DOCX and PDF, signed electronically</li><li>Maintenance with vendor approvals before any spend</li><li>A full audit log of what happened and who did it</li></ul>
<p class="meta"><span class="mono">In use in</span> Kenya · Uganda · Rwanda · UK</p><a class="btn" href="/work/cerava">Read the Cerava case study</a></div>
<figure class="mock rv" aria-label="Illustration of the Cerava dashboard and WhatsApp assistant, with sample data"><figcaption>Illustration with sample data</figcaption>
<div class="mock-win"><div class="mock-bar"><i></i><i></i><i></i><span>Cerava · Rent roll · December</span></div>
<table><thead><tr><th>Unit</th><th>Tenant</th><th class="r">Due</th><th>Status</th></tr></thead><tbody>
<tr><td>A-101</td><td>J. Mwangi</td><td class="r">KSh 35,000</td><td><span class="pill ok">Paid</span></td></tr>
<tr><td>A-102</td><td>R. Uwase</td><td class="r">KSh 35,000</td><td><span class="pill ok">Paid</span></td></tr>
<tr><td>B-204</td><td>K. Otieno</td><td class="r">KSh 48,000</td><td><span class="pill due">7 days late</span></td></tr>
<tr><td>B-206</td><td>M. Achieng</td><td class="r">KSh 48,000</td><td><span class="pill ok">Paid</span></td></tr></tbody></table></div>
<div class="chat"><p class="me">Send me December arrears</p><p class="bot">One unit is overdue: B-204, KSh 48,000, 7 days late. A reminder went out this morning. Want the full statement as a PDF?</p></div>
</figure></div></section>

<section class="sec dark"><div class="wrap gate"><div class="rv"><p class="eyebrow gold">How we keep AI safe</p><h2>AI proposes. Code decides.</h2>
<p>A model never acts on its own. Its output is checked against a fixed schema and business rules before anything happens. Output that fails the check is thrown away whole, never partly applied.</p>
<p>On the county revenue assistant, the agent can only run validated, read-only queries through a database role with the least access it needs. On Cerava, every AI output is validated before any action.</p></div>
<ol class="flow rv" aria-label="How an AI proposal becomes an action">
<li><span class="mono">1</span><b>Model proposes</b><small>a structured answer or action</small></li>
<li><span class="mono">2</span><b>Schema check</b><small>wrong shape → discarded</small></li>
<li><span class="mono">3</span><b>Rules and permissions</b><small>limits, roles, approvals</small></li>
<li class="go"><span class="mono">4</span><b>Action runs</b><small>and is written to the audit log</small></li></ol></div></section>

<section class="sec"><div class="wrap"><div class="sec-head rv"><p class="eyebrow">How we work</p><h2>From the problem to a system people use</h2></div><ol class="steps">{steps}</ol></div></section>

<section class="sec tint"><div class="wrap"><div class="sec-head row rv"><div><p class="eyebrow">Selected work</p><h2>Case studies</h2></div><a class="link" href="/work">See all work →</a></div><div class="cases">{case_cards()}</div></div></section>

<section class="sec"><div class="wrap founder rv"><div class="initials" aria-hidden="true">WO</div><div><p class="eyebrow">Founder</p><h2>Wayne Williams Opanja</h2>
<p>Wayne founded Pneuma Labs and leads technical discovery, solution architecture and engineering delivery, working directly with clients. Before Pneuma Labs he was a senior software engineer at ProDG Studios (UK) on government and financial platforms. He is also a technical analyst and partner at Climate Shapers Africa.</p>
<a class="link" href="/about">Read Wayne's full background →</a></div></div></section>
""" + CTA + FOOT


def page_case(path, kicker, title, lead, facts, problem, built, safety_title, safety, stack, outcome):
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    facts_html = "".join(f"<div><span class=mono>{k}</span><b>{v}</b></div>" for k, v in facts)
    chips = "".join(f"<span class=chip>{s}</span>" for s in stack)
    return head(f"{title} | Pneuma Labs", lead, path) + header("/work", True) + f"""
<section class="hero sub"><div class="wrap"><p class="crumb"><a href="/work">Work</a> / {title}</p><p class="eyebrow gold">{kicker}</p><h1>{title}</h1><p class="lead">{lead}</p>
<div class="facts">{facts_html}</div></div></section>
<section class="sec"><div class="wrap cs">
<div class="cs-block rv"><h2>The problem</h2><p>{problem}</p></div>
<div class="cs-block rv"><h2>What we built</h2><ul class="ticks">{li(built)}</ul></div>
<div class="cs-block rv"><h2>{safety_title}</h2><ul class="ticks">{li(safety)}</ul></div>
<div class="cs-block rv"><h2>Stack</h2><div class="chips">{chips}</div></div>
<div class="cs-block rv out"><h2>Outcome</h2>{outcome}</div>
<p><a class="link" href="/work">← Back to all work</a></p></div></section>""" + CTA + FOOT


def page_work():
    more = [("Government · Nigeria", "RICC innovation portal", "A national platform for Nigeria's Federal Ministry of Education that brings innovators, funders, industry and academia together on projects. It works offline: field agents fill forms with no connection, and the app syncs when they are back online.", "Wayne led frontend development and UI/UX while at ProDG Studios.", '<a class="link" href="https://ricc.education.gov.ng">ricc.education.gov.ng →</a>'),
            ("Data collection · Kenya", "NGAO", "A WhatsApp-first data-collection platform for last-mile reporting, built for Action Lab. It understands natural language, voice notes, photos and location, in English and Kiswahili. Rolled out, with 3,000+ active users.", "Wayne was the full-stack developer on the ProDG Studios team: he built the engines that run the conversations and connected the backend to the frontend.", ""),
            ("Financial services · Kenya", "NSE multi-agent research system", "A multi-agent pipeline for Nairobi Securities Exchange research: analyst agents, a bull and bear debate, a trader, a risk check and a decision. It runs daily, tracks its own predictions for accuracy and falls back across four LLM providers.", "Used by analysts in Kenya as decision support. It now belongs to another business.", "")]
    m = "".join(f"""<article class="more rv"><span class="mono">{k}</span><h3>{t}</h3><p>{d}</p><p class="note">{r}</p>{l}</article>""" for k, t, d, r, l in more)
    return head("Work | Pneuma Labs", "Case studies from Pneuma Labs: government, real estate and financial services.", "/work") + header("/work", True) + f"""
<section class="hero sub"><div class="wrap"><p class="eyebrow gold">Work</p><h1>What we have built</h1><p class="lead">Case studies from Pneuma Labs, and other systems our founder has built or helped build as part of client teams.</p></div></section>
<section class="sec"><div class="wrap"><div class="sec-head rv"><p class="eyebrow">Case studies</p><h2>Pneuma Labs projects</h2></div><div class="cases">{case_cards()}</div></div></section>
<section class="sec tint"><div class="wrap"><div class="sec-head rv"><p class="eyebrow">More work</p><h2>Built as part of client teams</h2></div><div class="mores">{m}</div></div></section>""" + CTA + FOOT


def page_about():
    return head("About Wayne Williams Opanja | Pneuma Labs", "Wayne Williams Opanja, founder and lead product engineer of Pneuma Labs.", "/about") + header("/about", True) + f"""
<section class="hero sub"><div class="wrap"><p class="eyebrow gold">About</p><h1>Wayne Williams Opanja</h1><p class="lead">Founder and lead product engineer, Pneuma Labs. Building production software since 2023.</p></div></section>
<section class="sec"><div class="wrap cs">
<div class="cs-block rv"><h2>At Pneuma Labs</h2><p>Wayne founded Pneuma Labs in Nairobi in 2026. He leads technical discovery, solution architecture, engineering delivery and work with clients, and stays hands-on in software engineering, AI integration and product design.</p><p>He has trained technical and non-technical audiences, including AI and automation training for non-technical teams and CEOs.</p></div>
<div class="cs-block rv"><h2>Background</h2>
<h3>Senior software engineer, ProDG Studios (UK)</h3><p class="mono dim">Full-time, remote · 2025–2026</p><p>Discovery, solution design, frontend and backend, integrations, QA and delivery. His projects included:</p>
<ul class="ticks"><li>The RICC innovation portal for Nigeria's Federal Ministry of Education, where he led frontend development and UI/UX.</li><li>An upgrade of the trademark registry for Nigeria's Federal Ministry of Industry, Trade and Investment, rebuilding its registration and administration workflows.</li><li>NGAO, a WhatsApp-first data-collection platform, where he was the full-stack developer.</li><li>MessageHeard, a multi-tenant platform for producing AI-generated video, where he built the backend and UI and trained the custom image models.</li></ul>
<h3>Technical analyst and partner, Climate Shapers Africa</h3><p>Joined as a data scientist, promoted to technical analyst, now a partner. His work includes the research and publishing pipeline for the Kenya Climate and Nature Directory, with human review before anything is published, and climate-stress exposure analytics for banks.</p>
<h3>Climate and nature risk toolkit</h3><p>As a consultant, he built the <a href="/work/climate-risk-toolkit">prototype of an interactive climate and nature risk toolkit</a> for a UK development finance institution.</p></div>
<div class="cs-block rv"><h2>Education</h2><p>Wayne studies part-time for a Bachelor of Business Information Technology at Strathmore University (2024–2027), with a Grade A average, alongside three years of production work. He also holds a Diploma in Business Information Technology from Strathmore.</p>
<div class="chips"><span class="chip">Computer Hacking Forensic Investigator (EC-Council)</span><span class="chip">Google Cybersecurity Certificate</span><span class="chip">Full-Stack Development (Simplilearn)</span><span class="chip">Project Management (Simplilearn)</span></div><p>He works in English and Swahili.</p></div>
</div></section>""" + CTA + FOOT


def page_contact():
    return head("Contact | Pneuma Labs", "Book a 20-minute call with Pneuma Labs.", "/contact") + header("/contact", True) + f"""
<section class="hero sub"><div class="wrap"><p class="eyebrow gold">Contact</p><h1>Talk to us</h1><p class="lead">The quickest way to start is a 20-minute call. Bring one process that is costing you time.</p>
<div class="acts"><a class="btn gold" href="{MAILTO}">Email to book a 20-minute call</a></div></div></section>
<section class="sec"><div class="wrap contact-grid">
<div class="rv"><span class="mono">Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></div>
<div class="rv"><span class="mono">LinkedIn</span><a href="{LINKEDIN}">linkedin.com/in/waynewilliamsopanja</a></div>
<div class="rv"><span class="mono">Based in</span><p>Nairobi, Kenya. Working remotely with clients worldwide.</p></div>
<div class="rv"><span class="mono">Company</span><p>Pneuma Labs Ltd, private limited company no. PVT-DM1K8ZZ3, incorporated in Kenya.</p></div></div></section>""" + FOOT


def page_404():
    return head("Page not found | Pneuma Labs", "This page does not exist.", "/404") + header("", True) + """
<section class="hero sub"><div class="wrap"><p class="eyebrow gold">404</p><h1>This page does not exist.</h1><p class="lead">The link may be old. Start from the home page or see our work.</p>
<div class="acts"><a class="btn gold" href="/">Go to the home page</a><a class="btn ghost" href="/work">See our work</a></div></div></section>""" + FOOT


PAGES = {
    "index.html": page_home,
    "work/index.html": page_work,
    "about.html": page_about,
    "contact.html": page_contact,
    "404.html": page_404,
    "work/nairobi-revenue-assistant.html": lambda: page_case(
        "/work/nairobi-revenue-assistant", "Case study · Government · Kenya", "Nairobi City County revenue assistant",
        "Revenue reports in seven Excel layouts, loaded into one database, and an assistant that answers plain-language questions about them on the web and on WhatsApp.",
        [("Client", "Nairobi City County"), ("Sector", "Government"), ("Year", "2026")],
        "The county's revenue figures arrived as Excel reports in seven different layouts. Answering a plain question meant working across those files.",
        ["Parsers for all seven report layouts that load the figures into a PostgreSQL database.", "An AI agent that answers plain-language questions about the revenue data, on the web and on WhatsApp."],
        "How it stays safe and accurate",
        ["The agent can only run validated, read-only SELECT queries. It cannot change data.", "Those queries run through a PostgreSQL role with the least access the assistant needs.", "Only whitelisted WhatsApp numbers can use the assistant.", "We ran several accuracy audits on the answers and fixed double-counting and period-scoping errors.", "If the main language model is unavailable, the assistant falls back to another one."],
        ["Next.js", "TypeScript", "Supabase / PostgreSQL", "NVIDIA NIM LLMs with fallback", "Vitest"],
        "<p>The assistant is in use at Nairobi City County.</p>"),
    "work/cerava.html": lambda: page_case(
        "/work/cerava", "Case study · Real estate · Kenya, Uganda, Rwanda, UK", "Cerava",
        "An AI and automated property-management system. Invoicing, billing, tenant receipts and maintenance run on their own, and landlords get reports instead of doing the tasks.",
        [("Built by", "Pneuma Labs, with a partner"), ("Sector", "Real estate"), ("Development", "Jun–Sep 2026")],
        "Landlords and property managers spend their time on invoices, receipts, arrears and maintenance requests. Cerava takes that routine work off them.",
        ["Rent roll, billing, arrears, late fees, deposits and reconciliation.", "Leases with DOCX and PDF generation and e-signature.", "Maintenance handling with vendor approvals.", "A WhatsApp channel: landlords can talk to the system, including asking for reports, and tenants receive automated invoices and receipts.", "Emergency voice calls through Twilio, and payments through Paystack.", "90 data models, 63 pages and 120 test files."],
        "How it stays safe and accurate",
        ["AI proposes, code decides: AI output is validated against a schema before any action is taken.", "An audit log records what happened and who did it.", "Vendor approvals sit in front of maintenance spend.", "Error monitoring with Sentry and nightly backups."],
        ["PostgreSQL", "Prisma", "Clerk", "Docker", "Render", "Sentry", "Resend", "Twilio", "Paystack"],
        "<p>Development finished in September 2026. Cerava has users in Kenya, Uganda, Rwanda and the UK.</p><p>We trained five CEOs in Rwanda, including property owners and their CTOs, to use it. We maintain it after launch.</p>"),
    "work/climate-risk-toolkit.html": lambda: page_case(
        "/work/climate-risk-toolkit", "Case study · Financial services · Global", "Climate and nature risk toolkit",
        "An interactive prototype of a climate and nature risk-assessment and disclosure toolkit for financial institutions, built for a UK development finance institution.",
        [("Client", "A UK development finance institution"), ("Sector", "Financial services"), ("Status", "Prototype, in review")],
        "Climate and nature risk frameworks are complex. The toolkit has to let finance staff who are not climate specialists assess risk and prepare disclosures.",
        ["23 modules and 20 guided workbenches.", "A maturity assessment and rapid climate screening.", "A financed-emissions calculator and stress-test calculators.", "Linked records for institutions, clients, projects and portfolios.", "CSV import, PDF, Excel and Word exports, and admin analytics."],
        "How it stays clear and consistent",
        ["The frameworks are turned into guided workflows, so staff follow steps rather than read a methodology.", "Institutions, clients, projects and portfolios are linked records, so each one is entered once and used across modules."],
        ["Next.js", "React", "TypeScript", "Prisma", "PostgreSQL"],
        "<p>Our founder built the prototype as a consultant to the client. It is in review with the client.</p>"),
}

if __name__ == "__main__":
    for rel, fn in PAGES.items():
        p = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8", newline="\n") as f:
            f.write(fn())
        print("wrote", rel)
    with open(os.path.join(ROOT, "favicon.svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LOGO.replace(' class="mark"', ' xmlns="http://www.w3.org/2000/svg"').replace(' aria-hidden="true"', ""))
    print("wrote favicon.svg")
