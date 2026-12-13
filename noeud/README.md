# Nœud Capteurs — Sujet 8 (Poste : atelier)

## Grandeurs surveillées
* `co2` (ppm) : capteur MQ-135 ou SCD40
* `temp` (°C) : capteur DHT22
* `bruit` (dB) : microphone analogique

## Lancement en mode simulation
1. Installer la dépendance MQTT :
   ```bash
   pip install "paho-mqtt>=2,<3"
