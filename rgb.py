import pigpio
import time
 
pi = pigpio.pi()
 
def allumerBlanc(R, G, B):
    pi.write(R,0)
    pi.write(G,0)
    pi.write(B,0)
 
def allumerRouge(R, G, B):
   pi.write(R,0)
   pi.write(G,1)
   pi.write(B,1)

def eteindreTout(R, G, B):
   pi.write(R,1)
   pi.write(G,1)
   pi.write(B,1)
 
 
   
def allumerRgb_attack(R, G, B):
    while True:
        allumerBlanc(R,G,B)
        time.sleep(0.1) 
        eteindreTout(R,G,B)
        time.sleep(0.1)  

 
def allumerRgb_passif(R, G, B):
   while True:
      allumerRouge(R,G,B)
      time.sleep(0.1)
      eteindreTout(R,G,B)
      time.sleep(0.1)  


