# IoT Indus – Sujet 8 : qualité de l’air et sécurité opérateur (G1)

## Membres et rôles
- Ihssane Haquouch : cheffe de projet, réseau
- Hasnaa Azarzou : nœud capteurs
- Meriem Ramouni : supervision

## Contenu
- `noeud/` : simulateur Python et projet Wokwi (ESP32)
- `nodered/` : flux Node-RED exporté
- `docs/` : cahier des charges, schéma, rapport, présentation

## Installation
- `pip install "paho-mqtt>=2,<3"`
- Node.js LTS, puis `npm install -g node-red`
- Palette Node-RED : `@flowfuse/node-red-dashboard`

## Lancement
1. `node-red`, ouvrir http://127.0.0.1:1880, importer le flux de `nodered/`, puis Deploy.
2. `python noeud/simulateur_sujet8.py` (commandes : `defaut`, `ok`, `q`).
3. Dashboard : http://127.0.0.1:1880/dashboard/atelier

Ne pas lancer en même temps le simulateur Python et Wokwi (mêmes topics).

## Topics
Racine : `mundiapolis/2aci/indus/g1/atelier/`
- `co2`, `temp`, `bruit` : mesures
- `etat` : online / offline
- `cmd` : ON / OFF / ACK
- `alerte/co2`, `alerte/bruit` : alertes

## Alertes
CO2 > 1200 ppm ; bruit > 85 dB.
