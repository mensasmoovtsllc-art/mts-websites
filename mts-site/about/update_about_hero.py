"""About page hero (15 Dec 2026). Usage: python3 update_about_hero.py APP_DIR REPO_DIR"""
import json, re, shutil, sys
from pathlib import Path
app, repo = Path(sys.argv[1]), Path(sys.argv[2])
shutil.copy(repo / "mts-site/about/AboutHero.tsx", app / "components/AboutHero.tsx")
p = app / "app/about/page.tsx"; s = p.read_text(encoding="utf-8")
if "AboutHero" not in s:
    s = s.replace('import { Hero } from "@/components/Hero";', 'import { AboutHero } from "@/components/AboutHero";')
    s, n = re.subn(r"<Hero\s+subtitle=\{hero\.subtitle\}.*?/>",
                   "<AboutHero content={{ ...(aboutData.hero as any), ...(hero as any) }} photoSrc={withAssetBase((hero as any).photo ?? (aboutData.hero as any).photo)} />",
                   s, count=1, flags=re.S)
    assert n == 1
    s = s.replace("  const heroVideo = withAssetBase(hero.backgroundVideo);\n", "")
    p.write_text(s, encoding="utf-8")
dp = app / "data/aboutData.json"; d = json.loads(dp.read_text(encoding="utf-8"))
d["hero"].update({
    "eyebrow": "About MensaSmoov · Veteran-owned",
    "titleLead": "Built by a veteran.",
    "titleAccent": "Rooted in Ghana.",
    "subtitle": "About MensaSmoov",
    "title": "Built by a veteran. Rooted in Ghana.",
    "description": "A veteran-owned North Carolina company building safe drinking water for Ghana and secure systems for federal teams.",
    "quote": "Every late night and every RAW AERO test is about showing my daughters that a setback is not the end of the story.",
    "quoteBy": "Sabastian K. EL-Mensah, Founder and CEO",
    "photo": "/assets/leadership/shared_leadership_Sebastian-Profile.png",
    "photoName": "Sabastian K. EL-Mensah",
    "photoRole": "Founder and CEO · U.S. Air Force veteran",
    "primaryCta": {"label": "Read my story", "href": "https://www.mensasmoovts.cloud/sabastian/#story"},
    "secondaryCta": {"label": "What we're building", "href": "/innovation"},
    "facts": [
        {"label": "Founded", "value": "2024"},
        {"label": "Based in", "value": "North Carolina · Ghana"},
        {"label": "Ownership", "value": "Veteran-owned"},
    ],
})
dp.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
# Serve /assets/* from this site (the old API address no longer serves them)
cp = app / "lib/content.ts"; c = cp.read_text(encoding="utf-8")
if 'startsWith("/assets/")' not in c:
    old = '  if (/^https?:\\/\\//i.test(path)) return path;\n'
    assert old in c, "withAssetBase pattern not found"
    c = c.replace(old, old + '  if (path.startsWith("/assets/")) return path;\n', 1)
    cp.write_text(c, encoding="utf-8")
print("about hero updated")
