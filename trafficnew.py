from machine import Pin
from time import sleep

# --- Fungsi bantu ---
def all_off():
    """Mematikan semua lampu"""
    for lamp in [M1, K1, H1, M2, K2, H2, M3, K3, H3, M4, K4, H4]:
        lamp.off()

def set_traffic(merah=[], kuning=[], hijau=[]):
    """Mengatur lampu: merah/kuning/hijau adalah list pin yang mau dinyalakan"""
    all_off()
    for m in merah:
        m.on()
    for k in kuning:
        k.on()
    for h in hijau:
        h.on()

def blink_kuning(kuning_pins, jumlah=3, delay=0.5):
    """Berkedipkan lampu kuning"""
    for _ in range(jumlah):
        for k in kuning_pins:
            k.on()
        sleep(delay)
        for k in kuning_pins:
            k.off()
        sleep(delay)

# --- Deklarasi pin ---
# Utara
M2 = Pin(15, Pin.OUT)
K2 = Pin(16, Pin.OUT)
H2 = Pin(17, Pin.OUT)

# Selatan
M4 = Pin(18, Pin.OUT)
K4 = Pin(19, Pin.OUT)
H4 = Pin(21, Pin.OUT)

# Timur
M1 = Pin(12, Pin.OUT)
K1 = Pin(13, Pin.OUT)
H1 = Pin(14, Pin.OUT)

# Barat
M3 = Pin(25, Pin.OUT)
K3 = Pin(26, Pin.OUT)
H3 = Pin(27, Pin.OUT)

# --- Durasi (detik) ---
HIJAU_TIME = 5
MERAH_TIME = 1
RESET_TIME = 2

while True:
    # --- Fase 1: Timur & Barat Hijau ---
    set_traffic(merah=[M2, M4], hijau=[H1, H3])
    sleep(HIJAU_TIME)

    # Kuning berkedip Timur & Barat
    blink_kuning([K1, K3])

    # Semua merah
    set_traffic(merah=[M1, M2, M3, M4])
    sleep(MERAH_TIME)

    # --- Fase 2: Utara & Selatan Hijau ---
    set_traffic(merah=[M1, M3], hijau=[H2, H4])
    sleep(HIJAU_TIME)

    # Kuning berkedip Utara & Selatan
    blink_kuning([K2, K4])

    # Semua merah
    set_traffic(merah=[M1, M2, M3, M4])
    sleep(MERAH_TIME)
    
    # --- Reset: semua lampu mati ---
    all_off()
    sleep(RESET_TIME)
