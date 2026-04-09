import pandas as pd

# Load the raw sensor data
file_path = 'flex_sensor_data.csv'
df = pd.read_csv(file_path)

# --- Define Calibration Ranges (Average Min-Max from your calibration) ---
calibration = {
    'Sensor1': {'min': 2013, 'max': 2239},
    'Sensor2': {'min': 1088, 'max': 1323},
    'Sensor3': {'min': 1088, 'max': 1331},
    'Sensor4': {'min': 973,  'max': 1325},
    'Sensor5': {'min': 1159, 'max': 1390}
}

# --- Mapping Functions ---

# Modified Ashworth Scale (0, 1, 1+, 2, 3, 4)
def map_to_mas(value, min_val, max_val):
    scaled = (value - min_val) / (max_val - min_val) * 5.5  # scale to 0–5.5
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

# Tardieu Scale (0 to 5)
def map_to_tardieu(value, min_val, max_val):
    scaled = (value - min_val) / (max_val - min_val) * 5
    return round(min(max(scaled, 0), 5))

# --- Convert to MAS ---
df_mas = df.copy()
for sensor in calibration:
    min_val = calibration[sensor]['min']
    max_val = calibration[sensor]['max']
    df_mas[sensor] = df[sensor].apply(lambda x: map_to_mas(x, min_val, max_val))

# --- Convert to Tardieu ---
df_tardieu = df.copy()
for sensor in calibration:
    min_val = calibration[sensor]['min']
    max_val = calibration[sensor]['max']
    df_tardieu[sensor] = df[sensor].apply(lambda x: map_to_tardieu(x, min_val, max_val))

# --- Save to new CSVs ---
df_mas.to_csv('flex_sensor_data_MAS.csv', index=False)
df_tardieu.to_csv('flex_sensor_data_Tardieu.csv', index=False)

print("✅ Converted data saved as:")
print("  - flex_sensor_data_MAS.csv")
print("  - flex_sensor_data_Tardieu.csv")
