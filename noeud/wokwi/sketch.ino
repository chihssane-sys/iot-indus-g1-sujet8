#include <WiFi.h>
#include <PubSubClient.h>
#include <DHT.h>
#define RACINE "mundiapolis/2aci/indus/g1/atelier"
#define LED 2
#define POT_CO2 34
#define POT_BRUIT 35
DHT dht(15, DHT22);
WiFiClient net;
PubSubClient mqtt(net);
unsigned long seq = 0;

void recu(char* topic, byte* p, unsigned int n) {
  String c;
  for (unsigned int i = 0; i < n; i++) c += (char)p[i];
  Serial.println("cmd : " + c);
  if (c == "ON") digitalWrite(LED, HIGH);
  if (c == "OFF") digitalWrite(LED, LOW);
}

void connecter() {
  while (!mqtt.connected()) {
    String id = "g1-atelier-" + String(random(100000));
    if (mqtt.connect(id.c_str(), RACINE "/etat", 1, true, "offline")) {
      mqtt.publish(RACINE "/etat", "online", true);
      mqtt.subscribe(RACINE "/cmd");
      Serial.println("MQTT connecte");
    } else delay(2000);
  }
}

void publier(const char* g, float v, const char* u) {
  char m[160];
  snprintf(m, sizeof m, "{\"groupe\":\"G1\",\"grandeur\":\"%s\",\"valeur\":%.1f,\"unite\":\"%s\",\"ts_ms\":%lu,\"seq\":%lu}", g, v, u, millis(), seq);
  mqtt.publish((String(RACINE) + "/" + g).c_str(), m);
  Serial.println(m);
}

void setup() {
  Serial.begin(115200);
  pinMode(LED, OUTPUT);
  dht.begin();
  WiFi.begin("Wokwi-GUEST", "", 6);
  while (WiFi.status() != WL_CONNECTED) delay(250);
  mqtt.setServer("broker.hivemq.com", 1883);
  mqtt.setCallback(recu);
  mqtt.setBufferSize(256);
}

void loop() {
  if (!mqtt.connected()) connecter();
  mqtt.loop();
  static unsigned long t = 0;
  if (millis() - t >= 2000) {
    t = millis();
    seq++;
    publier("co2", map(analogRead(POT_CO2), 0, 4095, 400, 2000), "ppm");
    float temp = dht.readTemperature();
    if (!isnan(temp)) publier("temp", temp, "C");
    publier("bruit", map(analogRead(POT_BRUIT), 0, 4095, 40, 110), "dB");
  }
}
