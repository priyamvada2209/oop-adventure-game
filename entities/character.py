import pygame as pg

class Character(pg.sprite.Sprite):
    def __init__(self,name):
        super().__init__()
        self.name = name
        self.attack_power = 30
        self.max_health = 100
        self.health = 100  
        self.attack_line_target = None
        self.attack_line_timer = 0
        self.attack_line_duration = 0.12


    @property
    def health(self):
        return self._health

    @health.setter
    def health(self,value):
        if value<=0:
            self._health = 0
        elif value>self.max_health:
            self._health= self.max_health
        else:
            self._health = value

    def is_alive(self):
        return self.health>0

    def take_damage(self,amount):
        self.health -=amount
        print(f"{self.name} remaining health is {self.health}")

    def attack(self,target):
        if not self.is_alive() or not target.is_alive():
            return False

        attack_range = getattr(self, "attack_range", None)
        if attack_range is not None and hasattr(self, "rect") and hasattr(target, "rect"):
            distance = pg.math.Vector2(target.rect.center).distance_to(self.rect.center)
            if distance > attack_range:
                return False

        print(f"{self.name} attacks {target.name}")
        target.take_damage(self.attack_power)
        self.attack_line_target = target
        self.attack_line_timer = self.attack_line_duration
        return True

    def update_attack_effect(self, dt):
        self.attack_line_timer = max(0, self.attack_line_timer - dt)
