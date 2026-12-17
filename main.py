import pgzrun
import time
import pygame
import pgzero.game
from src import MP
from src import UI
from src import Weizenlogik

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


def update(dt):
    MP.update()
    Weizenlogik.update(dt)


def draw():
    MP.draw(screen)
    UI.draw_ui(screen, HEIGHT, money, moneypermin)


def on_key_down(key):
    global money

    # Escape beendet das Spiel
    if key == keys.ESCAPE:
        raise SystemExit

    # Leertaste erntet das Feld, auf dem der Farmer steht
    if key == keys.SPACE:
        money += Weizenlogik.ernten(MP.world_x, MP.world_y)


pgzrun.go()
