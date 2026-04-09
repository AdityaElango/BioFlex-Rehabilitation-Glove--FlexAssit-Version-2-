import serial
import pandas as pd
import time

# CONFIGURATION
SERIAL_PORT = 'COM10'       # Update this if needed
BAUD_RATE = 115200
SAMPLES_TO_COLLECT = 10000
OUTPUT_RAW = 'flex_sensor_data.csv'
OUTPUT_MAS = 'flex_sensor_data_MAS.csv'
OUTPUT_TARDIEU = 'flex_sensor_data_Tardieu.csv'

# Calibration: Replace these with your real min/max
calibration = {
    'Sensor1': {'min': 2013, 'max': 2239},
    'Sensor2': {'min': 1088, 'max': 1323},
    'Sensor3': {'min': 1088, 'max': 1331},
    'Sensor4': {'min': 973,  'max': 1325},
    'Sensor5': {'min': 1159, 'max': 1390}
}

# MAS mapping
def map_to_mas(value, min_val, max_val):
    scaled = (value - min_val) / (max_val - min_val) * 5.5
    if scaled < 0.5:
        return 0
    elif scaled < 1.5:
        return 1
    elif scaled < 2.5:
        return '1+'
    elif scaled < 3.5:
        return 2
    elif scaled < 4.5:
        return 3
    else:
        return 4

# Tardieu mapping
def map_to_tardieu(value, min_val, max_val):
    scaled = (value - min_val) / (max_val - min_val) * 5
    return round(min(max(scaled, 0), 5))

def main():
    print(f"Opening serial port {SERIAL_PORT} at {BAUD_RATE} baud...")
    ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
    time.sleep(2)

    raw_data = []
    mas_data = []
    tardieu_data = []

    print(f"Collecting {SAMPLES_TO_COLLECT} samples...\n")

    while len(raw_data) < SAMPLES_TO_COLLECT:
        line = ser.readline().decode('utf-8').strip()
        if not line:
            continue

        values = line.split(',')
        if len(values) == 5:
            try:
                row = [int(v) for v in values]
                raw_data.append(row)

                mas_row = []
                tardieu_row = []

                for i, sensor in enumerate(['Sensor1', 'Sensor2', 'Sensor3', 'Sensor4', 'Sensor5']):
                    min_val = calibration[sensor]['min']
                    max_val = calibration[sensor]['max']
                    mas_row.append(map_to_mas(row[i], min_val, max_val))
                    tardieu_row.append(map_to_tardieu(row[i], min_val, max_val))

                mas_data.append(mas_row)
                tardieu_data.append(tardieu_row)

                print(f"Sample {len(raw_data)}: {row} → MAS: {mas_row}, Tardieu: {tardieu_row}")

            except ValueError:
                pass

    ser.close()

    # Save files
    columns = ['Sensor1', 'Sensor2', 'Sensor3', 'Sensor4', 'Sensor5']
    pd.DataFrame(raw_data, columns=columns).to_csv(OUTPUT_RAW, index=False)
    pd.DataFrame(mas_data, columns=columns).to_csv(OUTPUT_MAS, index=False)
    pd.DataFrame(tardieu_data, columns=columns).to_csv(OUTPUT_TARDIEU, index=False)

    print("\n✅ Data collection and conversion complete.")
    print(f"- Raw data saved to: {OUTPUT_RAW}")
    print(f"- MAS data saved to: {OUTPUT_MAS}")
    print(f"- Tardieu data saved to: {OUTPUT_TARDIEU}")

if __name__ == "__main__":
    main()
