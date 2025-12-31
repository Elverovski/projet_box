import pigpio
import time

 
SERVOMOTEUR1 = 25
SERVOMOTEUR2 = 8
SERVOMOTEUR3 = 7
SERVOMOTEUR4 = 1

FREQ = 50
 
pi = pigpio.pi()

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



 
def angle_to_duty_cycle(angle, servo):
    dc = angle / 180 * 10 + 2.5
    pi.set_PWM_dutycycle(servo,dc)


def retour_position(servo):
    angle_to_duty_cycle(0, servo)
 
 
def servomoteur_attack(servo):
    angle = 0
    count = 0
    while True:
        angle_to_duty_cycle(angle, servo)
        print(count)
        if(count == 0):
            angle = 10
            count += 1
            time.sleep(0.2)
        elif(count == 1):
            angle = 140
            count += 1
            time.sleep(0.2)
        else:
            angle = 10
            count = 0
            time.sleep(0.2)


def servomoteur_passif(servo):
    angle = 0
    count = 0
    while True:
        angle_to_duty_cycle(angle, servo)
        print(count)
        if(count == 0):
            angle = 10
            count += 1
            time.sleep(1)
        elif(count == 1):
            angle = 140
            count += 1
            time.sleep(2)
        else:
            angle = 10
            count = 0
            time.sleep(0.2)



