from entities.character import Character
import pygame as pg

class Enemy(Character):
    def __init__(self,name):
        super().__init__(name)
        self.image = pg.image.load("assets/images/Dwaekki.jpg").convert()
        self.image= pg.transform.scale(self.image, (75,75))
        self.rect = self.image.get_rect(center=(900,300))
        self.target = None
        self.speed = 150
        self.attack_range = 200
        self.attack_cooldown = 1.5
        self.attack_timer = 0

    def update(self, dt):
        self.update_attack_effect(dt)
        if self.target is None or not self.is_alive() or not self.target.is_alive():
            return

        to_target = pg.math.Vector2(self.target.rect.center) - self.rect.center
        distance = to_target.length()

        if distance <= self.attack_range:
            self.attack_timer -= dt
            if self.attack_timer <= 0:
                self.attack(self.target)
                self.attack_timer = self.attack_cooldown
        elif distance > 0:
            direction = to_target.normalize()
            self.rect.center += direction * self.speed * dt
