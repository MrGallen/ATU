import serial
import serial.tools.list_ports
import time

def find_microbit():
    ports = serial.tools.list_ports.comports()
    for port in ports:
        if ("VID:PID=0D28:0204" in port.hwid) or ("mbed Serial" in port.description):
            return port.device
    return None


microbit_port = find_microbit()
if microbit_port is None:
    print("No micro:bit found. Please check the connection.")
    exit()

print(f"Micro:bit found on {microbit_port}")

ser = serial.Serial(microbit_port, 115200, timeout=1)

# Open a file for reading/writing ('w+' overwrites existing file)
'''
with open("microbit_data.csv", "w+") as file:
    # Write header manually
    file.write("Timestamp,Temperature (°C),Light Level\n")
'''

try:
    while True:
        line = ser.readline().decode("utf-8").strip()

        if line:
            print("Received:", line)
            try:
                parts = line.split("-")
                print(parts)
                temp = parts[1].strip()
                light = parts[3].strip()
                timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
               
                # Write a comma-separated line
                with open("microbit_data.csv", "a+") as file:
                    file.write(f"{timestamp},{temp},{light}\n")
            except (IndexError, ValueError):
                print("Malformed line:", line)

except KeyboardInterrupt:
    print("\nStopped by user.")

ser.close()
