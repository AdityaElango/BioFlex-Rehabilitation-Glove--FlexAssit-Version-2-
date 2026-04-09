import serial
import pandas as pd
import time

# Replace with your ESP32 serial port name
SERIAL_PORT = 'COM10'    # Windows example: 'COM3'
# SERIAL_PORT = '/dev/ttyUSB0'  # Linux example
BAUD_RATE = 115200
SAMPLES_TO_COLLECT = 10000

def main():
    print(f"Opening serial port {SERIAL_PORT} at {BAUD_RATE} baud...")
    ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
    time.sleep(2)  # Wait for ESP32 to reset

    data = []
    print(f"Collecting {SAMPLES_TO_COLLECT} samples...")
    while len(data) < SAMPLES_TO_COLLECT:
        line = ser.readline().decode('utf-8').strip()
        if not line:
            continue
        # Check if line contains exactly 5 comma-separated values
        values = line.split(',')
        if len(values) == 5:
            try:
                row = [int(v) for v in values]
                data.append(row)
                print(f"Sample {len(data)}: {row}")
            except ValueError:
                # Ignore lines with non-integer values
                pass

    ser.close()
    print("Data collection complete. Saving to flex_sensor_data.csv")

    # Save to CSV with header
    df = pd.DataFrame(data, columns=[
        'Sensor1', 'Sensor2', 'Sensor3', 'Sensor4', 'Sensor5'])
    df.to_csv('flex_sensor_data.csv', index=False)

    print("Saved flex_sensor_data.csv")

if __name__ == "__main__":
    main()
