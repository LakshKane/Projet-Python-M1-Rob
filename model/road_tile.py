import pygame
import random 
from constants import TILE_SIZE


class RoadTile:

# 8 = Droite, 9 = Haut, 10 = Gauche, 11 = Bas
    BOOST_ANGLES: dict[int, int] = {
        8: 0,
        9: 90,
        10: 180,
        11: -90,
    }

    def __init__(self, col: int, row: int, terrain_type:int = 2):
        self.col = col
        self.row = row
        self.sprite: pygame.Surface | None = None

        #On va faire les caractéristiques de chaque tuile 
        self.terrain_type = terrain_type
        self.est_un_mur = False
        self.adhérence = None 
        self.friction_derapage = 0.05
        self.seuil_derapage = 15

        self.handle_terrain_type()

    def handle_terrain_type(self)->None :
        """
        Ici on va venir faire la configuration physique de chacune des tuiles de notre circuit
        """
        self.est_un_mur = False
        self.est_un_boost = self.terrain_type in self.BOOST_ANGLES
        self.est_un_checkpoint = self.est_un_boost  # Chaque boost est un checkpoint comme ça c'est plus simple 
        self.ligne_arrive = False 
        
        if self.terrain_type == 0:
            self.adhérence = 0.9
            self.friction_derapage = 0.035
            self.seuil_derapage = 5.

        elif self.terrain_type == 1:
            self.est_un_mur = True
            self.adhérence = 0.5
            self.seuil_derapage = -1.
            self.friction_derapage = 0.2
        
        elif self.terrain_type in {2, 5, 6, 7} or self.est_un_boost:
            self.adhérence = 0.98
            self.seuil_derapage = 15.
            self.friction_derapage = 0.05

            if self.terrain_type in {5, 6}:#utile pour la création de la win
                self.ligne_arrive = True 
        elif self.terrain_type == 12:
            self.adhérence = 0.96
            self.seuil_derapage = 10.
            self.friction_derapage = 0.02

        elif self.terrain_type == 3:
            self.seuil_derapage = 8.
            self.adhérence = 0.95
            self.friction_derapage = 0.04

        elif self.terrain_type == 4:
            self.seuil_derapage = 1.5
            self.adhérence = 0.995
            self.friction_derapage = 0.012

    def _draw_boost_arrows(self, surface: pygame.Surface, angle: int) -> None:
        """Dessine deux chevrons jaunes orientés selon l'angle donné sur la tuile."""
        w, h = surface.get_size()
        arrow_surf = pygame.Surface((w, h), pygame.SRCALPHA)

        jaune_boost = (255, 215, 0)
        contour_orange = (255, 140, 0)

        chevron_1 = [
            (w * 0.15, h * 0.20),
            (w * 0.30, h * 0.20),
            (w * 0.45, h * 0.50),
            (w * 0.30, h * 0.80),
            (w * 0.15, h * 0.80),
            (w * 0.30, h * 0.50),
        ]
        chevron_2 = [
            (w * 0.53, h * 0.20),
            (w * 0.68, h * 0.20),
            (w * 0.83, h * 0.50),
            (w * 0.68, h * 0.80),
            (w * 0.53, h * 0.80),
            (w * 0.68, h * 0.50),
        ]

        for chevron in (chevron_1, chevron_2):
            pygame.draw.polygon(arrow_surf, jaune_boost, chevron)
            pygame.draw.polygon(arrow_surf, contour_orange, chevron, 2)

        rotated = pygame.transform.rotate(arrow_surf, angle)
        surface.blit(rotated, (0, 0))

    def get_sprite(self, tile_size: int = TILE_SIZE) -> pygame.Surface:
        if self.sprite and self.sprite.get_width() == tile_size:
            return self.sprite
        
        surface = pygame.Surface((tile_size, tile_size))

        #Herbe
        if self.terrain_type == 0:
            surface.fill((34, 139, 34)) #Du vert

        #barrière
        if self.terrain_type == 1:
            surface.fill((160, 160, 160))#gris
            pygame.draw.rect(surface, (60, 60, 70), surface.get_rect(), 2)

        #asphalte
        if self.terrain_type == 2:
            surface.fill((80, 80, 90))
            pygame.draw.rect(surface, (60, 60, 70), surface.get_rect(), 1)

        #terre
        if self.terrain_type == 3:
            surface.fill((150, 70, 20)) #Marron
            for _ in range(50):
                center = pygame.Vector2(
                    random.randint(0, tile_size),
                    random.randint(0,tile_size)
                )
                pygame.draw.circle(surface, (120,50,20), center, 2)
                """            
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

        self.particules = [p for p in self.particules if p[2] > 0]"""


        #glace
        if self.terrain_type == 4:
            surface.fill((170, 210, 230))#Bleu clair

        #Départ
        if self.terrain_type in {5,6}:
            surface.fill((240,240,240))

            rectangle_black = pygame.Rect(tile_size//2, tile_size//2, tile_size//2, tile_size//2)
            rectangle_black2 = pygame.Rect(0, 0, tile_size//2, tile_size//2)
            pygame.draw.rect(surface, (10,10,10), rectangle_black)
            pygame.draw.rect(surface, (10,10,10), rectangle_black2)

        #Case item
        if self.terrain_type == 7:
            surface.fill((80, 80, 90))
            pygame.draw.rect(surface, (255,255,255), surface.get_rect(), 1)

        #Vibreur 
        if self.terrain_type == 12:
            surface.fill((245, 245, 245))  # Fond blanc cassé
            rouge = (220, 35, 35)

            #pour faire l'effet rayée 
            pygame.draw.polygon(surface, rouge, [(0, 0), (8, 0), (0, 8)])
            pygame.draw.polygon(surface, rouge, [(16, 0), (24, 0), (0, 24), (0, 16)])
            pygame.draw.polygon(surface, rouge, [(32, 0), (32, 8), (8, 32), (0, 32)])
            pygame.draw.polygon(surface, rouge, [(32, 16), (32, 24), (24, 32), (16, 32)])

            # Fin contour gris foncé pour donner du relief
            pygame.draw.rect(surface, (60, 60, 60), (0, 0, 32, 32), 1)

#Pour les checkpoints je considère que c'est comme l'asphalte et que 
        if self.est_un_boost:
            surface.fill((80, 80, 90))
            pygame.draw.rect(surface, (60, 60, 70), surface.get_rect(), 2)
            self._draw_boost_arrows(surface, self.BOOST_ANGLES[self.terrain_type])


        self.sprite = surface
        return self.sprite


#LEGENDE A LIRE ATTENTIVEMENT POUR FAIRE UN NOUVEAU CIRCUIT 
"""
0 : Herbe (L'extérieur du circuit)

1 : Barrière (Les murs pour les collisions)

2 : Asphalte (Friction normale)

3 : Terre (Friction réduite, glisse légère)

4 : Glace (Friction quasi nulle, glisse extrême)

5 : Départ du joueur 1

6 : Départ du joueur 2

7 : Case item (que l'on va rajouter après)

8, 9, A (10), B (11) : Checkpoints et boosts (chacun ayant son orientation) ; 8 = Droite, 9 = Haut, A = Gauche, B = Bas

V (12) : Vibreur (bordure de virage)
"""