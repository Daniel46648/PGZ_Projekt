import pgzrun

WIDTH = 1920
HEIGHT = 1080
FULLSCREEN = True

x = 0
y = 0
player = Actor("farmer", (400, 300))


def draw():
    screen.blit("background", (0,0))
    player.draw(x, y)
    if keyboard.left or keyboard.a:
        player.x -= 5
    if keyboard.right or keyboard.d:
        player.x += 5
    if keyboard.up or keyboard.w    :
        player.y -= 5
    if keyboard.down or keyboard.s  :
        player.y += 5

def update():
    pass
pgzrun.go()    





































pgzrun.go()