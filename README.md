# Projet IoT Indus — Groupe G1 — Sujet 4 (Surveillance d'une armoire électrique)

## Équipe et rôles
* **Ihssane Haquouch** : Chef de projet / intégrateur & Responsable réseau
* **Hasnaa Azarzou** : Responsable nœud capteurs
* **Meriem Ramouni** : Responsable supervision

## Structure du dépôt
* `noeud/` : code et simulation du nœud capteurs
* `nodered/` : flux Node-RED et supervision
* `docs/` : cahier des charges, schémas, journal et livrables

## Arbre des topics MQTT (Poste : `armoire`)
* `mundiapolis/2aci/indus/g1/armoire/temp` : température (°C) — mesure JSON
* `mundiapolis/2aci/indus/g1/armoire/hum` : humidité (%) — mesure JSON
* `mundiapolis/2aci/indus/g1/armoire/porte` : état de la porte (0/1) — mesure JSON
* `mundiapolis/2aci/indus/g1/armoire/etat` : état du nœud (`online` / `offline` retenu, testament)
* `mundiapolis/2aci/indus/g1/armoire/cmd` : commande ventilateur (`ON` / `OFF`)
* `mundiapolis/2aci/indus/g1/armoire/alerte/temp` : alerte température (> 45 °C)
* `mundiapolis/2aci/indus/g1/armoire/alerte/hum` : alerte humidité (> 70 %)
* `mundiapolis/2aci/indus/g1/armoire/alerte/porte` : alerte porte ouverte (> 5 min)
