import requests
import json
from datetime import datetime
from dotenv import load_dotenv
import os

load_dotenv()

# ── Configuration ─────────────────────────────────────────
API_KEY  = os.getenv("MERAKI_API_KEY")
BASE_URL = "https://api.meraki.com/api/v1"
ORG_ID   = os.getenv("MERAKI_ORG_ID")

headers = {
    "X-Cisco-Meraki-API-Key": API_KEY,
    "Content-Type": "application/json"
}

# ── 1. Récupère les équipements ───────────────────────────
print(" Récupération des équipements Meraki...")
devices = requests.get(
    f"{BASE_URL}/organizations/{ORG_ID}/devices",
    headers=headers
).json()

# ── 2. Affichage formaté ──────────────────────────────────
print(f"\n {len(devices)} équipement(s) trouvé(s) :\n")

TYPE_LABEL = {
    "appliance": "MX – Firewall",
    "switch":    "MS – Switch",
    "wireless":  "MR – Access Point",
    "camera":    "MV – Caméra",
    "sensor":    "MT – Capteur IoT"
}

for d in devices:
    label = TYPE_LABEL.get(d["productType"], d["productType"])
    print(f"  [{label}]")
    print(f"    Modèle  : {d['model']}")
    print(f"    Série   : {d['serial']}")
    print(f"    Réseau  : {d['networkId']}")
    print()

# ── 3. Export JSON ────────────────────────────────────────
export = {
    "generated_at":  datetime.now().isoformat(),
    "organisation":  ORG_ID,
    "total_devices": len(devices),
    "devices":       devices
}

with open("meraki_report.json", "w") as f:
    json.dump(export, f, indent=2)

print(" Export sauvegardé → meraki_report.json")