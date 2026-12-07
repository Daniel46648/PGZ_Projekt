import random
import pgzrun

# --- Einstellungen ---
WIDTH = 800
HEIGHT = 600
TITLE = "PGZ Projekt"

# --- Spielfiguren ---
spieler = Actor("alien_green")
spieler.pos = WIDTH // 2, HEIGHT - 60

meteore = []
punkte = 0
game_over = False


def neuer_meteor():
    bild = random.choice(["meteorbrown_med1", "meteorbrown_med2", "meteorgrey_med1", "meteorgrey_med2"])
    m = Actor(bild)
    m.pos = random.randint(20, WIDTH - 20), -20
    m.tempo = random.randint(3, 7)
    meteore.append(m)


def draw():
    screen.fill((20, 20, 40))
    spieler.draw()
    for m in meteore:
        m.draw()
    screen.draw.text(f"Punkte: {punkte}", (10, 10), fontsize=36, color="white")
    if game_over:
        screen.draw.text("GAME OVER - Leertaste = neu", center=(WIDTH // 2, HEIGHT // 2),
                         fontsize=50, color="red")


def update():
    global punkte, game_over
    if game_over:
        return

    # Steuerung
    if keyboard.left and spieler.left > 0:
        spieler.x -= 6
    if keyboard.right and spieler.right < WIDTH:
        spieler.x += 6

    # Meteore bewegen
    for m in meteore[:]:
        m.y += m.tempo
        if m.top > HEIGHT:
            meteore.remove(m)
            punkte += 1
        elif m.colliderect(spieler):
            spieler.image = "alien_hurt"
            game_over = True


def on_key_down(key):
    global punkte, game_over
    if key == keys.SPACE and game_over:
        meteore.clear()
        punkte = 0
        spieler.image = "alien_green"
        game_over = False


clock.schedule_interval(neuer_meteor, 0.8)

pgzrun.go()  # muss die letzte Zeile bleiben
