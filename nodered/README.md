# Supervision Node-RED — Sujet 8 (Poste : atelier)

## Configuration MQTT
* **Broker :** `broker.hivemq.com` (port `1883`)
* **Topic d'écoute :** `mundiapolis/2aci/indus/g1/atelier/+`
* **Topic de commande :** `mundiapolis/2aci/indus/g1/atelier/cmd` (`ON` / `OFF` / `RESET`)

## Règles d'alerte configurées
```javascript
const SEUILS = {
  co2:   { max: 1200 }, // ppm : alerte qualité de l'air
  bruit: { max: 85 }    // dB  : alerte niveau sonore dangereux
};
