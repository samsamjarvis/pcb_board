
// this recived from LM35 with analog,s port A0 

const int sensorPin = a0;

// baud rate can be adjusted based on system needs.

// for higher speed use 115200 with matching serial monitor setting 

void setup(){
    Serial.begin(9600);
}

void loop(){
    int sensorValue = analogRead(sensorPin);
    float voltage = sensorValue * (5.0 / 1023.0);
    float tempratorC = voltage * 100.0 ;
    // LM35 gives 10mv per C
    //DHT22 for zone with humidity
    //SHT31 for industry zone
    Serial.println(tempratorC);
    delay(1000);
}

