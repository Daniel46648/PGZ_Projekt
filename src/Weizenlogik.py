"""Weizen: wachsen, zeichnen und ernten."""
import pygame

WACHSZEIT = 10      # Sekunden pro Phase
REIF = 4            # letzte Phase, ab hier kann geerntet werden
ERTRAG = 25         # Geld pro geerntetem Feld

# Die Nummern sind die gleichen wie in docs/karte_felder.png
# Rect(x, y, Breite, Höhe) in Welt-Koordinaten
felder = {
    1:  {"rect": pygame.Rect(200, 220, 460, 500),   "phase": 1, "zeit": 0},
    2:  {"rect": pygame.Rect(780, 220, 460, 500),   "phase": 1, "zeit": 0},
    8:  {"rect": pygame.Rect(780, 880, 460, 420),   "phase": 1, "zeit": 0},
    17: {"rect": pygame.Rect(1360, 3290, 460, 500), "phase": 1, "zeit": 0},
}


def update(dt):
    # dt = Sekunden seit dem letzten Bild
    for feld in felder.values():
        if feld["phase"] < REIF:
            feld["zeit"] += dt
            if feld["zeit"] >= WACHSZEIT:
                feld["phase"] += 1
                feld["zeit"] = 0


def draw(screen, camera_x, camera_y):
    for nummer, feld in felder.items():
        bild = f"weizen/feld{nummer:02}_phase{feld['phase']}"
        x = feld["rect"].x - camera_x
        y = feld["rect"].y - 20 - camera_y   # Bilder beginnen 20 Pixel über dem Feld
        screen.blit(bild, (x, y))


def ernten(x, y):
    # Gibt das verdiente Geld zurück (0, wenn es nichts zu ernten gibt)
    for feld in felder.values():
        if feld["rect"].collidepoint(x, y) and feld["phase"] == REIF:
            feld["phase"] = 1
            feld["zeit"] = 0
            return ERTRAG
    return 0
