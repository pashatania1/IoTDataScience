from machine import Pin     # Import modul untuk mengontrol pin GPIO
from time import sleep      # Import fungsi delay

ledm3 = Pin(18, Pin.OUT)
ledk3 = Pin(19, Pin.OUT)
ledh3 = Pin(21, Pin.OUT)

#utara ch2
M2 = Pin(15, Pin.OUT)		#CN2-3
K2 = Pin(16, Pin.OUT)		#CN2-2
H2 = Pin(17, Pin.OUT)		#CN2-1

#selatan ch4
M4 = Pin(18, Pin.OUT)		#CN4-3
K4 = Pin(19, Pin.OUT)		#CN4-2
H4 = Pin(21, Pin.OUT)		#CN4-1

#timur ch1
M1 = Pin(12, Pin.OUT)		#CN1-3
K1 = Pin(13, Pin.OUT)		#CN1-2
H1 = Pin(14, Pin.OUT)		#CN1-1

#barat ch3
M3 = Pin(25, Pin.OUT)		#CN3-3
K3 = Pin(26, Pin.OUT)		#CN3-2
H3 = Pin(27, Pin.OUT)		#CN3-1

while True :
    #Step1
    M2.on()
    K2.off()
    H2.off()
    
    M1.off()
    K1.off()
    H1.on()
    
    M4.on()
    K4.off()
    H4.off()
    
    M3.off()
    K3.off()
    H3.on()
    sleep(1)
    
    #Step2
    M2.on()
    K2.off()
    H2.off()
    
    M4.on()
    K4.off()
    H4.off()
    
    for x in range(3):
        M1.off()
        K1.on()
        H1.off()
        
        M3.off()
        K3.on()
        H3.off()
        sleep(0.3)
        
        M1.off()
        K1.off()
        H1.off()
        
        M3.off()
        K3.off()
        H3.off()
        sleep(0.3)
        
    #Step3
    M2.on()
    K2.off()
    H2.off()
    
    M1.on()
    K1.off()
    H1.off()
    
    M4.on()
    K4.off()
    H4.off()
    
    M3.on()
    K3.off()
    H3.off()
    sleep(0.5)
    
    #Step4
    M2.off()
    K2.off()
    H2.on()
    
    M1.on()
    K1.off()
    H1.off()
    
    M4.off()
    K4.off()
    H4.on()
    
    M3.on()
    K3.off()
    H3.off()
    sleep(1)
    
    #Step5
    M1.on()
    K1.off()
    H1.off()
    
    M3.on()
    K3.off()
    H3.off()
    
    for x in range(3):
        M2.off()
        K2.on()
        H2.off()
        
        M4.off()
        K4.on()
        H4.off()
        sleep(0.3)
        
        M2.off()
        K2.off()
        H2.off()
        
        M4.off()
        K4.off()
        H4.off()
        sleep(0.3)
        
    #Step6
    M2.on()
    K2.off()
    H2.off()
    
    M1.on()
    K1.off()
    H1.off()
    
    M4.on()
    K4.off()
    H4.off()
    
    M3.on()
    K3.off()
    H3.off()
    sleep(0.5)
    
    #Step7
    M2.off()
    K2.off()
    H2.off()
    
    M1.off()
    K1.off()
    H1.off()
    
    M4.off()
    K4.off()
    H4.off()
    
    M3.off()
    K3.off()
    H3.off()
    sleep(1)
