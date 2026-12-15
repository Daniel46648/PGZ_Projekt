import pgzrun
import pygame
import pgzero.game
from src import MP

# Fullscreen ohne Titelleiste
pgzero.game.DISPLAY_FLAGS = pygame.FULLSCREEN

WIDTH = MP.WIDTH
HEIGHT = MP.HEIGHT


def update():
    MP.update()


def draw():
    MP.draw(screen)


def on_key_down(key):
    # Escape beendet das Spiel
    if key == keys.ESCAPE:
        raise SystemExit


pgzrun.go()
