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



    def dessine_glace(self, surface: pygame.Surface )-> None:
        """On va essayer de faire dessiner un peu de craquelure sur la glace de manière aléatoire pour avoir un rendu plus chaotique"""
        #On va d'abord définir les fissures
        reflet = (225, 247, 255)
        ombre_fissure = (120, 180, 215)
        blanc_fissure = (245, 252, 255)


        dimensions = []
        for _ in range(8):
            craquelure = random.randint(0, TILE_SIZE)

            dimensions.append(craquelure)
        points_ombre = [
                    (dimensions[0], dimensions[1]),
                    (dimensions[2], dimensions[3]),
                    (dimensions[4], dimensions[5]),
                    (dimensions[6], dimensions[7]),
                ]
        
        # Même tracé décalé de 1 px vers le haut pour le relief blanc
        points_blanc = [(x, y - 1) for (x, y) in points_ombre]

        pygame.draw.line(surface, reflet, (4, 10), (12, 2), 2)
        pygame.draw.line(surface, reflet, (8, 12), (14, 6), 1)
        pygame.draw.lines(surface, ombre_fissure, False, points_ombre, 1)
        pygame.draw.lines(surface, blanc_fissure, False, points_blanc, 1)



    def dessine_herbe(self, surface : pygame.Surface)-> None :
        rd = random.Random()

        #On va faire des taches un peu pour la texture
        for _ in range(3):
            couleur_tache = rd.choice([(118, 188, 76), (94, 160, 58)])
            center = pygame.Vector2(
                rd.randint(0, TILE_SIZE),
                rd.randint(0, TILE_SIZE),
            )
            rayon = rd.randint(1, 2)

            pygame.draw.circle(surface, couleur_tache, center, rayon)

        #On va faire aussi une petite touffe un peu migonne 
        vert_touffe = (65, 125, 40)
        for _ in range(2):
            bx = rd.randint(4, TILE_SIZE - 6)
            by = rd.randint(6, TILE_SIZE - 4)
            pygame.draw.lines(surface, vert_touffe, False, [(bx - 2, by - 3), (bx, by), (bx + 2, by - 3)], 1)



    def dessine_terre(self , surface: pygame.Surface)-> None:
        """On va venir des petites textures sur les cases de terre"""
        for _ in range(10):
            couleur_tache = random.choice([(152, 114, 80), (118, 82, 54)])
            center = pygame.Vector2(
                random.randint(0, TILE_SIZE),
                random.randint(0,TILE_SIZE)
            )
            pygame.draw.circle(surface, couleur_tache, center, 1)
        
        #Des petits cailloux pour le style
        for _ in range(2):
            couleur_caillou = random.choice([(178, 138, 96), (144, 106, 68)])
            center = pygame.Vector2(
                random.randint(0, TILE_SIZE),
                random.randint(0,TILE_SIZE)
            )
            pygame.draw.circle(surface, couleur_caillou, center, 1)




    def get_sprite(self, tile_size: int = TILE_SIZE) -> pygame.Surface:
        if self.sprite and self.sprite.get_width() == tile_size:
            return self.sprite
        
        surface = pygame.Surface((tile_size, tile_size))

        #Herbe
        if self.terrain_type == 0:
            surface.fill((126, 176, 68))
            self.dessine_herbe(surface)

        #barrière
        if self.terrain_type == 1:
            surface.fill((160, 160, 160))#gris
            pygame.draw.rect(surface, (60, 60, 70), surface.get_rect(), 2)

        #asphalte
        if self.terrain_type == 2:
            surface.fill((80, 80, 90))
            pygame.draw.rect(surface, (70, 70, 80), surface.get_rect(), 1)

        #terre
        if self.terrain_type == 3:
            surface.fill((136, 98, 66)) #Marron
            self.dessine_terre(surface)
            


        #glace
        if self.terrain_type == 4:
            surface.fill((170, 210, 230))#Bleu clair
            self.dessine_glace(surface)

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