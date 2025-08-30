import threading
from tkinter import Tk, Label, BooleanVar, Checkbutton
import pygame
from fps_booster import MAXit

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("FPS Demonstration")
clock = pygame.time.Clock()

fps_limit = 30
fps_booster_enabled = False

ball = {"x": 100, "y": 100, "radius": 20, "x_vel": 5, "y_vel": 5}

def toggle_fps_booster():
    global fps_booster_enabled, fps_limit
    if fps_booster_enabled:
        print("FPS Booster turned OFF.")
        fps_booster_enabled = False
        fps_limit = 30
    else:
        print("FPS Booster turned ON.")
        fps_booster_enabled = True
        fps_limit = 60
        threading.Thread(target=MAXit, daemon=True).start()

def game_loop():
    global ball, fps_booster_enabled, fps_limit
    running = True
    font = pygame.font.SysFont("Arial", 24)

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill(WHITE)
 
        ball["x"] += ball["x_vel"]
        ball["y"] += ball["y_vel"]

        if ball["x"] <= 0 or ball["x"] + ball["radius"] * 2 >= SCREEN_WIDTH:
            ball["x_vel"] *= -1
        if ball["y"] <= 0 or ball["y"] + ball["radius"] * 2 >= SCREEN_HEIGHT:
            ball["y_vel"] *= -1

        pygame.draw.circle(screen, BLUE, (ball["x"], ball["y"]), ball["radius"])

        fps = int(clock.get_fps())
        fps_text = f"FPS: {fps} ({'Boosted' if fps_booster_enabled else 'Normal'})"
        fps_surface = font.render(fps_text, True, BLACK if fps_booster_enabled else BLUE)
        screen.blit(fps_surface, (10, 10))

        pygame.display.update()

        clock.tick(fps_limit)

    pygame.quit()

def create_ui():
    root = Tk()
    root.title("MAXit FPS Booster")

    label = Label(root, text="FPS Booster Control", font=("Arial", 16))
    label.pack(pady=10)

    toggle_var = BooleanVar()
    toggle_var.set(False)
    toggle_button = Checkbutton(root, text="Enable FPS Booster", font=("Arial", 12),
                                 variable=toggle_var, command=toggle_fps_booster)
    toggle_button.pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    threading.Thread(target=game_loop, daemon=True).start()
    create_ui()

