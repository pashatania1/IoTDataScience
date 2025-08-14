from machine import Pin     # Import modul untuk mengontrol pin GPIO
from time import sleep      # Import fungsi delay

ledh1 = Pin(15, Pin.OUT)    # Pin GPIO 15 sebagai output (LED hijau)
ledk1 = Pin(16, Pin.OUT)	# Pin GPIO 16 sebagai output (LED kuning)
ledm1 = Pin(17, Pin.OUT)	# Pin GPIO 17 sebagai output (LED merah)

while True:                 #Loop tak terbatas
    ledh1.off() 			#led merah on
    ledk1.off()
    ledm1.on()
    print("red on")             
    sleep(1)              	
    
    ledh1.off() 			#led kuning on
    ledk1.on()
    ledm1.off()
    print("yellow on")           
    sleep(1)              	

    ledh1.on() 				#led hijau on
    ledk1.off()
    ledm1.off()
    print("green on")          
    sleep(1)     
