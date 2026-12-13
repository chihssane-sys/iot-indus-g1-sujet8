# Projet IoT Industriel — Groupe G1 — Sujet 8

## Sujet
Qualité de l'air et sécurité opérateur en atelier (Poste : `atelier`)

## Équipe et rôles
* **Ihssane Haquouch** : Chef de projet / Intégrateur & Responsable réseau (MQTT, topics, intégration)
* **Hasnaa Azarzou** : Responsable nœud capteurs (`co2`, `temp`, `bruit`, simulation)
* **Meriem Ramouni** : Responsable supervision (Node-RED, alertes, dashboard)

## Arbre des topics MQTT
Broker : `broker.hivemq.com:1883`

* `mundiapolis/2aci/indus/g1/atelier/co2` : taux de CO2 en ppm (mesure JSON)
* `mundiapolis/2aci/indus/g1/atelier/temp` : température en °C (mesure JSON)
* `mundiapolis/2aci/indus/g1/atelier/bruit` : niveau sonore en dB (mesure JSON)
* `mundiapolis/2aci/indus/g1/atelier/etat` : état du nœud (`online` / `offline`, retenu / LWT)
* `mundiapolis/2aci/indus/g1/atelier/cmd` : commande ventilation / alarme (`ON` / `OFF` / `RESET`)
* `mundiapolis/2aci/indus/g1/atelier/alerte/co2` : alerte si CO2 > 1200 ppm
* `mundiapolis/2aci/indus/g1/atelier/alerte/bruit` : alerte si bruit > 85 dB
```[cite: 2, 4]

Ila derti had l-commit f-GitHub, goulia **« safi »** bach n-dozo l-khotwa 3 (l-wraq : **Annexe B, C et D**) !
