from machine import Pin     # Import modul untuk mengontrol pin GPIO
from time import sleep      # Import fungsi delay

ledh1 = Pin(15, Pin.OUT)    # Pin GPIO 15 sebagai output (LED hijau)
ledk1 = Pin(16, Pin.OUT)	# Pin GPIO 16 sebagai output (LED kuning)
ledm1 = Pin(17, Pin.OUT)	# Pin GPIO 17 sebagai output (LED merah)

ledm3 = Pin(18, Pin.OUT)
ledk3 = Pin(19, Pin.OUT)
ledh3 = Pin(21, Pin.OUT)

while True:                 #Loop tak terbatas
    #kanan-kiri dari H1 ke H3
    ledh1.on() 				
    ledk1.off()
    ledm1.off()
    ledm3.off() 			
    ledk3.off()
    ledh3.off()
    sleep(1)
    
    ledh1.off() 			
    ledk1.on()
    ledm1.off()
    ledm3.off() 			
    ledk3.off()
    ledh3.off()            
    sleep(1)
    
    ledh1.off() 			
    ledk1.off()
    ledm1.on()
    ledm3.off() 			
    ledk3.off()
    ledh3.off()            
    sleep(1)
    
    ledh1.off() 			
    ledk1.off()
    ledm1.off()
    ledm3.on() 			
    ledk3.off()
    ledh3.off()            
    sleep(1)
    
    ledh1.off() 			
    ledk1.off()
    ledm1.off()
    ledm3.off() 			
    ledk3.on()
    ledh3.off()            
    sleep(1)
    
    ledh1.off() 			
    ledk1.off()
    ledm1.off()
    ledm3.off() 			
    ledk3.off()
    ledh3.on()            
    sleep(1)
    
    ledh1.off() 			
    ledk1.off()
    ledm1.off()
    ledm3.off() 			
    ledk3.off()
    ledh3.off()            
    sleep(1)
    
    #menyala semua
    for x in range(6):
        ledh1.on() 				
        ledk1.on()
        ledm1.on()
        ledm3.on() 			
        ledk3.on()
        ledh3.on()            
        sleep(1)
        
        ledh1.off() 			
        ledk1.off()
        ledm1.off()
        ledm3.off() 			
        ledk3.off()
        ledh3.off()            
        sleep(1)
    
    #menyala dari tengah M1&M3 ke H1&H3
    for x in range(6):
        ledh1.off() 			
        ledk1.off()
        ledm1.on()
        ledm3.on() 			
        ledk3.off()
        ledh3.off()            
        sleep(1)
        
        ledh1.off() 			
        ledk1.on()
        ledm1.off()
        ledm3.off() 			
        ledk3.on()
        ledh3.off()            
        sleep(1)
        
        ledh1.on() 			
        ledk1.off()
        ledm1.off()
        ledm3.off() 			
        ledk3.off()
        ledh3.on()            
        sleep(1)
        
        ledh1.off() 			
        ledk1.off()
        ledm1.off()
        ledm3.off() 			
        ledk3.off()
        ledh3.off()            
        sleep(1)
    
