import pygame

class Alarm:
    def __init__(self):
        pygame.mixer.init()
        self.alarm_on = False
        self.sound = pygame.mixer.Sound("alarm.wav")

    def start(self):
        if not self.alarm_on:
            self.sound.play(-1)  # loop
            self.alarm_on = True

    def stop(self):
        if self.alarm_on:
            self.sound.stop()
            self.alarm_on = False
