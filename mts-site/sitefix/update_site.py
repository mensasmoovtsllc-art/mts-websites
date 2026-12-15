"""Site-wide fixes (15 Dec 2026). Usage: python3 update_site.py APP_DIR REPO_DIR"""
import json, re, shutil, sys
from pathlib import Path

app, repo = Path(sys.argv[1]), Path(sys.argv[2])
fix = repo / "mts-site/sitefix"
data = app / "data"


def load(n):
    return json.loads((data / n).read_text(encoding="utf-8"))


def save(n, o):
    (data / n).write_text(json.dumps(o, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


# 1. Contact form: send by email from the server
shutil.copy(fix / "actions.ts", app / "app/contact/actions.ts")

# 2. Contact page content (the existing email card is kept as it is)
c = load("contactData.json")
c["hero"]["description"] = "Host a RAW AERO pilot, partner with us, or bring us in for cybersecurity work. We reply within 1-2 business days."
c["form"]["subjects"] = [
    {"value": "pilot", "label": "RAW AERO pilot"},
    {"value": "partnership", "label": "Partnership or investment"},
    {"value": "cyber", "label": "Cybersecurity services"},
    {"value": "general", "label": "General inquiry"},
]
c["sidebar"]["description"] = "Questions about RAW AERO, partnerships or cybersecurity services? Reach us directly."
mail_card = next((x for x in c["sidebar"].get("cards", []) if x.get("icon") == "Mail"), None)
c["sidebar"]["cards"] = ([mail_card] if mail_card else []) + [
    {"icon": "Phone", "label": "Phone", "lines": [{"text": "USA: +1 (828) 291-6921", "href": "tel:+18282916921"}]},
    {"icon": "MapPin", "label": "Where we work", "locations": [
        {"title": "USA", "lines": ["Maiden, North Carolina"], "embeddedLink": None},
        {"title": "Ghana", "lines": ["MensaSmoov Nsuo, Ghana"], "embeddedLink": None},
    ]},
]
c["closing"] = {
    "title": "Technology with Purpose.",
    "description": "Whether you want to host a RAW AERO pilot, partner with us, or need cybersecurity support, we'd love to hear from you. We reply within 1-2 business days.",
}
save("contactData.json", c)

cp = app / "app/contact/page.tsx"
s = cp.read_text(encoding="utf-8")
s, n = re.subn(r"\n\s*\{/\* Map Section \*/\}\s*<section.*?</section>", "", s, count=1, flags=re.S)
if n:
    s = s.replace('import MapDialogCard from "./MapDialogCard";\n', "")
    s = re.sub(r"\n\s*// Derive location cards.*?const officeLocations = officeCard\?\.locations \?\? \[\];", "", s, flags=re.S)
cp.write_text(s, encoding="utf-8")

# 3. Home page content
h = load("homeData.json")
h["hero"].update({
    "subtitle": "Veteran-owned · North Carolina · Rooted in Ghana",
    "title": "Safe water. Secure systems.",
    "description": "We are building RAW AERO, solar-powered drinking water from air for schools and clinics in Ghana, and we secure federal systems with hands-on cybersecurity.",
    "ctaText": "Discover RAW AERO",
    "ctaHref": "/innovation",
})
h["mission"].update({
    "subheading": "From drinking water for schools in Ghana to cybersecurity for federal teams, we build what communities and agencies can rely on.",
    "footnote": "Founded in North Carolina. Rooted in Ghana.",
})
h["innovations"]["heading"] = "What We Are Building"
h["responsibilityTeaser"]["label"] = "Responsibility"
tb = h.get("timeBanner", {})
tb["description"] = "Solar-powered drinking water from air, now in testing."
tb["stats"] = [
    {"value": "~100 L", "label": "Daily target per unit, in testing", "highlight": True},
    {"value": "Solar", "label": "Daytime solar power by design", "highlight": False},
]
tb["countdownHeading"] = "Pilots in Ghana"
h["footerCta"] = {
    "title": "Let's Work Together",
    "description": "Host a RAW AERO pilot, partner with us, or bring us in for cybersecurity work.",
    "primaryCta": {"label": "Get in Touch", "variant": "primary", "ctaHref": "/contact"},
    "secondaryCta": {"label": "Cybersecurity Services", "variant": "outline", "ctaHref": "https://www.mensasmoovts.cloud/cyber/"},
}
save("homeData.json", h)

# 4. About page content
a = load("aboutData.json")
a["hero"]["description"] = "A veteran-owned North Carolina company with deep roots in Ghana, building solutions for safe water, connectivity and cybersecurity."
for it in a["mission"]["items"]:
    if it.get("title") == "Global Presence":
        it.update({"title": "Where We Work", "description": "North Carolina, USA, and Ghana through our local company, MensaSmoov Nsuo."})
for it in a["timeline"]["items"]:
    if it.get("year") == "Future":
        it.update({"year": "2027", "title": "Pilots in Ghana", "description": "First RAW AERO pilot units at schools and clinics in Ghana."})
for it in a["values"]["items"]:
    if it.get("title") == "Innovation":
        it["description"] = "Practical solutions to real problems, tested before we make claims."
save("aboutData.json", a)

# 5. Footer location label
sh = load("sharedData.json")
sh["contact"]["locations"] = [{"label": "Maiden, North Carolina · Ghana", "details": ""}]
save("sharedData.json", sh)

# 6. Home: latest newsletter issues instead of the empty blog block
shutil.copy(fix / "LatestInsights.tsx", app / "components/blog/LatestInsights.tsx")

# 7. Newsletter page: canonical + image descriptions
shutil.copy(repo / "mts-site/newsletter-page.tsx", app / "app/newsletter/page.tsx")

# 8. Loading screen: no second H1
lp = app / "app/loading.tsx"
s = lp.read_text(encoding="utf-8")
s = s.replace('<h1 className="mt-8 text-3xl md:text-5xl lg:text-6xl leading-tight">',
              '<p role="status" className="mt-8 text-3xl md:text-5xl lg:text-6xl leading-tight">')
s = s.replace("Preparing the experience...\n          </h1>", "Preparing the experience...\n          </p>")
lp.write_text(s, encoding="utf-8")
print("site updated")
