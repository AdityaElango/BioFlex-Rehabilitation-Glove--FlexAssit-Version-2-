#include <Servo.h>

Servo servos[5]; // Array of 5 servos

int selectedServo = -1;
int angle = 0;

void setup() {
  Serial.begin(9600);
  servos[0].attach(A0);
  servos[1].attach(A1);
  servos[2].attach(A2);
  servos[3].attach(A3);
  servos[4].attach(A4);

  Serial.println("Enter servo number (1-5):");
}

void loop() {
  if (Serial.available()) {
    String input = Serial.readStringUntil('\n');
    input.trim(); // Remove spaces/newlines

    // If waiting for servo number
    if (selectedServo == -1) {
      int num = input.toInt();
      if (num >= 1 && num <= 5) {
        selectedServo = num - 1;
        Serial.print("Selected Servo ");
        Serial.println(num);
        Serial.println("Enter angle (0-180):");
      } else {
        Serial.println("Invalid servo number. Enter 1 to 5:");
      }
    }
    // If waiting for angle
    else {
      angle = input.toInt();
      if (angle >= 0 && angle <= 180) {
        servos[selectedServo].write(angle);
        Serial.print("Moved Servo ");
        Serial.print(selectedServo + 1);
        Serial.print(" to ");
        Serial.print(angle);
        Serial.println(" degrees.");

        // Reset selection
        selectedServo = -1;
        Serial.println("Enter servo number (1-5):");
      } else {
        Serial.println("Invalid angle. Enter angle between 0 and 180:");
      }
    }
  }
}
