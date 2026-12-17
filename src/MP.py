from pgzero.builtins import Actor, keyboard, sounds, clock
import pygame
from src import Weizenlogik
WIDTH, HEIGHT = pygame.display.get_desktop_sizes()[0]

MAP_WIDTH = 4000
MAP_HEIGHT = 4000
SPEED = 8

# Position des Farmers auf der KARTE (Welt-Koordinaten)
world_x = 100
world_y = 70

camera_x = 0
camera_y = 0

player = Actor("farmer")



def update():
    global world_x, world_y, camera_x, camera_y

    # 1. Farmer in der Welt bewegen
    if keyboard.left or keyboard.a:
        world_x -= SPEED
    if keyboard.right or keyboard.d:
        world_x += SPEED
    if keyboard.up or keyboard.w:
        world_y -= SPEED
    if keyboard.down or keyboard.s:
        world_y += SPEED

    # 2. Farmer bleibt auf der Karte
    world_x = max(0, min(world_x, MAP_WIDTH))
    world_y = max(0, min(world_y, MAP_HEIGHT))

    # 3. Kamera zentriert auf den Farmer, aber nicht über den Kartenrand hinaus
    camera_x = world_x - WIDTH // 2
    camera_y = world_y - HEIGHT // 2
    camera_x = max(0, min(camera_x, MAP_WIDTH - WIDTH))
    camera_y = max(0, min(camera_y, MAP_HEIGHT - HEIGHT))


def draw(screen):
    # Hintergrund wird um die Kamera verschoben
    screen.blit("background", (-camera_x, -camera_y))

    # Weizen über der Karte, aber unter dem Farmer
    Weizenlogik.draw(screen, camera_x, camera_y)

    # Welt-Position -> Bildschirm-Position umrechnen, nur zum Zeichnen
    player.pos = (world_x - camera_x, world_y - camera_y)
    player.draw()