"""About page refresh with the founder's story (15 Dec 2026). Usage: python3 update_about.py APP_DIR"""
import json, sys
from pathlib import Path

app = Path(sys.argv[1]); data = app / "data"
def load(n): return json.loads((data / n).read_text(encoding="utf-8"))
def save(n, o): (data / n).write_text(json.dumps(o, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

a = load("aboutData.json")
a["hero"].update({
    "subtitle": "About MensaSmoov",
    "title": "Built by a veteran. Rooted in Ghana.",
    "description": "A veteran-owned North Carolina company building safe drinking water for Ghana and secure systems for federal teams.",
})
a["mission"]["items"] = [
    {"icon": "Heart", "title": "Why We Exist",
     "description": "Our founder was born in Ghana, grew up in foster care in Atlanta, and served in the U.S. Air Force maintaining water and fuel systems. On visits home he saw schools, clinics and families who still can't count on safe drinking water. MensaSmoov exists to build what those communities need, and to show what is possible after hard beginnings."},
    {"icon": "Target", "title": "What We Do",
     "description": "We are building RAW AERO, solar-powered drinking water from air for schools, clinics and businesses in Ghana, through our local company, MensaSmoov Nsuo. In the USA, we provide cybersecurity and compliance support to federal teams."},
]
a["timeline"]["items"] = [
    {"year": "2017", "title": "Roots in service", "description": "Our founder joins the U.S. Air Force and maintains water and fuel systems, the hands-on start of RAW AERO."},
    {"year": "2024", "title": "Founded", "description": "MensaSmoov Technologies and Solutions is founded in North Carolina as a veteran-owned company."},
    {"year": "2025", "title": "RAW AERO prototypes", "description": "Working prototypes of the RAW AERO atmospheric water generator built and in testing."},
    {"year": "2025", "title": "SoLiFi research", "description": "Solar-powered Li-Fi in research and development for rural connectivity in Ghana."},
    {"year": "2026", "title": "Testing and first partners", "description": "Climate-room testing of the refrigerant prototype, a Ghana market study partner selected, and the first school signs on as a prospective pilot site."},
    {"year": "2027", "title": "Pilots in Ghana", "description": "First RAW AERO pilot units at schools and clinics in Ghana."},
]
for it in a["values"]["items"]:
    if it.get("title") == "Integrity":
        it["description"] = "Honest in the numbers: we publish performance figures only after we measure them."
save("aboutData.json", a)

sh = load("sharedData.json")
p = sh["leadership"]["people"][0]
p["story"] = ("Born in Ghana and raised in Atlanta, much of it in foster care, Sabastian served in the U.S. Air Force "
              "maintaining water and fuel systems, then earned 12 IT certifications in two years and built a career "
              "securing Department of Defense systems. He founded MensaSmoov in 2024 to build technology that serves "
              "communities in Ghana and the USA, starting with RAW AERO and cybersecurity services for federal teams.")
p["storyLink"] = "https://www.mensasmoovts.cloud/sabastian/#story"
p["storyLinkLabel"] = "Read Sabastian's story"
save("sharedData.json", sh)

lp = app / "components/Leadership.tsx"
s = lp.read_text(encoding="utf-8")
if "storyLink" not in s:
    old = """                  {person.story}
                </p>"""
    new = """                  {person.story}
                </p>
                {(person as any).storyLink && (
                  <a
                    href={(person as any).storyLink}
                    className="inline-block mt-6 text-[#00345C] font-semibold border-b-2 border-[#05DDFB] hover:text-[#05DDFB] transition-colors"
                  >
                    {(person as any).storyLinkLabel ?? "Read the full story"} →
                  </a>
                )}"""
    assert old in s
    lp.write_text(s.replace(old, new, 1), encoding="utf-8")
print("about updated")
