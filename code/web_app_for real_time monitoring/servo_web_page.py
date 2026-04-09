import gradio as gr
import serial
import time

# Change COM port accordingly
arduino = serial.Serial('COM10', 9600, timeout=1)
time.sleep(2)  # Wait for Arduino reset

def send_to_arduino(servo_num, scale_type, value):
    message = f"SERVO {servo_num} {scale_type.upper()} {value}\n"
    arduino.write(message.encode())

    time.sleep(1)
    response = arduino.read_all().decode().strip()
    return f"Sent: {message.strip()}\nArduino says: {response}"

with gr.Blocks() as demo:
    gr.Markdown("## Control Individual Servos with MAS or Tardieu Scale")

    servo_num = gr.Dropdown(choices=[1, 2, 3, 4, 5], label="Select Servo (1-5)")
    scale_type = gr.Radio(["MAS", "TARDIEU"], label="Select Scale")
    value_input = gr.Textbox(label="Enter Scale Value (e.g., 1+, 2, 4)")

    output = gr.Textbox(label="Arduino Response")

    send_btn = gr.Button("Send Command")
    send_btn.click(send_to_arduino, inputs=[servo_num, scale_type, value_input], outputs=output)

demo.launch()
