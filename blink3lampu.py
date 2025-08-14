from machine import Pin     # Import modul untuk mengontrol pin GPIO
from time import sleep      # Import fungsi delay

ledh1 = Pin(15, Pin.OUT)    # Pin GPIO 2 sebagai output (terhubung ke LED)
ledk1 = Pin(16, Pin.OUT)
ledm1 = Pin(17, Pin.OUT)

while True:                 # Loop tak terbatas
    ledh1.on() 				#led.value(1)  # Nyalakan LED (HIGH)
    ledk1.on()
    ledm1.on()
    print("on")             # Cetak status ke Serial Monitor
    sleep(1)              	# Tunggu 0.5 detik
    
    ledh1.off() 			#led.value(0) # Matikan LED (LOW)
    ledk1.off()
    ledm1.off()
    print("off")            # Cetak status
    sleep(1)              	# Tunggu 0.5 detik
