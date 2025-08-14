from machine import Pin     # Import modul untuk mengontrol pin GPIO
from time import sleep      # Import fungsi delay

led = Pin(2, Pin.OUT)       # Pin 2 sebagai output (terhubung ke LED)

while True:                 # Loop tak terbatas
    led.on() #led.value(1)  # Nyalakan LED (HIGH)
    print("on")             # Cetak status ke Serial Monitor
    sleep(1)                # Tunggu 1 detik
    
    led.off() #led.value(0) # Matikan LED (LOW)
    print("off")            # Cetak status
    sleep(1)                # Tunggu 1 detik
