import pgzrun
from src import MP

WIDTH = MP.WIDTH
HEIGHT = MP.HEIGHT


def update():
    MP.update()


def draw():
    MP.draw(screen)


pgzrun.go()
