import pygame
from controller.game_controller import GameController


def main():
    pygame.init()
    pygame.display.set_caption("Projet Python - Jeu de course 2D")
    
    pygame.mixer.init()
    pygame.mixer.music.load("Musique.waw")
    pygame.mixer.music.set_volume(0.05)
    pygame.mixer.music.play(-1)

    controller = GameController()
    controller.run()

    pygame.mixer.music.stop()
    pygame.quit()


if __name__ == "__main__":
    main()
