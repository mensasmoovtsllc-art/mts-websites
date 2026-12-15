"""Innovation page: new hero + honest figures (15 Dec 2026). Usage: python3 update_innovation.py APP_DIR REPO_DIR"""
import json, re, shutil, sys
from pathlib import Path

app, repo = Path(sys.argv[1]), Path(sys.argv[2])
shutil.copy(repo / "mts-site/innovation/InnovationHero.tsx", app / "components/InnovationHero.tsx")

p = app / "app/innovation/page.tsx"
s = p.read_text(encoding="utf-8")
if "InnovationHero" not in s:
    s = s.replace('import { Hero } from "@/components/Hero";', 'import { InnovationHero } from "@/components/InnovationHero";')
    s, n = re.subn(r"<Hero\s+subtitle=\{hero\.subtitle\}.*?/>",
                   "<InnovationHero content={{ ...(innovationData.hero as any), ...(hero as any) }} backgroundVideo={heroVideo} />",
                   s, count=1, flags=re.S)
    assert n == 1, "hero block not found"
    p.write_text(s, encoding="utf-8")

dp = app / "data/innovationData.json"
d = json.loads(dp.read_text(encoding="utf-8"))
d["hero"] = {
    "eyebrow": "Water from air · Power from sun",
    "titleLead": "Drinking water,",
    "titleAccent": "pulled from the air.",
    "subtitle": "Water from air · Power from sun",
    "title": "Drinking water, pulled from the air.",
    "description": "RAW AERO turns humid air and sunlight into safe drinking water for schools and clinics in Ghana, built for the places where boreholes run dry.",
    "primaryCta": {"label": "See how it works", "href": "#rawaero"},
    "secondaryCta": {"label": "Host a pilot", "href": "/contact"},
    "status": [
        {"label": "Prototype", "value": "In testing", "live": True},
        {"label": "Pilots", "value": "Ghana, 2027"},
        {"label": "Power", "value": "Solar"},
    ],
    "flow": [
        "Draw in warm, humid air",
        "Cool it until water condenses",
        "Filter and UV-treat every drop",
        "Store it, safe and ready to drink",
    ],
    "backgroundVideo": d.get("hero", {}).get("backgroundVideo", "/assets/videos/MTS-VIDEO-5.mp4"),
    "height": "large",
}
d["overview"] = {
    "label": "Where we are",
    "heading": "Two technologies, one sun",
    "description": "RAW AERO makes drinking water from air; SoLiFi carries internet on light. Both run on solar power and are built for schools and clinics in Ghana. We publish performance figures only after we measure them.",
    "stats": [
        {"icon": "Droplets", "value": "~100 L", "label": "Daily target per unit, in testing"},
        {"icon": "Sun", "value": "Solar", "label": "Daytime solar power by design"},
        {"icon": "School", "value": "2027", "label": "First pilots in Ghana schools"},
    ],
}
for pr in d.get("projects", []):
    if pr.get("id") == "rawaero":
        pr["description"] = "Makes safe drinking water from humid air, powered by daytime solar. Built for schools and clinics where boreholes fail or water is unsafe."
        pr["metrics"] = [{"label": "Stage", "value": "Testing"}, {"label": "Daily target", "value": "~100 L"}, {"label": "Power", "value": "Solar"}]
        pr["technology"]["steps"] = [
            {"step": "01", "title": "Air Intake", "description": "Filters draw in warm, humid air and keep out dust."},
            {"step": "02", "title": "Condensation", "description": "A cold coil pulls moisture out of the air as water."},
            {"step": "03", "title": "Purification", "description": "Multi-stage filtration and UV treatment. Water is lab-tested before any pilot supplies drinking water."},
            {"step": "04", "title": "Storage", "description": "Treated water is kept in a sealed, UV-protected tank, ready to drink."},
        ]
        pr["applications"]["items"] = [
            {"title": "Schools and Clinics", "description": "Safe drinking water for pupils, patients and staff, starting with free pilot units in 2027."},
            {"title": "Homes Without a Reliable Borehole", "description": "An alternative to dry boreholes and unsafe tanker water, offered lease-to-own with a maintenance plan."},
            {"title": "Businesses", "description": "Dependable drinking water for hotels, offices and shops, with a flat-rate maintenance plan."},
        ]
    if pr.get("id") == "solifi":
        pr["description"] = "Solar-powered Li-Fi: internet carried by light for rural schools and clinics. In research and development."
        pr["metrics"] = [{"label": "Stage", "value": "R&D"}, {"label": "Power Source", "value": "Solar"}, {"label": "Infrastructure", "value": "Minimal"}]
d["cta"] = {
    "title": "Bring RAW AERO to your school or clinic",
    "description": "Host a pilot, partner with us, or help bring safe drinking water to schools in Ghana.",
    "primaryCta": {"label": "Get in touch", "variant": "primary", "ctaHref": "/contact"},
}
dp.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("innovation updated")
