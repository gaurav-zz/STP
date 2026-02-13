
from hx711_gpio import HX711
from machine import Pin
import time

# ============ SETTINGS ============
OFFSET = 383303
SCALE = -103.64
FILE = "data.csv"
SAVE_EVERY = 10         # Save every N samples
# ==================================

# Setup hardware
pin_OUT = Pin(26, Pin.IN, pull=Pin.PULL_DOWN)
pin_SCK = Pin(27, Pin.OUT)
hx = HX711(pin_SCK, pin_OUT)
led = Pin("LED", Pin.OUT)

# Create file if doesn't exist
try:
    f = open(FILE, 'r')
    f.close()
    print(f"Appending to {FILE}")
except:
    f = open(FILE, 'w')
    f.write("sample,time_ms,kg,g\n")
    f.close()
    print(f"Created {FILE}")

# Ready indication
led.on()
time.sleep(0.3)
led.off()

# Main loop
count = 0
buffer = []

while True:
    try:
        raw = hx.read()
        kg = (raw - OFFSET) / SCALE / 1000.0
        g = kg * 1000
        t = time.ticks_ms()

        buffer.append(f"{count},{t},{kg:.3f},{g:.1f}\n")
        count += 1

        if len(buffer) >= SAVE_EVERY:
            f = open(FILE, 'a')
            f.write("".join(buffer))   # ✅ FIX
            f.close()

            print(f"[{count:06d}] {kg:.3f} kg - Saved")
            buffer = []
            led.toggle()

    except Exception as e:
        if buffer:
            f = open(FILE, 'a')
            f.write("".join(buffer))   # ✅ FIX
            f.close()
        print(f"Error: {e}")
        time.sleep(1)

