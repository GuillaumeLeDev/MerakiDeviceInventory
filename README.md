# Meraki Device Inventory

Script Python qui interroge l'API REST Cisco Meraki pour inventorier automatiquement les equipements reseau d'une organisation et exporter le resultat en JSON.

## Contexte

Dans un environnement multi-sites, un administrateur reseau peut gerer des dizaines ou centaines d'equipements Meraki (firewalls, switches, access points, cameras). Ce script automatise la collecte de l'inventaire sans passer par le Dashboard manuellement.

## Equipements supportes

| Type | Modele | Description |
|------|--------|-------------|
| appliance | MX | Security Appliance / Firewall |
| switch | MS | Switch manageable |
| wireless | MR | Access Point WiFi |
| camera | MV | Camera de surveillance |
| sensor | MT | Capteur IoT |

## Prerequis

- Python 3.8+
- Un compte Cisco Meraki avec acces API active
- Une cle API generee depuis : Dashboard Meraki -> My Profile -> API access

## Installation

```bash
git clone https://github.com/TON_USERNAME/Api-Inventaire-CiskoMeraki.git
cd Api-Inventaire-CiskoMeraki
pip install -r requirements.txt
```

## Configuration

Creer un fichier `.env` a la racine du projet :

```
MERAKI_API_KEY=ta_cle_api
MERAKI_ORG_ID=ton_organisation_id
```

Ne jamais commiter ce fichier. Il est ignore via `.gitignore`.

## Utilisation

```bash
python3 meraki_explorer.py
```

## Resultat

Affichage dans le terminal :

```
Recuperation des equipements Meraki...

4 equipement(s) trouve(s) :

  [MX - Firewall]
    Modele  : MX100
    Serie   : QBSA-DAM8-FLYQ
    Reseau  : L_669910444571381713

  [MS - Switch]
    Modele  : MS250-24
    Serie   : QBSB-ENY9-2E57
    Reseau  : L_669910444571381713

  [MR - Access Point]
    Modele  : MR20
    Serie   : QBSC-9WGE-LPT5
    Reseau  : L_669910444571381713

  [MV - Camera]
    Modele  : MV12W
    Serie   : QBSD-DD8W-VY9K
    Reseau  : L_669910444571381713

Export sauvegarde -> meraki_report.json
```

Un fichier `meraki_report.json` est genere avec l'inventaire complet.

## Structure du projet

```
.
|- meraki_explorer.py   # Script principal
|- meraki_report.json   # Export JSON genere (gitignore)
|- .env                 # Credentials (gitignore)
|- .gitignore
|- requirements.txt
|- README.md
```

## Environnement de test

Teste sur le Cisco DevNet Meraki Sandbox (always-on) :
https://devnetsandbox.cisco.com

## Auteur

Guillaume Brunel - MSc Cloud EPITECH Lyon
