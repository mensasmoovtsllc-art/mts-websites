"""Honest content for Responsibility and Home pages, plus SEO, for the main MTS site (13 Dec 2026).

Usage: python3 update_content_seo.py APP_DIR REPO_DIR
"""
import json
import shutil
import sys
from pathlib import Path

app = Path(sys.argv[1])
repo = Path(sys.argv[2])
data = app / "data"
BASE = "https://www.mensasmoovts.cloud"


def load(name):
    return json.loads((data / name).read_text(encoding="utf-8"))


def save(name, obj):
    (data / name).write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


# ---------- Responsibility page ----------
r = load("responsibilityData.json")
hero = next(v for v in r.values() if isinstance(v, dict) and isinstance(v.get("stats"), list) and "icon" in (v["stats"][0] if v["stats"] else {}))
hero["heading"] = "Technology for Good"
hero["description"] = (
    "We are building RAW AERO to bring safe drinking water to schools and clinics in Ghana, and we hold "
    "ourselves to one rule: be honest in the numbers. This page shows where we are today and what we are "
    "working toward."
)
hero["stats"] = [
    {"icon": "Heart", "title": "Water Access", "value": "2027", "label": "First school pilots in Ghana"},
    {"icon": "Users", "title": "Pilot Schools", "value": "Free", "label": "Pilot units for host schools"},
    {"icon": "Leaf", "title": "Sustainability", "value": "Solar", "label": "Daytime solar power by design"},
    {"icon": "Globe", "title": "Local Jobs", "value": "Ghana", "label": "Assembly and service planned locally"},
]
edu = r.get("education", {})
edu["label"] = "Skills & Jobs"
edu["heading"] = "Building Local Skills"
edu["description"] = (
    "We plan to assemble and service RAW AERO in Ghana and to train local technicians to do it, with active "
    "recruitment of women as engineers and technicians."
)
dep = r.get("deployments", {})
dep["label"] = "Where We Are"
dep["heading"] = "Technology Progress"
cards = dep.get("cards", [])
if len(cards) >= 1:
    cards[0].update({
        "tag": "RAW AERO",
        "title": "Water Solutions",
        "description": "Prototypes are in testing now. The first pilot units go to host schools in Ghana free of charge for the pilot, then continue on a lease-to-own plan with maintenance.",
        "metrics": [{"label": "Stage", "value": "Testing"}, {"label": "Pilots", "value": "2027"}],
    })
if len(cards) >= 2:
    cards[1].update({
        "tag": "SoLiFi",
        "title": "Rural Connectivity",
        "description": "Solar-powered Li-Fi for rural schools and clinics, in research and development.",
        "metrics": [{"label": "Stage", "value": "R&D"}, {"label": "Power", "value": "Solar"}],
    })
sus = r.get("sustainability", {})
sus["description"] = "Solar-first design. Measured energy use. Honest reporting."
sus["stats"] = [
    {"title": "Renewable Energy", "description": "RAW AERO is designed to run on daytime solar power", "percentage": "Solar"},
    {"title": "Measured, Not Claimed", "description": "We publish energy and water figures only after we measure them", "percentage": "Data"},
    {"title": "Local Assembly", "description": "We plan to build units in Ghana rather than import finished machines", "percentage": "Ghana"},
]
par = r.get("partnerships", {})
par["heading"] = "Community Partnerships"
par["description"] = "We are building relationships in Ghana before a single machine is sold."
par["cards"] = [
    {"title": "Schools", "count": "Pilots", "description": "Host schools for free 2027 pilot units"},
    {"title": "Community Leaders", "count": "Ghana", "description": "Church and local leaders helping identify sites"},
    {"title": "Public Sector", "count": "Next", "description": "Working toward support for schools and low-income households"},
]
imp = r.get("impact", {})
imp["label"] = "Our Commitments"
imp["heading"] = "What we will report"
imp["description"] = "We will publish these figures as our pilots begin, and only once they are measured."
imp["metrics"] = [
    {"value": "Litres", "label": "Water produced per day"},
    {"value": "kWh/L", "label": "Energy used per litre"},
    {"value": "Lab", "label": "Independent water-quality results"},
    {"value": "Uptime", "label": "How often units are running"},
    {"value": "Sites", "label": "Schools and clinics served"},
    {"value": "Jobs", "label": "Local technicians trained"},
    {"value": "Solar", "label": "Share of power from solar"},
    {"value": "Women", "label": "Women in technical roles"},
]
cta = r.get("cta", {})
cta["title"] = "Get Involved"
cta["description"] = "Host a pilot, partner with us, or support safe water for schools in Ghana."
if isinstance(cta.get("primaryCta"), dict):
    cta["primaryCta"]["label"] = "Contact Us"
    cta["primaryCta"]["ctaHref"] = "/contact"
