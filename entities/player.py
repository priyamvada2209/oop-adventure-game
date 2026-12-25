import pygame as pg
from entities.character import Character

class Player(Character):
    def __init__(self,name,screen_rect):
        super().__init__(name)
        self.attack_power = 10
        self.image = pg.image.load("assets/images/Bbokari.jpg").convert()
        self.image= pg.transform.scale(self.image, (75,75))
        self.rect = self.image.get_rect(center=(100,300))
        self.screen_rect = screen_rect
        self.target = None
        self.speed = 300 
        self.attack_range = 300

    def update(self,dt):
        self.update_attack_effect(dt)
        keys = pg.key.get_pressed()
        direction = pg.math.Vector2()
        if not self.is_alive():
            return
        
        direction.x = int(keys[pg.K_RIGHT]) - int(keys[pg.K_LEFT]) 
        direction.y = int(keys[pg.K_DOWN]) - int(keys[pg.K_UP])

        self.rect.center += direction*self.speed*dt
        
        self.rect.clamp_ip(self.screen_rect)     

  


