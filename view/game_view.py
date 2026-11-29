import pygame
from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, TILE_SIZE,
    COLOR_BG, COLOR_TEXT, COLOR_ACCENT, COLOR_PANEL, COLOR_PANEL_BORDER,
    GameState
)
from model.game_model import GameModel



class GameView:

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.font = pygame.font.SysFont("Arial", 24)

    def draw(self, model: GameModel) -> None:

        self.screen.fill(COLOR_BG)
        if model.state == GameState.MENU:
            self._draw_menu(model)

        elif model.state == GameState.RACING:
            self._draw_racing(model)

        elif model.state == GameState.SELECT_CIRCUIT:
            self.draw_select_circuit(model)

        elif model.state == GameState.PAUSE:
            self.draw_pause(model)

        elif model.state == GameState.SELECT_PLAYER:
            self.draw_select_player(model)

        pygame.display.flip()


    def _draw_menu(self, model: GameModel) -> None:
        cx = WINDOW_WIDTH // 2

        title_surf = self.font.render(
            "Jeu de course 2D", True, COLOR_ACCENT)
        self.screen.blit(title_surf, title_surf.get_rect(center=(cx, 160)))

        options = [("JOUER (Enter)", GameState.RACING),
                   ("QUITTER (Escape)", None)]
        for i, (label, _) in enumerate(options):
            y = 320 + i * 80
            rect = pygame.Rect(cx - 140, y - 25, 280, 50)
            pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER,
                             rect, 2, border_radius=8)
            text_surf = self.font.render(
                label, True, COLOR_ACCENT if i == 0 else COLOR_TEXT)
            self.screen.blit(text_surf, text_surf.get_rect(center=rect.center))



#Cette méthode a été mis en place pour afficher le menu de selection du circuit, c'est drastiquement la même que pour le menu à quelques détails  prêt
    def draw_select_circuit(self, model: GameModel)-> None:
        """
        Dessine au joueur le menu de sélection des circuits

        Args: 
        model : Instance du modèle représentant l'état actuel du jeu.
        """

        cx = WINDOW_WIDTH // 2

        title_surf = self.font.render(
            "Menu sélection du circuit", True, COLOR_ACCENT)
        self.screen.blit(title_surf, title_surf.get_rect(center=(cx, 160)))

        options = [("Circuit 1 (Press 1)", GameState.RACING),
                   ("Circuit Asphalte (Press 2)", GameState.RACING),
                   ("Back (Echap)", GameState.SELECT_PLAYER)]
        
        for i, (label, _) in enumerate(options):
            y = 320 + i * 80
            rect = pygame.Rect(cx - 140, y - 25, 280, 50)
            pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER,
                             rect, 2, border_radius=8)
            text_surf = self.font.render(
                label, True, COLOR_ACCENT if i == 0 else COLOR_TEXT)
            self.screen.blit(text_surf, text_surf.get_rect(center=rect.center))


    def draw_select_player(self, model: GameModel)-> None:
        """
        Dessine au joueur le menu de sélection du nombre de joueur 

        Args: 
        model : Instance du modèle représentant l'état actuel du jeu.
        """

        cx = WINDOW_WIDTH // 2

        title_surf = self.font.render(
            "Menu sélection du circuit", True, COLOR_ACCENT)
        self.screen.blit(title_surf, title_surf.get_rect(center=(cx, 160)))

        options = [("Mode Solo (Press 1)", GameState.SELECT_CIRCUIT),
                   ("Mode 2 joueurs (Press 2)", GameState.SELECT_CIRCUIT),
                   ("Back (Echap)", GameState.MENU)]
        
        for i, (label, _) in enumerate(options):
            y = 320 + i * 80
            rect = pygame.Rect(cx - 140, y - 25, 280, 50)
            pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER,
                             rect, 2, border_radius=8)
            text_surf = self.font.render(
                label, True, COLOR_ACCENT if i == 0 else COLOR_TEXT)
            self.screen.blit(text_surf, text_surf.get_rect(center=rect.center))


    def draw_pause(self, model: GameModel) -> None: 

        """
        Affiche l'écran du menu pause sur la fenêtre de jeu.

        Args:
        model: Instance du modèle représentant l'état actuel du jeu.
        
        """
        cx = WINDOW_WIDTH // 2

        title_surf = self.font.render(
            "Pause", True, COLOR_ACCENT
        )
        self.screen.blit(title_surf, title_surf.get_rect(center = (cx, 160)))

        options = [("Reprendre (Enter)", GameState.RACING),
                   ("Recommencer (Touche R)", GameState.RACING),
                   ("Select Circuit (Touche C)", GameState.SELECT_CIRCUIT), 
                   ("Quitter (Echap)", None)
                    ]

        for i, (label, _) in enumerate(options):
            y = 320 + i * 80
            rect = pygame.Rect(cx - 140, y - 25, 280, 50)
            pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER,
                            rect, 2, border_radius=8)
            text_surf = self.font.render(
            label, True, COLOR_ACCENT if i == 0 else COLOR_TEXT)
            self.screen.blit(text_surf, text_surf.get_rect(center=rect.center))



    def _draw_racing(self, model: GameModel) -> None:

        for row_idx, row in enumerate(model.circuit.grid):
            for col_idx, tile in enumerate(row):
                sprite = tile.get_sprite(TILE_SIZE)
                self.screen.blit(
                    sprite, (col_idx * TILE_SIZE, row_idx * TILE_SIZE))

        if model.circuit is None:
            return
        
        for voiture in model.vehicules:
            surf, rect = voiture.get_rotated_sprite()
            self.screen.blit(surf, rect)