save("responsibilityData.json", r)
print("responsibility updated")

# ---------- Home page ----------
h = load("homeData.json")
for card in h.get("innovations", {}).get("cards", []):
    if card.get("title") == "RAW AERO":
        card["description"] = "Clean drinking water from air, powered by daytime solar. Prototypes in testing."
        colors = [m.get("highlightColor") for m in card.get("metrics", [])] or ["#F1C40F", "#F1C40F"]
        card["metrics"] = [
            {"label": "Daily target per unit", "value": "~100 L", "highlightColor": colors[0]},
            {"label": "Water quality", "value": "Lab tests planned", "highlightColor": colors[-1]},
        ]
    if card.get("title") == "SoLiFi":
        card["description"] = "Solar-powered Li-Fi wireless access for rural schools and clinics, in research and development."
        colors = [m.get("highlightColor") for m in card.get("metrics", [])] or ["#05DDFB", "#05DDFB"]
        card["metrics"] = [
            {"label": "Stage", "value": "R&D", "highlightColor": colors[0]},
            {"label": "Power", "value": "Solar", "highlightColor": colors[-1]},
        ]
tb = h.get("timeBanner", {})
tb["launchDate"] = "2026-01-01T00:00:00Z"  # past date: no countdown, shows the static banner below
done = h.get("timeBannerCompleted", {})
done["titleMessage"] = "Pilots in Ghana, 2027"
done["description"] = "Solar-powered drinking water from air, now in testing. The first pilot units go to schools in Ghana in 2027."
done["stats"] = [
    {"value": "~100 L", "label": "Daily target per unit, in testing", "highlight": True},
    {"value": "Solar", "label": "Daytime solar power by design", "highlight": False},
]
teaser = h.get("responsibilityTeaser", {})
teaser["description"] = "Safe water, local skills and honest reporting. Pilots in Ghana start in 2027."
save("homeData.json", h)
print("home updated")

# ---------- SEO: layout metadata ----------
layout = app / "app" / "layout.tsx"
s = layout.read_text(encoding="utf-8")
old = '  title: "MTS Website",\n  description: "MTS Website",\n'
new = f'''  metadataBase: new URL("{BASE}"),
  title: {{
    default: "MensaSmoov Technologies and Solutions | RAW AERO and Cybersecurity",
    template: "%s | MensaSmoov Technologies and Solutions",
  }},
  description:
    "Veteran-owned technology company in North Carolina building RAW AERO, solar-powered drinking water from air for Ghana, and providing cybersecurity services to federal teams.",
  keywords: ["MensaSmoov", "RAW AERO", "atmospheric water generator", "water from air", "Ghana", "solar", "cybersecurity", "RMF", "veteran-owned small business"],
  alternates: {{ canonical: "/" }},
  openGraph: {{
    type: "website",
    siteName: "MensaSmoov Technologies and Solutions",
    url: "{BASE}/",
    images: [{{ url: "/og-image.png", width: 1200, height: 630, alt: "MensaSmoov Technologies and Solutions" }}],
  }},
  twitter: {{ card: "summary_large_image", images: ["/og-image.png"] }},
  robots: {{ index: true, follow: true }},
'''
if old in s:
    s = s.replace(old, new)
    layout.write_text(s, encoding="utf-8")
    print("layout metadata updated")
elif "metadataBase" in s:
    print("layout metadata already updated")
else:
    raise SystemExit("layout metadata block not found")

