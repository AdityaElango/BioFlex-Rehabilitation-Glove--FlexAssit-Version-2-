const int flexPins[5] = {27, 32, 33, 34, 35};  // Flex sensor GPIOs
int minVals[5] = {4095, 4095, 4095, 4095, 4095};  // Initialize high
int maxVals[5] = {0, 0, 0, 0, 0};                // Initialize low

void setup() {
  Serial.begin(115200);
  Serial.println("Calibrating 5 Flex Sensors...");
  Serial.println("Move each sensor through its full range.");
  Serial.println("Type 's' to print Sensor,Min,Max table.");
}

void loop() {
  for (int i = 0; i < 5; i++) {
    int val = analogRead(flexPins[i]);

    // Update min and max
    if (val < minVals[i]) minVals[i] = val;
    if (val > maxVals[i]) maxVals[i] = val;

    // Print current value with min/max
    Serial.print("Sensor ");
    Serial.print(i + 1);
    Serial.print(" (GPIO ");
    Serial.print(flexPins[i]);
    Serial.print("): Raw=");
    Serial.print(val);
    Serial.print(" | Min=");
    Serial.print(minVals[i]);
    Serial.print(" | Max=");
    Serial.println(maxVals[i]);
  }

  Serial.println("------------------------------------------------");
  delay(500);

  // Export on 's' key press
  if (Serial.available()) {
    char c = Serial.read();
    if (c == 's') {
      Serial.println("Sensor,Min,Max");
      for (int i = 0; i < 5; i++) {
        Serial.print("Sensor ");
        Serial.print(i + 1);
        Serial.print(",");
        Serial.print(minVals[i]);
        Serial.print(",");
        Serial.println(maxVals[i]);
      }
      Serial.println("Copy the above table for calibration.");
      while (true); // Stop loop after exporting
    }
  }
}
