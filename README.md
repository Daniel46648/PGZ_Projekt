# PGZ_Projekt
Dies ist ein Gruppenprojekt, welches für die KSK von Daniel und Nils mit der Pygame Zero library programmiert wurde.

## Starten
```
py -m pip install pgzero
python spiel.py
```

## Ordner
| Ordner    | Inhalt                          | Verwendung im Code            |
|-----------|---------------------------------|-------------------------------|
| `images/` | Bilder (.png), Namen klein!     | `Actor("alien")`              |
| `sounds/` | Soundeffekte (.wav / .ogg)      | `sounds.explosion.play()`     |
| `music/`  | Hintergrundmusik (.ogg / .mp3)  | `music.play("thema")`         |
| `fonts/`  | Schriftarten (.ttf)             | `screen.draw.text(..., fontname="meinfont")` |

Dateinamen: nur Kleinbuchstaben, Zahlen und `_`, keine Leerzeichen oder Umlaute.

## Steuerung
Pfeiltasten links/rechts: Meteoren ausweichen. Leertaste nach Game Over: neu starten.
