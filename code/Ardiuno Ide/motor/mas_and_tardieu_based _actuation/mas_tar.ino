#include <Servo.h>

Servo servos[5];

void setup() {
  Serial.begin(9600);

  servos[0].attach(A0); // Servo 1
  servos[1].attach(A4); // Servo 2
  servos[2].attach(A3); // Servo 3
  servos[3].attach(A1); // Servo 4
  servos[4].attach(A2); // Servo 5

  Serial.println("Select servo (1-5):");
}

String input = "";
int selectedServo = -1;  // no servo selected yet
String mode = "";
bool waitingForServo = true;
bool waitingForMode = false;
bool waitingForValue = false;

void loop() {
  if (Serial.available()) {
    input = Serial.readStringUntil('\n');
    input.trim();

    if (waitingForServo) {
      int servoNum = input.toInt();
      if (servoNum >= 1 && servoNum <= 5) {
        selectedServo = servoNum - 1;  // zero based index
        Serial.print("Servo ");
        Serial.print(servoNum);
        Serial.println(" selected.");
        Serial.println("Select scale: Type 'MAS' or 'TARDIEU'");
        waitingForServo = false;
        waitingForMode = true;
      } else {
        Serial.println("Invalid servo. Enter number 1 to 5:");
      }
    }
    else if (waitingForMode) {
      if (input.equalsIgnoreCase("MAS") || input.equalsIgnoreCase("TARDIEU")) {
        mode = input;
        Serial.print("Enter ");
        Serial.print(mode);
        Serial.println(" value:");
        waitingForMode = false;
        waitingForValue = true;
      } else {
        Serial.println("Invalid scale. Type 'MAS' or 'TARDIEU':");
      }
    }
    else if (waitingForValue) {
      int angle = -1;

      if (mode == "MAS") {
        if (input == "0") angle = 0;
        else if (input == "1") angle = 30;
        else if (input == "1+") angle = 60;
        else if (input == "2") angle = 90;
        else if (input == "3") angle = 135;
        else if (input == "4") angle = 180;
        else {
          Serial.println("Invalid MAS value. Use 0, 1, 1+, 2, 3, 4:");
          return;
        }
      }
      else if (mode == "TARDIEU") {
        int val = input.toInt();
        if (val >= 0 && val <= 5) {
          angle = val * 36;
        } else {
          Serial.println("Invalid TARDIEU value. Use 0 to 5:");
          return;
        }
      }

      if (angle >= 0 && selectedServo >= 0 && selectedServo < 5) {
        servos[selectedServo].write(angle);
        Serial.print("Moved servo ");
        Serial.print(selectedServo + 1);
        Serial.print(" to ");
        Serial.print(angle);
        Serial.println(" degrees.");
      } else {
        Serial.println("Error: servo or angle invalid.");
      }

      // Reset all for next cycle
      Serial.println("\nSelect servo (1-5):");
      selectedServo = -1;
      mode = "";
      waitingForServo = true;
      waitingForValue = false;
    }
  }
}
