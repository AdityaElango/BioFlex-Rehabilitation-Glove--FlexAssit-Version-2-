import serial
import time
import gradio as gr

SERIAL_PORT = 'COM10'  # Update if needed
BAUD_RATE = 115200

calibration = {
    'Sensor1': {'min': 2013, 'max': 2239},
    'Sensor2': {'min': 1088, 'max': 1323},
    'Sensor3': {'min': 1088, 'max': 1331},
    'Sensor4': {'min': 973,  'max': 1325},
    'Sensor5': {'min': 1159, 'max': 1390}
}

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

def map_to_tardieu(value, min_val, max_val):
    scaled = (value - min_val) / (max_val - min_val) * 5
    return round(min(max(scaled, 0), 5))

def read_serial_live():
    ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
    time.sleep(2)
    while True:
        try:
            line = ser.readline().decode('utf-8').strip()
            if not line:
                continue
            values = line.split(',')
            if len(values) == 5:
                raw_vals = [int(v) for v in values]
                mas_vals = []
                tardieu_vals = []
                for i, sensor in enumerate(['Sensor1', 'Sensor2', 'Sensor3', 'Sensor4', 'Sensor5']):
                    min_val = calibration[sensor]['min']
                    max_val = calibration[sensor]['max']
                    mas_vals.append(map_to_mas(raw_vals[i], min_val, max_val))
                    tardieu_vals.append(map_to_tardieu(raw_vals[i], min_val, max_val))

                yield (
                    str(raw_vals),
                    str(mas_vals),
                    str(tardieu_vals)
                )
        except Exception:
            # Ignore decode or value errors, continue reading
            continue
        time.sleep(0.1)  # control update rate

with gr.Blocks() as demo:
    gr.Markdown("# 🧤 Live Flex Sensor Data with MAS & Tardieu Conversion")

    with gr.Row():
        raw_text = gr.Textbox(label="Raw Sensor Values")
        mas_text = gr.Textbox(label="MAS Values")
        tardieu_text = gr.Textbox(label="Tardieu Values")

    start_btn = gr.Button("Start Monitoring")

    # Start streaming on button click, update every ~0.1 seconds automatically
    start_btn.click(
        fn=read_serial_live,
        inputs=[],
        outputs=[raw_text, mas_text, tardieu_text]
    )

demo.launch()
