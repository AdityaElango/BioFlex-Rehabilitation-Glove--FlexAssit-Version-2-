const int flexPins[5] = {27,32, 33, 34, 35};  // GPIO pins for flex sensors

void setup() {
  Serial.begin(115200);
  Serial.println("Reading raw values from 5 flex sensors...");
}

void loop() {
  for (int i = 0; i < 5; i++) {
    int val = analogRead(flexPins[i]);
    Serial.print("Sensor ");
    Serial.print(i + 1);
    Serial.print(" (GPIO ");
    Serial.print(flexPins[i]);
    Serial.print("): ");
    Serial.println(val);
  }

  Serial.println("------------------------------------------------");
  delay(500);  // Adjust delay for smoother output
}
