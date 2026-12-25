import pygame as pg

pg.init()

from entities.player import Player
from entities.enemy import Enemy


myfont = pg.font.SysFont("monospace", 15)

screen = pg.display.set_mode((1000,700))
pg.display.set_caption("The Adventure Begins")  
icon = pg.image.load("assets/images/icon.jpg")
pg.display.set_icon(icon)

# label = myfont.render("Welcome", 1 , "white")
all_sprites = pg.sprite.Group(Player("felix",screen.get_rect()),Enemy("changbin"))
player, enemy = all_sprites.sprites()
enemy.target = player
player.target = enemy

health_bar_width = 300
health_bar_height = 20
health_bar_y = 20

def draw_health_bar(character, x):
    # Clamp the displayed amount too, so the fill never extends past the border.
    health_ratio = max(0, min(character.health, character.max_health)) / character.max_health
    bar_rect = pg.Rect(x, health_bar_y, health_bar_width, health_bar_height)
    fill_rect = bar_rect.copy()
    fill_rect.width = round(health_bar_width * health_ratio)

    pg.draw.rect(screen, (70, 25, 25), bar_rect)  # background
    pg.draw.rect(screen, (255, 140, 0), fill_rect)  # remaining health
    pg.draw.rect(screen, (240, 240, 240), bar_rect, 2)  # border

def draw_attack_line(character):
    target = character.attack_line_target
    if character.attack_line_timer > 0 and target is not None:
        pg.draw.line(screen, (255, 255, 0), character.rect.center, target.rect.center, 4)


clock = pg.time.Clock()
running = True
dt = 0
game_over = False
end_message = ""
font = pg.font.SysFont("arial", 64, bold=True)

while running:
    dt = clock.tick(60)/1000
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        elif event.type == pg.KEYDOWN and event.key == pg.K_SPACE:
            player.attack(enemy)

    if not game_over:

        all_sprites.update(dt)
        screen.fill((63, 155, 11))


        all_sprites.draw(screen)
        draw_attack_line(player)
        draw_attack_line(enemy)
        draw_health_bar(player, 30)
        draw_health_bar(enemy, screen.get_width() - health_bar_width - 30)

        if player.health <=0:
            game_over = True
            end_message = "GAME OVER \n YOU LOST :("

        elif enemy.health <=0:
            game_over = True
            end_message ="YOU WON :)"

    else :
        screen.fill((10,34,104))
        text_surface = font.render(end_message, True, (255, 255, 255))
        text_rect = text_surface.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2))
        screen.blit(text_surface, text_rect)        

    #put work on the screen
    pg.display.update()

pg.quit()
