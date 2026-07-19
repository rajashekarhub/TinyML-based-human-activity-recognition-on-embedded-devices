#include <Wire.h>
#include <LiquidCrystal_I2C.h>
#include <WiFi.h>
#include "Adafruit_MQTT.h"
#include "Adafruit_MQTT_Client.h"

// ================= LCD =================
LiquidCrystal_I2C lcd(0x27, 16, 2);

// ================= WiFi =================
#define WLAN_SSID       "wifi ssid"
#define WLAN_PASS       "wifi password"

// ================= Adafruit IO =================
#define AIO_SERVER      "io.adafruit.com"
#define AIO_USERNAME    "usernmae"
#define AIO_KEY         "Aio-key"  

WiFiClient client;
Adafruit_MQTT_Client mqtt(&client, AIO_SERVER, 1883, AIO_USERNAME, AIO_KEY);

// Feeds
Adafruit_MQTT_Publish feed_mode  = Adafruit_MQTT_Publish(&mqtt, AIO_USERNAME "/feeds/mode");
Adafruit_MQTT_Publish feed_state = Adafruit_MQTT_Publish(&mqtt, AIO_USERNAME "/feeds/state");

// ================= Pins =================
#define BUZZER 25


// ================= Variables =================
String input = "";
String mode = "";
String state = "";
String drowsy = "";

unsigned long lastSend = 0;
bool alert=false;
void setup() {
  Serial.begin(115200);

  pinMode(BUZZER, OUTPUT);


  lcd.init();
  lcd.backlight();

  lcd.setCursor(0,0);
  lcd.print("Human Activity ");
  lcd.setCursor(0,1);
  lcd.print("recognition SYS");
  delay(1000);
  // WiFi Connect
  WiFi.begin(WLAN_SSID, WLAN_PASS);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
  }

  lcd.clear();
  lcd.setCursor(0,0);
  lcd.print("Cloud Connected");
  lcd.setCursor(0,1);
  lcd.print("System Ready..");
  delay(1000);
}

void loop() {

  // ===== Serial Read =====
  while (Serial.available()>0) {
    char c = Serial.read();

    if (c == '\n') {
      processData(input);
      input = "";
    } else {
      input += c;
    }
  

  // ===== Cloud Send (15 sec) =====
  if ((millis() - lastSend > 15000) ||((alert == true)&&(millis() - lastSend > 2000))){
    MQTT_connect();

    feed_mode.publish(mode.c_str());
    feed_state.publish(state.c_str());                                           
    lcd.setCursor(14, 1);
    lcd.print("^^"); 
    delay(200);
    lcd.setCursor(14, 0);
    lcd.print("^^"); 
    delay(200);
    lcd.setCursor(14, 1);
    lcd.print("  ");
    delay(200); 
    lcd.setCursor(14, 0);
    lcd.print("  ");
    delay(200); 
    lastSend = millis();
  }
}
  delay(200);
}

// ================= PROCESS DATA =================
void processData(String data) {

  int i1 = data.indexOf(',');
  int i2 = data.indexOf(',', i1 + 1);

  mode = data.substring(0, i1);
  state = data.substring(i1 + 1, i2);
  drowsy = data.substring(i2 + 1);

  // ===== LCD DISPLAY =====
  lcd.clear();
  lcd.setCursor(0,0);
  lcd.print(mode);
  lcd.setCursor(0,1);
  lcd.print(state);
  // ===== BUZZER =====
  if (mode == "FACE" && drowsy == "True") {
    digitalWrite(BUZZER, HIGH);
    alert =true;
  } else {
    digitalWrite(BUZZER, LOW);
    alert=false;
  }


}

// ================= MQTT CONNECT =================
void MQTT_connect() {
  int8_t ret;

  if (mqtt.connected()) return;

  while ((ret = mqtt.connect()) != 0) {
    delay(5000);
  }
}
