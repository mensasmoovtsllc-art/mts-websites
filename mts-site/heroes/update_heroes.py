"""New heroes for Home, Responsibility and Contact (15 Dec 2026). Usage: python3 update_heroes.py APP_DIR REPO_DIR"""
import json, re, shutil, sys
from pathlib import Path
app, repo = Path(sys.argv[1]), Path(sys.argv[2])
shutil.copy(repo / "mts-site/heroes/PageHero.tsx", app / "components/PageHero.tsx")

def swap(page, data_var):
    p = app / page; s = p.read_text(encoding="utf-8")
    if "PageHero" in s: return
    s = s.replace('import { Hero } from "@/components/Hero";', 'import { PageHero } from "@/components/PageHero";')
    s, n = re.subn(r"<Hero\s+subtitle=\{hero\.subtitle\}.*?/>",
                   f"<PageHero content={{{{ ...({data_var}.hero as any), ...(hero as any) }}}} backgroundVideo={{heroVideo}} />",
                   s, count=1, flags=re.S)
    assert n == 1, page
    p.write_text(s, encoding="utf-8")

def update(name, hero):
    dp = app / "data" / name; d = json.loads(dp.read_text(encoding="utf-8"))
    d["hero"].update(hero); dp.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

swap("app/page.tsx", "homeData")
update("homeData.json", {
    "eyebrow": "Veteran-owned · North Carolina · Rooted in Ghana",
    "titleLead": "Safe water.", "titleAccent": "Secure systems.",
    "subtitle": "Veteran-owned · North Carolina · Rooted in Ghana", "title": "Safe water. Secure systems.",
    "description": "We are building RAW AERO, solar-powered drinking water from air for schools and clinics in Ghana, and we secure federal systems with hands-on cybersecurity.",
    "primaryCta": {"label": "Discover RAW AERO", "href": "/innovation"},
    "secondaryCta": {"label": "Cybersecurity services", "href": "https://www.mensasmoovts.cloud/cyber/"},
    "facts": [{"label": "RAW AERO", "value": "In testing", "live": True}, {"label": "Pilots", "value": "Ghana, 2027"}, {"label": "Ownership", "value": "Veteran-owned"}],
    "cardTitle": "What we do",
    "cardItems": [
        {"title": "RAW AERO", "text": "Solar-powered drinking water from air for schools, clinics and businesses in Ghana."},
        {"title": "Cybersecurity", "text": "RMF, STIG compliance and Zero Trust support for federal teams."},
        {"title": "SoLiFi", "text": "Solar-powered Li-Fi for rural connectivity, in research and development."},
    ],
})

swap("app/responsibility/page.tsx", "responsibilityData")
update("responsibilityData.json", {
    "eyebrow": "Responsibility",
    "titleLead": "Technology", "titleAccent": "with integrity.",
    "subtitle": "Responsibility", "title": "Technology with integrity.",
    "description": "Safe water for schools, skills and jobs in Ghana, solar-first design, and one rule we hold ourselves to: be honest in the numbers.",
    "primaryCta": {"label": "Host a pilot", "href": "/contact"},
    "secondaryCta": {"label": "See the technology", "href": "/innovation"},
    "cardTitle": "Our commitments",
    "cardItems": [
        {"title": "Free pilot units", "text": "Host schools receive pilot units free of charge during the pilot."},
        {"title": "Local skills and jobs", "text": "Assembly and service planned in Ghana, with local technicians trained."},
        {"title": "Solar first", "text": "Designed to run mainly on daytime solar power."},
        {"title": "Honest in the numbers", "text": "We publish performance figures only after we measure them."},
    ],
})

swap("app/contact/page.tsx", "contactData")
update("contactData.json", {
    "eyebrow": "Contact us",
    "titleLead": "Let's build", "titleAccent": "something that lasts.",
    "subtitle": "Contact us", "title": "Let's build something that lasts.",
    "description": "Host a RAW AERO pilot, partner with us, or bring us in for cybersecurity work. We reply within 1-2 business days.",
    "primaryCta": {"label": "Send a message", "href": "#message"},
    "facts": [{"label": "Reply time", "value": "1-2 business days"}, {"label": "Based in", "value": "North Carolina · Ghana"}],
    "cardTitle": "How we can help",
    "cardItems": [
        {"title": "Host a RAW AERO pilot", "text": "Schools and clinics in Ghana interested in a free pilot unit from 2027."},
        {"title": "Partner or invest", "text": "Funders, NGOs and partners who want to help bring safe water to Ghana."},
        {"title": "Cybersecurity services", "text": "RMF, STIG compliance and Zero Trust support for federal teams."},
    ],
})
cp = app / "app/contact/page.tsx"; s = cp.read_text(encoding="utf-8")
if 'id="message"' not in s:
    s = s.replace('{/* Contact Form & Info */}\n      <section className="py-26 bg-white">', '{/* Contact Form & Info */}\n      <section id="message" className="py-26 bg-white scroll-mt-20">', 1)
    cp.write_text(s, encoding="utf-8")
print("heroes updated")