# ---------- SEO: per-page metadata ----------
pages = {
    "app/page.tsx": ("", "Veteran-owned technology company building RAW AERO, solar-powered drinking water from air for Ghana, and providing cybersecurity services to federal teams.", "/"),
    "app/about/page.tsx": ("About", "About MensaSmoov Technologies and Solutions: a veteran-owned North Carolina company founded in 2024 by Sabastian K. EL-Mensah, with roots in Ghana.", "/about"),
    "app/innovation/page.tsx": ("Innovation", "RAW AERO solar-powered water from air and SoLiFi solar Li-Fi connectivity: the technologies MensaSmoov is developing for Ghana and beyond.", "/innovation"),
    "app/responsibility/page.tsx": ("Responsibility", "How MensaSmoov approaches responsibility: free pilot units for schools in Ghana, local skills and jobs, solar-first design and honest reporting.", "/responsibility"),
    "app/contact/page.tsx": ("Contact", "Contact MensaSmoov Technologies and Solutions about RAW AERO pilots, partnerships and cybersecurity services.", "/contact"),
}
for rel, (title, desc, path) in pages.items():
    f = app / rel
    t = f.read_text(encoding="utf-8")
    if "export const metadata" in t or "generateMetadata" in t:
        print(f"skip {rel} (has metadata)")
        continue
    title_line = f'    title: "{title}",\n' if title else ""
    og_title = f'"{title} | MensaSmoov Technologies and Solutions"' if title else '"MensaSmoov Technologies and Solutions"'
    t = t.rstrip() + f'''

export const metadata: import("next").Metadata = {{
{title_line}    description: "{desc}",
    alternates: {{ canonical: "{path}" }},
    openGraph: {{ title: {og_title}, description: "{desc}", url: "{path}", type: "website", siteName: "MensaSmoov Technologies and Solutions", images: [{{ url: "/og-image.png", width: 1200, height: 630 }}] }},
}};
'''
    f.write_text(t, encoding="utf-8")
    print(f"metadata added: {rel}")

nl = app / "app" / "newsletter" / "page.tsx"
t = nl.read_text(encoding="utf-8")
t = t.replace('title: "Newsletter | MTS Insights",', 'title: "Newsletter: IT Matters: The Edge",')
nl.write_text(t, encoding="utf-8")

# ---------- SEO: robots, sitemap, preview image ----------
(app / "app" / "robots.ts").write_text(f'''import type {{ MetadataRoute }} from "next";

export default function robots(): MetadataRoute.Robots {{
    return {{
        rules: {{ userAgent: "*", allow: "/" }},
        sitemap: "{BASE}/sitemap.xml",
    }};
}}
''', encoding="utf-8")
(app / "app" / "sitemap.ts").write_text(f'''import type {{ MetadataRoute }} from "next";

const BASE = "{BASE}";

export default function sitemap(): MetadataRoute.Sitemap {{
    const now = new Date();
    return [
        {{ url: `${{BASE}}/`, lastModified: now, changeFrequency: "monthly", priority: 1 }},
        {{ url: `${{BASE}}/about`, lastModified: now, changeFrequency: "monthly", priority: 0.8 }},
        {{ url: `${{BASE}}/innovation`, lastModified: now, changeFrequency: "monthly", priority: 0.8 }},
        {{ url: `${{BASE}}/responsibility`, lastModified: now, changeFrequency: "monthly", priority: 0.7 }},
        {{ url: `${{BASE}}/newsletter`, lastModified: now, changeFrequency: "weekly", priority: 0.7 }},
        {{ url: `${{BASE}}/contact`, lastModified: now, changeFrequency: "yearly", priority: 0.6 }},
        {{ url: `${{BASE}}/cyber/`, lastModified: now, changeFrequency: "monthly", priority: 0.8 }},
        {{ url: `${{BASE}}/sabastian/`, lastModified: now, changeFrequency: "monthly", priority: 0.7 }},
    ];
}}
''', encoding="utf-8")
shutil.copy(repo / "mts-site" / "public" / "og-image.png", app / "public" / "og-image.png")
print("robots, sitemap, og-image written")
