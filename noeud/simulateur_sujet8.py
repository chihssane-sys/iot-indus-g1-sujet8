"""Simulateur sujet 8 : CO2, temperature, bruit. Commandes clavier : defaut, ok, q"""
import json, random, threading, time
import paho.mqtt.client as mqtt

RACINE = "mundiapolis/2aci/indus/g1/atelier"
etat = {"defaut": False, "ventil": False, "fin": False}
valeurs = {"co2": 700.0, "temp": 24.0, "bruit": 65.0}
UNITES = {"co2": "ppm", "temp": "C", "bruit": "dB"}

def on_connect(c, u, flags, rc, props):
    print("MQTT connecte :", rc)
    c.publish(RACINE + "/etat", "online", qos=1, retain=True)
    c.subscribe(RACINE + "/cmd", qos=1)

def on_message(c, u, msg):
    cmd = msg.payload.decode()
    print(msg.topic, ":", cmd)
    if cmd in ("ON", "OFF"):
        etat["ventil"] = cmd == "ON"

def clavier():
    while not etat["fin"]:
        s = input().strip().lower()
        if s == "defaut": etat["defaut"] = True
        elif s == "ok": etat["defaut"] = False
        elif s == "q": etat["fin"] = True

c = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
c.on_connect, c.on_message = on_connect, on_message
c.will_set(RACINE + "/etat", "offline", qos=1, retain=True)
c.connect("broker.hivemq.com", 1883, keepalive=15)
c.loop_start()
threading.Thread(target=clavier, daemon=True).start()

debut, seq = time.time(), 0
try:
    while not etat["fin"]:
        cible = {"co2": 700, "temp": 24, "bruit": 65}
        if etat["defaut"]:
            cible = {"co2": 1600, "temp": 32, "bruit": 95}
        if etat["ventil"]:
            cible["co2"] -= 300
            cible["temp"] -= 3
        seq += 1
        for g, v in valeurs.items():
            valeurs[g] = v + (cible[g] - v) * 0.3 + random.uniform(-1, 1)
            trame = {"groupe": "G1", "grandeur": g, "valeur": round(valeurs[g], 1),
                     "unite": UNITES[g], "ts_ms": int((time.time() - debut) * 1000), "seq": seq}
            c.publish(f"{RACINE}/{g}", json.dumps(trame))
            print("->", g, trame["valeur"], UNITES[g])
        # decision en edge : alerte locale si le reseau tombe
        if not c.is_connected() and (valeurs["co2"] > 1200 or valeurs["bruit"] > 85):
            print("\a!!! ALERTE LOCALE (reseau coupe) !!!")
        time.sleep(2)
finally:
    c.publish(RACINE + "/etat", "offline", qos=1, retain=True).wait_for_publish(2)
    c.disconnect()
    c.loop_stop()
