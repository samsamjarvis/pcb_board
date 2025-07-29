// mount on hardware(ESP32) htis part 

#include <DHT.h>

//conection stand of sensor 
#define DHTPIN  4

// or DHT22
#define DHTTYPE DHT11

DHT dht(DHTPIN,DHTTYPE);

void setup() {
    Serial.begin(9600);
    dht.begin();
}

void loop() {
    float temp = dht.readTemprature();
    if (!isnan(temp)) {
        Serial.println(temp);
    } else {
        Serial.println('error reading');
    }
    delay(1000);
}