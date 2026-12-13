"""Content fixes for the main MTS site (www.mensasmoovts.cloud), 13 Dec 2026.

Edits the Next.js app's bundled data files in place. Usage:
    python3 update_mts_content.py /path/to/corporate-website-design/data
"""
import json
import sys
from pathlib import Path

data = Path(sys.argv[1])


def load(name):
    return json.loads((data / name).read_text(encoding="utf-8"))


def save(name, obj):
    (data / name).write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def walk_replace(obj, old, new):
    if isinstance(obj, dict):
        return {k: walk_replace(v, old, new) for k, v in obj.items()}
    if isinstance(obj, list):
        return [walk_replace(v, old, new) for v in obj]
    if isinstance(obj, str):
        return obj.replace(old, new)
    return obj


changes = []

# sharedData.json: phone, footer services and copyright, founder card
shared = load("sharedData.json")
shared.setdefault("contact", {})["phones"] = ["+1 (828) 291-6921"]
changes.append("phone")
footer = shared.setdefault("footer", {})
if "copyright" in footer:
    footer["copyright"] = footer["copyright"].replace("Copyright 2025", "Copyright 2026")
    changes.append("copyright")
services = footer.setdefault("services", [])
labels = {s.get("label") for s in services}
for label, url in [
    ("Cybersecurity Services", "https://www.mensasmoovts.cloud/cyber/"),
    ("About the Founder", "https://www.mensasmoovts.cloud/sabastian/"),
]:
    if label not in labels:
        services.append({"label": label, "path": url, "external": True})
        changes.append("footer: " + label)
for person in shared.get("leadership", {}).get("people", []):
    if "EL-Mensah" in person.get("name", ""):
        person["name"] = "Sabastian K. EL-Mensah"
        person["role"] = "Founder and CEO"
        person["bio"] = (
            "U.S. Air Force veteran and cybersecurity engineer (CISSP, CISM) with five years "
            "securing Department of Defense systems, now completing a Doctor of Computer Science "
            "in cybersecurity."
        )
        person["story"] = (
            "Sabastian founded MensaSmoov in 2024 to build technology that serves communities in "
            "Ghana and the USA, starting with RAW AERO (solar-powered water from air) and "
            "cybersecurity services for federal teams."
        )
        changes.append("founder card")
save("sharedData.json", shared)

# aboutData.json: timeline accuracy
about = load("aboutData.json")
for item in about.get("timeline", {}).get("items", []):
    if item.get("title") == "RAW AERO prototypes":
        item["description"] = "Working prototypes of the RAW AERO atmospheric water generator built and in testing."
        changes.append("RAW AERO milestone")
    if item.get("title") == "SoLiFi rural pilots":
        item["title"] = "SoLiFi research"
        item["description"] = "Solar-powered Li-Fi technology in research and development for rural connectivity in Ghana."
        changes.append("SoLiFi milestone")
save("aboutData.json", about)

# contactData.json: email domain
contact = load("contactData.json")
contact = walk_replace(contact, "info@mensasmoov.com", "Sales@MensaSmoovts.com")
save("contactData.json", contact)
changes.append("contact email")

print("updated: " + ", ".join(changes))
