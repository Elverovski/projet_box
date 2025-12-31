import socket
import pigpio
import threading
import time
import paho.mqtt.client as pmc
import pygame

from servomoteur import *;
from rgb import *;
from sound import *;
 
PORT = 3320
BUFFER_SIZE = 1024
BROKER = "192.168.2.75"
TOPIC = "art-info"

 
R1,G1,B1 = 17, 27,22
R2,G2,B2 = 14,15,18
 
PIR = 16
 
SERVOMOTEUR1 = 25
SERVOMOTEUR2 = 8
SERVOMOTEUR3 = 7
SERVOMOTEUR4 = 12
FREQ = 50

pygame.init()
pygame.mixer.init()
ROUND_STARTING = pygame.mixer.Sound("smash.mp3")
CROWD = pygame.mixer.Sound("crowd.mp3")
ROMANTIC = pygame.mixer.Sound("romantic.mp3")

reaction_active = False

def connexion(client, userdata, flags, code, properties):
    if code == 0:
        print("Connected")
        client.subscribe(TOPIC)
    else:
        print("Code error %d\n", code)

def reception_msg(client, userdata, msg):
    global reaction_active

    if reaction_active:
        print("Ignoring")
        return

    reaction_active = True  

    try:
        message = msg.payload.decode()
        print("Received via MQTT:", message)

        if message == "1":
            # Mode passif
            thread_passif_rgb1 = threading.Thread(target=allumerRgb_passif, args=(R1, G1, B1,), daemon=True)
            thread_passif_rgb2 = threading.Thread(target=allumerRgb_passif, args=(R2, G2, B2,), daemon=True)

            thread_passif_servomoteur1 = threading.Thread(target=servomoteur_passif, args=(SERVOMOTEUR1,), daemon=True)
            thread_passif_servomoteur2 = threading.Thread(target=servomoteur_passif, args=(SERVOMOTEUR2,), daemon=True)
            thread_passif_servomoteur3 = threading.Thread(target=servomoteur_passif, args=(SERVOMOTEUR3,), daemon=True)
            thread_passif_servomoteur4 = threading.Thread(target=servomoteur_passif, args=(SERVOMOTEUR4,), daemon=True)

            thread_passif_soundRomantic = threading.Thread(target=playRomantic, daemon=True)

            thread_passif_rgb1.start()
            thread_passif_rgb2.start()
            thread_passif_servomoteur1.start()
            thread_passif_servomoteur2.start()
            thread_passif_servomoteur3.start()
            thread_passif_servomoteur4.start()
            thread_passif_soundRomantic.start()

            thread_passif_rgb1.join()
            thread_passif_rgb2.join()
            thread_passif_servomoteur1.join()
            thread_passif_servomoteur2.join()
            thread_passif_servomoteur3.join()
            thread_passif_servomoteur4.join()
            thread_passif_soundRomantic.join()
    finally:
        reaction_active = False  

def motion_function(gpio, edge, tick):
    global reaction_active

    if reaction_active:
        print("Motion detected, but another reaction is in process.")
        return

    reaction_active = True  

    try:
        print(gpio, edge, tick)
        print("Motion Detected")

        ROUND_STARTING.play()
        time.sleep(3.5)

        # Mode attack
        thread_soundCrowd = threading.Thread(target=playCrowd, daemon=True)
        thread_rgb1 = threading.Thread(target=allumerRgb_attack, args=(R1, G1, B1,), daemon=True)
        thread_rgb2 = threading.Thread(target=allumerRgb_attack, args=(R2, G2, B2,), daemon=True)

        thread_servomoteur1 = threading.Thread(target=servomoteur_attack, args=(SERVOMOTEUR1,), daemon=True)
        thread_servomoteur2 = threading.Thread(target=servomoteur_attack, args=(SERVOMOTEUR2,), daemon=True)
        thread_servomoteur3 = threading.Thread(target=servomoteur_attack, args=(SERVOMOTEUR3,), daemon=True)
        thread_servomoteur4 = threading.Thread(target=servomoteur_attack, args=(SERVOMOTEUR4,), daemon=True)

        thread_soundCrowd.start()
        thread_rgb1.start()
        thread_rgb2.start()
        thread_servomoteur1.start()
        thread_servomoteur2.start()
        thread_servomoteur3.start()
        thread_servomoteur4.start()

        thread_soundCrowd.join()
        thread_rgb1.join()
        thread_rgb2.join()
        thread_servomoteur1.join()
        thread_servomoteur2.join()
        thread_servomoteur3.join()
        thread_servomoteur4.join()
    finally:
        reaction_active = False

 
try:
    pi = pigpio.pi()
   
    #RGB 1
    pi.set_mode(R1,pigpio.OUTPUT)
    pi.set_mode(G1,pigpio.OUTPUT)
    pi.set_mode(B1,pigpio.OUTPUT)
   
    #RGB 2
    pi.set_mode(R2,pigpio.OUTPUT)
    pi.set_mode(G2,pigpio.OUTPUT)
    pi.set_mode(B2,pigpio.OUTPUT)
 
    #SERVOMOTEUR 1
    pi.set_mode(SERVOMOTEUR1,pigpio.OUTPUT)
    pi.set_PWM_frequency(SERVOMOTEUR1,FREQ)
    pi.set_PWM_range(SERVOMOTEUR1,100)
 
    #SERVOMOTEUR 2
    pi.set_mode(SERVOMOTEUR2,pigpio.OUTPUT)
    pi.set_PWM_frequency(SERVOMOTEUR2,FREQ)
    pi.set_PWM_range(SERVOMOTEUR2,100)
 
    #SERVOMOTEUR 3
    pi.set_mode(SERVOMOTEUR3,pigpio.OUTPUT)
    pi.set_PWM_frequency(SERVOMOTEUR3,FREQ)
    pi.set_PWM_range(SERVOMOTEUR3,100)
 
    #SERVOMOTEUR 4
    pi.set_mode(SERVOMOTEUR4,pigpio.OUTPUT)
    pi.set_PWM_frequency(SERVOMOTEUR4,FREQ)
    pi.set_PWM_range(SERVOMOTEUR4,100)
    
 
    #PIR
    pi.set_mode(PIR,pigpio.INPUT)

    #Mode Passif
    client = pmc.Client(pmc.CallbackAPIVersion.VERSION2)
    client.on_connect = connexion
    client.on_message = reception_msg

    client.connect(BROKER,PORT)
    client.subscribe(TOPIC)
    client.loop_start()
 
    socket_local = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    adr_local = ('', PORT)
 
    socket_local.bind(adr_local)
 
    print(f"Waiting instructions of the port {PORT}...")
   

    while True:
        buffer, adr_dist = socket_local.recvfrom(BUFFER_SIZE)
        message = buffer.decode().strip()
        print(message)

        if message == "start":
            client.publish(TOPIC, "1") 
            pi.callback(PIR, pigpio.EITHER_EDGE, motion_function)

        if message == "exit":
            break

 
except KeyboardInterrupt:
    print("Arrêt du programme")
    eteindreTout(R1, G1, B1)
    eteindreTout(R2, G2, B2)
    retour_position(SERVOMOTEUR1)
    retour_position(SERVOMOTEUR2)
    retour_position(SERVOMOTEUR3)
    retour_position(SERVOMOTEUR4)
    pi.stop()