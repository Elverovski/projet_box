import pygame

pygame.init()
pygame.mixer.init()
CROWD = pygame.mixer.Sound("crowd.mp3")
ROMANTIC = pygame.mixer.Sound("romantic.mp3")

def playCrowd():
    while True:
        CROWD.play()

def playRomantic():
    while True:
        ROMANTIC.play()