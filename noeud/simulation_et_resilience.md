# Simulation & Résolution des Problèmes (Sujet 8 — Poste : atelier)

## 1. Déroulement de la simulation
Le simulateur Python publie périodiquement les grandeurs du poste `atelier` sur le broker MQTT `broker.hivemq.com` (port `1883`) sous la racine `mundiapolis/2aci/indus/g1/atelier/` :
* **État initial (`online`) :** Publication de l'état `online` (message retenu) et configuration du testament MQTT (LWT) sur `.../etat` (`offline` en cas de déconnexion brutale).
* **Régime normal (`ok`) :** `co2` autour de 550–800 ppm, `temp` autour de 22–26 °C, `bruit` autour de 60–75 dB. Aucune alerte déclenchée.
* **Scénario défaut (`defaut`) :** Simulation d'une dégradation des conditions de l'atelier (`co2 > 1200 ppm` et/ou `bruit > 85 dB`).
* **Arrêt propre (`q`) :** Arrêt du simulateur et bascule de `.../etat` vers `offline`.

## 2. Procédure de résolution du problème (Supervision & Edge)
* **Détection automatique :** Node-RED évalue chaque mesure reçue (`co2 > 1200 ppm` -> alerte qualité de l'air ; `bruit > 85 dB` -> alerte niveau sonore dangereux) et publie l'alerte sur `.../alerte/co2` ou `.../alerte/bruit`.
* **Action corrective à distance (`cmd`) :** Depuis le dashboard Node-RED, l'opérateur envoie `ON` (activation ventilation / extraction), `OFF` (arrêt ventilation) ou `RESET` (acquittement/réinitialisation après retour à la normale) sur le topic `mundiapolis/2aci/indus/g1/atelier/cmd`.
* **Résilience en mode dégradé (Edge) :** Si la liaison réseau ou le broker MQTT est indisponible, le nœud local maintient la surveillance directe des seuils (`CO2 > 1200 ppm` ou `bruit > 85 dB`) et active l'alarme locale (sonore/visuelle) sans attendre le serveur.
