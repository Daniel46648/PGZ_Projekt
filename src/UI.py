"""In this Module I created the User Interface, and the linking
to the game logic. This Module was entirely made by Daniel."""
from pgzero.actor import Actor

money_icon = Actor("geld_32x32")

def draw_ui(screen, height, money, moneypermin):

    # Placing the Icon 20 pixels from the bottomleft corner
    money_icon.bottomleft = (20, height - 20)
    money_icon.draw()

    screen.draw.text(
        f"{money}$ ({moneypermin}$/min)",
        midleft=(money_icon.right + 10, money_icon.centery),
        fontsize = 30,
        color="white",
        owidth = 1.25,
        ocolor = "black"
    )
