import pygame
import random as rd
from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, TILE_SIZE,
    COLOR_BG, COLOR_TEXT, COLOR_ACCENT, COLOR_PANEL, COLOR_PANEL_BORDER,HUD_size,
    GameState
)
from model.game_model import GameModel



class GameView:

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.font = pygame.font.SysFont("Arial", 24)
        self.particules:list[list] = []

    def draw(self, model: GameModel) -> None:

        self.screen.fill(COLOR_BG)
        if model.state == GameState.MENU:
            self._draw_menu(model)

        elif model.state == GameState.RACING:
            if not (self.particules == []):
                self.particules.clear()
            self._draw_racing(model)

        elif model.state == GameState.SELECT_CIRCUIT:
            self.draw_select_circuit(model)

        elif model.state == GameState.PAUSE:
            self.draw_pause(model)

        elif model.state == GameState.SELECT_PLAYER:
            self.draw_select_player(model)

        elif model.state == GameState.WIN:
            self.draw_win(model)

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


    def _draw_fireworks(self) -> None:
        """Ici j'ai vu une petite animation d'un feu d'artifice sur insta je voulais l'implémenter car je trouvais ça cool"""
        if not self.particules or rd.random() < 0.03:
            center = pygame.Vector2(
                rd.randint(100, max(101, WINDOW_WIDTH - 100)),
                rd.randint(80, max(81, WINDOW_HEIGHT // 2)),
            )
            hue = rd.randint(0, 359)

            for _ in range(80):
                speed = pygame.Vector2(rd.uniform(1, 6), 0).rotate(rd.uniform(0, 360))
                self.particules.append([center.copy(), speed, 100, hue])

        for p in self.particules:
            p[0] += p[1]       # Déplacement
            p[1].y += 0.08     # Gravité
            p[2] -= 1          # Diminution de la durée de vie / luminosité

            color = pygame.Color(0)
            color.hsva = (p[3], 100, max(0, p[2]), 100)
            pygame.draw.circle(self.screen, color, p[0], 2)

        self.particules = [p for p in self.particules if p[2] > 0]


    def draw_win(self, model: GameModel) -> None:
        """
        Affiche l'écran de fin de course avec le vainqueur.

        Dessine le titre de victoire, un encart identifiant le véhicule gagnant
        (numéro/nom et pastille de couleur), ainsi que la liste verticale des
        actions disponibles (recommencer, changer de circuit ou quitter).
        """
        self._draw_fireworks()
        cx = WINDOW_WIDTH // 2

        # 1. Titre principal
        title_surf = self.font.render("Course terminée !", True, COLOR_ACCENT)
        self.screen.blit(title_surf, title_surf.get_rect(center=(cx, 130)))

        #Ici on voit fait la gestion du gagnant
        
        if model.gagnant is not None:
            if len(model.vehicules) == 1:
                win_text = "Victoire !"
            else:
                win_text = f"Vainqueur :  {model.gagnant.name}"

            win_surf = self.font.render(win_text, True, COLOR_TEXT)

            # Pastille de couleur de la voiture gagnante + texte centrés ensemble
            badge_size = 20
            gap = 12
            total_w = badge_size + gap + win_surf.get_width()
            start_x = cx - total_w // 2

            badge_rect = pygame.Rect(start_x, 210 - badge_size // 2, badge_size, badge_size)
            pygame.draw.rect(self.screen, model.gagnant.color, badge_rect, border_radius=4)
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER, badge_rect, 2, border_radius=4)

            win_rect = win_surf.get_rect(midleft=(badge_rect.right + gap, 210))
            self.screen.blit(win_surf, win_rect)

        # 3. Boutons d'options (même mise en page que draw_pause)
        options = [
            "Recommencer (Touche R)",
            "Select Circuit (Touche C)",
            "Quitter (Echap)",
        ]

        for i, label in enumerate(options):
            y = 400 + i * 80
            rect = pygame.Rect(cx - 140, y - 25, 280, 50)
            pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER, rect, 2, border_radius=8)

            text_surf = self.font.render(
                label, True, COLOR_ACCENT if i == 0 else COLOR_TEXT
            )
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
            rect = pygame.Rect(cx - 140, y - 25, 300, 50)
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



    def _draw_hud(self, model : GameModel) -> None:
        box_w, box_h = HUD_size
        marge = 20

        for idx , voiture in enumerate(model.vehicules):
            tours = max(0, voiture.nb_turn)

            if len(model.vehicules) == 1:
                texte = f"Lap : {model.nb_turn-tours}"
                x = marge

            else: 
                texte = f"P{idx+1} - Lap {model.nb_turn -tours}"
                x = marge if idx == 0 else WINDOW_WIDTH-box_w-marge #à droite pour le joueur 1 et à gauche pour le joueur 2 

            rect = pygame.Rect(x, marge, box_w, box_h)

            #On va venir dessiner 2 rectangles pour le HUD 1 pour le fond et l'autre pour l'épaisseur le contour du HUD 
            pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius = 8)
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER, rect, 2, border_radius=8)

            #C'est juste pour que le HUD correspond à la couleur de la voiture correspondante 
            badge_rect = pygame.Rect(rect.x + 12, rect.centery - 8, 16, 16)
            pygame.draw.rect(self.screen, voiture.color, badge_rect, border_radius=4)
            #Et puis on va venir faire l'affichage du texte que l'on a fait 
            text_surf = self.font.render(texte, True, COLOR_TEXT)
            text_rect = text_surf.get_rect(midleft=(badge_rect.right + 12, rect.centery))
            self.screen.blit(text_surf, text_rect)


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


        self._draw_hud(model)