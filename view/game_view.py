import pygame
import random as rd
from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, TILE_SIZE,
    COLOR_BG, COLOR_TEXT, COLOR_ACCENT, COLOR_PANEL, COLOR_PANEL_BORDER,HUD_size,COULEUR_TEXTE_SOMBRE,CAR_HEIGHT,CAR_WIDTH,
    GameState, GameItem
)
from model.game_model import GameModel
from model.car import dessiner_voiture
from model.circuit import LISTE_CIRCUITS
import math 



class GameView:
    """
    Partie Vue du MVC : dessine l'état du modèle à l'écran avec pygame.
    La vue lit le modèle mais ne le modifie jamais.
    """

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.font = pygame.font.SysFont("Arial", 24)
        self.police_titre = pygame.font.SysFont("Arial", 60, bold=True)
        self.police_petite = pygame.font.SysFont("Arial", 18)
        self.particules:list[list] = []

        #Le fond des menus ne change jamais : on le dessine une seule fois ici
        self.fond_menu = self.creer_fond_menu()

    def draw(self, model: GameModel) -> None:
        """Dessine l'écran qui correspond à l'état actuel du jeu."""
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

        elif model.state == GameState.SELECT_VOITURE:
            self.draw_select_voiture(model)

        elif model.state == GameState.WIN:
            self.draw_win(model)

        pygame.display.flip()


    # ------------------------------------------------------------------
    #Outils de dessin réutilisés par tous les menus
    # ------------------------------------------------------------------

    def creer_fond_menu(self) -> pygame.Surface:
        """Crée le fond des menus : une couleur unie avec un damier de course en haut et en bas."""
        fond = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        fond.fill(COLOR_BG)

        #Damier noir et blanc (comme un drapeau d'arrivée) en haut et en bas de l'écran
        taille_case = 16
        for y_bande in (0, WINDOW_HEIGHT - 2 * taille_case):
            for ligne in range(2):
                for colonne in range(WINDOW_WIDTH // taille_case + 1):
                    if (ligne + colonne) % 2 == 0:
                        couleur = (235, 235, 235)
                    else:
                        couleur = (20, 20, 20)
                    case = (colonne * taille_case, y_bande + ligne * taille_case, taille_case, taille_case)
                    pygame.draw.rect(fond, couleur, case)
        return fond

    def dessiner_titre(self, texte: str, y: int) -> None:
        """Écrit un grand titre centré, avec une ombre pour qu'il ressorte."""
        cx = WINDOW_WIDTH // 2
        ombre = self.police_titre.render(texte, True, (0, 0, 0))
        titre = self.police_titre.render(texte, True, COLOR_ACCENT)
        self.screen.blit(ombre, ombre.get_rect(center=(cx + 3, y + 3)))
        self.screen.blit(titre, titre.get_rect(center=(cx, y)))

    def dessiner_sous_titre(self, texte: str, y: int, couleur: tuple = COLOR_TEXT) -> None:
        """Écrit un texte moyen centré sous le titre."""
        surf = self.font.render(texte, True, couleur)
        self.screen.blit(surf, surf.get_rect(center=(WINDOW_WIDTH // 2, y)))

    def dessiner_bouton(self, texte: str, touche: str, rect: pygame.Rect) -> None:
        """
        Dessine un bouton de menu.

        texte : ce qui est écrit sur le bouton
        touche : la touche à utiliser, affichée en petit à droite (par ex. "Entrée")
        """
        #Ombre sous le bouton, puis le bouton lui-même
        pygame.draw.rect(self.screen, (0, 0, 0), rect.move(4, 4), border_radius=12)
        pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=12)
        pygame.draw.rect(self.screen, COLOR_PANEL_BORDER, rect, 2, border_radius=12)

        surf_texte = self.font.render(texte, True, COLOR_TEXT)
        self.screen.blit(surf_texte, surf_texte.get_rect(midleft=(rect.x + 24, rect.centery)))

        #Petite étiquette avec la touche à droite du bouton
        if touche:
            surf_touche = self.police_petite.render(touche, True, COLOR_ACCENT)
            cadre = surf_touche.get_rect(midright=(rect.right - 20, rect.centery)).inflate(14, 8)
            pygame.draw.rect(self.screen, COLOR_ACCENT, cadre, 1, border_radius=6)
            self.screen.blit(surf_touche, surf_touche.get_rect(center=cadre.center))

    def dessiner_liste_boutons(self, options: list, y_depart: int) -> None:
        """Dessine une liste verticale de boutons (texte, touche), centrée à l'écran."""
        largeur, hauteur, ecart = 380, 58, 78
        for i, (texte, touche) in enumerate(options):
            rect = pygame.Rect(0, 0, largeur, hauteur)
            rect.center = (WINDOW_WIDTH // 2, y_depart + i * ecart)
            self.dessiner_bouton(texte, touche, rect)

    def dessiner_aide(self, texte: str) -> None:
        """Écrit une ligne d'aide en bas de l'écran (au-dessus du damier)."""
        surf = self.police_petite.render(texte, True, (170, 170, 200))
        self.screen.blit(surf, surf.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT - 60)))

    def dessiner_voile_sombre(self) -> None:
        """Assombrit tout l'écran (utile pour afficher un menu par-dessus la course)."""
        voile = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        voile.fill((0, 0, 0, 170))
        self.screen.blit(voile, (0, 0))


    def dessiner_drapeau_damier(self,
        surface: pygame.Surface,
        x: int = 6,
        y: int = 4,
        largeur: int = 20,
        hauteur: int = 14,
        phase: float = 0.0 ) -> None:
            """Dans cette méthode on va venir définir dessiner le drapeau pour dire qu'on a passer la ligne d'arrivée """
            pygame.draw.line(surface, (210, 210, 210), (x, y), (x, y + hauteur + 10), 2)

            # 2. Toile à damier ondulée colonne par colonne
            nb_cols, nb_lignes = 4, 3
            case_w = largeur / nb_cols
            case_h = hauteur / nb_lignes

            for dx in range(largeur):
                amplitude = 3.0 * (dx / largeur)
                decalage_y = math.sin(dx * 0.35 + phase) * amplitude
                col = int(dx // case_w)

                for ligne in range(nb_lignes):
                    couleur = (255, 255, 255) if (col + ligne) % 2 == 0 else (25, 25, 25)
                    y_haut = round(y + ligne * case_h + decalage_y)
                    y_bas = round(y + (ligne + 1) * case_h + decalage_y)
                    pygame.draw.line(surface, couleur, (x + 1 + dx, y_haut), (x + 1 + dx, y_bas), 1)

    # ------------------------------------------------------------------
    # Les différents écrans
    # ------------------------------------------------------------------

    def _draw_menu(self, model: GameModel) -> None:
        """Dessine le menu principal."""
        self.screen.blit(self.fond_menu, (0, 0))
        self.dessiner_titre("ULTIMATE RACING GAME", 170)
        self.dessiner_sous_titre("Jeu de course à 1 ou 2 joueurs", 235, (190, 190, 220))

        #Deux voitures décoratives de chaque côté du titre
        for x, couleur, angle in ((150, (220, 40, 40), -20), (WINDOW_WIDTH - 150, (40, 100, 230), 20)):
            voiture = dessiner_voiture(couleur, 45, 105)
            voiture = pygame.transform.rotate(voiture, angle)
            self.screen.blit(voiture, voiture.get_rect(center=(x, 200)))

        options = [("Jouer", "Entrée"),
                   ("Quitter", "Echap")]
        self.dessiner_liste_boutons(options, 380)
        self.dessiner_aide("Entrée : jouer    Echap : quitter")


    def draw_select_player(self, model: GameModel)-> None:
        """
        Dessine au joueur le menu de sélection du nombre de joueur

        Args:
        model : Instance du modèle représentant l'état actuel du jeu.
        """
        self.screen.blit(self.fond_menu, (0, 0))
        self.dessiner_titre("Nombre de joueurs", 150)

        options = [("1 joueur", "1"),
                   ("2 joueurs", "2"),
                   ("Retour", "Echap")]
        self.dessiner_liste_boutons(options, 320)
        self.dessiner_aide("1 ou 2 : choisir    Echap : retour")


    def draw_select_voiture(self, model: GameModel) -> None:
        """
        Dessine le menu de choix de la voiture : une carte par voiture,
        avec un aperçu, ses statistiques et la touche (1, 2 ou 3) à appuyer pour la choisir.
        """
        self.screen.blit(self.fond_menu, (0, 0))
        self.dessiner_titre("Choix de la voiture", 110)

        joueur = model.joueur_qui_choisit
        if model.nb_player == 2:
            self.dessiner_sous_titre(f"Joueur {joueur + 1}, choisis ta voiture", 175)
        else:
            self.dessiner_sous_titre("Choisis ta voiture", 175)

        nb_modeles = len(model.modeles_voitures)
        largeur_carte, hauteur_carte, ecart = 210, 330, 24
        largeur_totale = nb_modeles * largeur_carte + (nb_modeles - 1) * ecart
        x_depart = (WINDOW_WIDTH - largeur_totale) // 2

        for i, modele in enumerate(model.modeles_voitures):
            x = x_depart + i * (largeur_carte + ecart)
            carte = pygame.Rect(x, 230, largeur_carte, hauteur_carte)
            self.dessiner_carte_voiture(modele, str(i + 1), carte)

            #En mode 2 joueurs, on rappelle la voiture déjà choisie par le joueur 1
            if model.nb_player == 2 and joueur == 1 and i == model.choix_voitures[0]:
                etiquette = self.police_petite.render("J1", True, COULEUR_TEXTE_SOMBRE)
                cadre = pygame.Rect(carte.x + 10, carte.y + 10, 34, 24)
                pygame.draw.rect(self.screen, (255, 255, 255), cadre, border_radius=6)
                self.screen.blit(etiquette, etiquette.get_rect(center=cadre.center))

        self.dessiner_aide("1, 2 ou 3 : choisir la voiture    Echap : retour")

    def dessiner_carte_voiture(self, modele, touche: str, carte: pygame.Rect) -> None:
        """Dessine la carte d'une voiture : touche à appuyer, nom, aperçu, barres de statistiques et description."""
        pygame.draw.rect(self.screen, (0, 0, 0), carte.move(5, 5), border_radius=14)
        pygame.draw.rect(self.screen, COLOR_PANEL, carte, border_radius=14)
        pygame.draw.rect(self.screen, COLOR_PANEL_BORDER, carte, 2, border_radius=14)

        #Touche à appuyer pour choisir cette voiture, en haut à droite de la carte
        surf_touche = self.police_petite.render(touche, True, COLOR_ACCENT)
        cadre = pygame.Rect(carte.right - 40, carte.y + 10, 28, 24)
        pygame.draw.rect(self.screen, COLOR_ACCENT, cadre, 1, border_radius=6)
        self.screen.blit(surf_touche, surf_touche.get_rect(center=cadre.center))

        #Nom de la voiture
        nom = self.font.render(modele.nom, True, COLOR_TEXT)
        self.screen.blit(nom, nom.get_rect(center=(carte.centerx, carte.y + 30)))

        #Aperçu de la voiture en grand, sur un disque sombre
        pygame.draw.circle(self.screen, (45, 45, 75), (carte.centerx, carte.y + 120), 62)
        apercu = dessiner_voiture(modele.couleur, 40, 94)
        self.screen.blit(apercu, apercu.get_rect(center=(carte.centerx, carte.y + 120)))

        #Barres de statistiques
        self.dessiner_barre_stat("Accélération", modele.coef_acceleration, carte.x + 20, carte.y + 200, carte.width - 40)
        self.dessiner_barre_stat("Maniabilité", modele.coef_maniabilite, carte.x + 20, carte.y + 245, carte.width - 40)

        #Petite description
        description = self.police_petite.render(modele.description, True, (190, 190, 220))
        self.screen.blit(description, description.get_rect(center=(carte.centerx, carte.bottom - 22)))

    def dessiner_barre_stat(self, nom: str, valeur: float, x: int, y: int, largeur: int) -> None:
        """Dessine le nom d'une statistique et une barre remplie selon sa valeur (1.4 = barre pleine)."""
        texte = self.police_petite.render(nom, True, COLOR_TEXT)
        self.screen.blit(texte, (x, y))

        fond_barre = pygame.Rect(x, y + 24, largeur, 10)
        remplissage = fond_barre.copy()
        remplissage.width = int(largeur * min(valeur / 1.4, 1.0))
        pygame.draw.rect(self.screen, (60, 60, 90), fond_barre, border_radius=5)
        pygame.draw.rect(self.screen, COLOR_ACCENT, remplissage, border_radius=5)


    def draw_select_circuit(self, model: GameModel)-> None:
        """
        Dessine au joueur le menu de sélection des circuits : un bouton par circuit.

        Args:
        model : Instance du modèle représentant l'état actuel du jeu.
        """
        self.screen.blit(self.fond_menu, (0, 0))
        self.dessiner_titre("Choix du circuit", 130)

        #Un bouton par circuit, puis le bouton retour
        options = []
        for i, circuit in enumerate(LISTE_CIRCUITS.values()):
            nom = circuit["name"]
            options.append((nom, str(i + 1)))
        options.append(("Retour", "Echap"))
        self.dessiner_liste_boutons(options, 300)

        self.dessiner_aide("1 ou 2 : lancer la course    Echap : retour")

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

        Dessine le titre de victoire, la voiture gagnante avec son nom,
        ainsi que la liste verticale des actions disponibles
        (recommencer, changer de circuit ou quitter).
        """
        self.screen.blit(self.fond_menu, (0, 0))
        self._draw_fireworks()
        self.dessiner_titre("Course terminée !", 130)

        #Ici on fait la gestion du gagnant
        if model.gagnant is not None:
            if len(model.vehicules) == 1:
                win_text = "Victoire !"
            else:
                win_text = f"Vainqueur :  {model.gagnant.name}"

            win_surf = self.font.render(win_text, True, COLOR_TEXT)

            #Aperçu de la voiture gagnante couchée + texte, centrés ensemble
            voiture = pygame.transform.rotate(dessiner_voiture(model.gagnant.color, 24, 56), -90)
            gap = 16
            total_w = voiture.get_width() + gap + win_surf.get_width()
            start_x = WINDOW_WIDTH // 2 - total_w // 2

            self.screen.blit(voiture, voiture.get_rect(midleft=(start_x, 215)))
            self.screen.blit(win_surf, win_surf.get_rect(midleft=(start_x + voiture.get_width() + gap, 215)))

        options = [("Recommencer", "R"),
                   ("Changer de circuit", "C"),
                   ("Quitter", "Echap")]
        self.dessiner_liste_boutons(options, 400)


    def draw_pause(self, model: GameModel) -> None:
        """
        Affiche le menu pause par-dessus la course (la course reste visible derrière, assombrie).

        Args:
        model: Instance du modèle représentant l'état actuel du jeu.
        """
        self._draw_racing(model)
        self.dessiner_voile_sombre()
        self.dessiner_titre("Pause", 170)

        options = [("Reprendre", "Entrée"),
                   ("Recommencer", "R"),
                   ("Changer de circuit", "C"),
                   ("Quitter", "Echap")]
        self.dessiner_liste_boutons(options, 300)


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
                x = marge if idx == 0 else WINDOW_WIDTH-box_w-marge #à gauche pour le joueur 1 et à droite pour le joueur 2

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

            if voiture.objet_en_main is not None: 
                # --- Création de l'icône de l'objet ---
                # On crée un petit carré pour représenter l'objet dans l'inventaire
                icone_surf = pygame.Surface((30, 30), pygame.SRCALPHA)
                
                # On choisit la couleur en fonction du nom de l'objet
                if voiture.objet_en_main == GameItem.BANANE:
                    icone_surf.fill("yellow")
                elif voiture.objet_en_main == GameItem.CARAPACE_VERTE:
                    icone_surf.fill("green")
                elif voiture.objet_en_main == GameItem.CARAPACE_ROUGE:
                    icone_surf.fill("red")
                elif voiture.objet_en_main == GameItem.CHAMPIGNON:
                    icone_surf.fill("pink") # Un petit rose pour le champi !
                else:
                    icone_surf.fill("white") # Cas par défaut au cas où
                    
                # --- Positionnement sur l'écran ---
                # Joueur 1 : En haut à gauche
                if len(model.vehicules) == 1:
                    pos_x = self.screen.get_width()- 50
                    pos_y = 20
                else:
                    if idx == 0:
                        pos_x = self.screen.get_width()/2 - 50
                        pos_y = 20
                    # Joueur 2 : En haut à droite
                    elif idx == 1:
                        pos_x = self.screen.get_width()/2 + 50 # 50 = largeur de l'icône + marge
                        pos_y = 20
                    
                # --- Dessin final ---
                # Un petit fond gris semi-transparent pour faire "boîte d'inventaire"
                fond_inventaire = pygame.Rect(pos_x - 5, pos_y - 5, 40, 40)
                if model.vehicules.index(voiture) == 0:
                    pygame.draw.rect(self.screen, (255, 0, 0), fond_inventaire, border_radius=5)
                else:
                    pygame.draw.rect(self.screen, (0, 0, 255), fond_inventaire, border_radius=5)
                
                # On dessine le carré de couleur par-dessus
                self.screen.blit(icone_surf, (pos_x, pos_y))

    def _draw_racing(self, model: GameModel) -> None:
        """Dessine le circuit, les voitures puis le HUD."""
        if model.circuit is None:
            return

        for row_idx, row in enumerate(model.circuit.grid):
            for col_idx, tile in enumerate(row):
                sprite = tile.get_sprite(TILE_SIZE)
                self.screen.blit(
                    sprite, (col_idx * TILE_SIZE, row_idx * TILE_SIZE))

        for voiture in model.vehicules:
            surf, rect = voiture.get_rotated_sprite()
            self.screen.blit(surf, rect)

        for item in model.items:
            surf = item.sprite
            rect = item.rect 
            self.screen.blit(surf, rect) 

        if model.dessine_drapeau > 0:
            phase = model.dessine_drapeau*0.15

            v = model.voiture_drapeau
            self.dessiner_drapeau_damier(self.screen, x = v.x-CAR_WIDTH//2, y=v.y-CAR_HEIGHT//2 , phase= phase  )




        self._draw_hud(model)
