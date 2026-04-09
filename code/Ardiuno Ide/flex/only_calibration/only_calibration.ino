const int flexPins[5] = {27, 32, 33, 34, 35};

// Averaged min and max values from calibration
int minVals[5] = {2013, 1088, 1088, 973, 1159};
int maxVals[5] = {2239, 1323, 1331, 1325, 1390};

void setup() {
  Serial.begin(115200);
  Serial.println("Reading calibrated flex sensor values...");
}

void loop() {
  for (int i = 0; i < 5; i++) {
    int rawVal = analogRead(flexPins[i]);
    int calibrated = map(rawVal, minVals[i], maxVals[i], 0, 4095);
    calibrated = constrain(calibrated, 0, 4095);

    Serial.print(calibrated);
    if (i < 4) Serial.print(",");  // Print comma except after last value
  }
  Serial.println();  // New line after all 5 sensor values
  delay(500);        // Delay 500 ms between readings
}

