import pgzrun
import time
import pygame
import pgzero.game
from src import MP
from src import UI

# Fullscreen ohne Titelleiste
pgzero.game.DISPLAY_FLAGS = pygame.FULLSCREEN

WIDTH = MP.WIDTH
HEIGHT = MP.HEIGHT

#UI section
money = 100
moneypermin = 0
sales_history = []


def get_money_per_min():
    global sales_history
    now = time.time()
    sales_history.append(now)


def update():
    MP.update()


def draw():
    MP.draw(screen)
    UI.draw_ui(screen, HEIGHT, money, moneypermin)


def on_key_down(key):
    # Escape beendet das Spiel
    if key == keys.ESCAPE:
        raise SystemExit


pgzrun.go()
