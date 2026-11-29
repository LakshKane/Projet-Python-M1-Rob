import pygame
from constants import TILE_SIZE


class RoadTile:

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

        self.est_un_mur = False
        
        if self.terrain_type == 0:
            self.adhérence = 0.9
            self.friction_derapage = 0.035
            self.seuil_derapage = 5.

        elif self.terrain_type == 1:
            self.est_un_mur = True
            self.adhérence = 0.5
            self.seuil_derapage = -1.
            self.friction_derapage = 0.2
        
        elif self.terrain_type in {2, 5, 6, 7}:
            self.adhérence = 0.98
            self.seuil_derapage = 15.
            self.friction_derapage = 0.05

        elif self.terrain_type == 3:
            self.seuil_derapage = 8.
            self.adhérence = 0.95
            self.friction_derapage = 0.04

        elif self.terrain_type == 4:
            self.seuil_derapage = 1.5
            self.adhérence = 0.995
            self.friction_derapage = 0.012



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
            pygame.draw.rect(surface, (60, 60, 70), surface.get_rect(), 3)

        #asphalte
        if self.terrain_type == 2:
            surface.fill((80, 80, 90))
            pygame.draw.rect(surface, (60, 60, 70), surface.get_rect(), 2)

        #terre
        if self.terrain_type == 3:
            surface.fill((150, 70, 20)) #Marron

        #glace
        if self.terrain_type == 4:
            surface.fill((170, 210, 230))#Bleu clair

        if self.terrain_type == 5:
            surface.fill((255, 0, 0))#Rouge
            pygame.draw.rect(surface, (0, 0, 0), surface.get_rect(), 3)

        if self.terrain_type == 6:

            surface.fill((0, 0, 255))#Bleu
            pygame.draw.rect(surface, (0, 0, 0), surface.get_rect(), 3)        

        if self.terrain_type == 7:
            surface.fill((80, 80, 90))
            pygame.draw.rect(surface, (255,255,255), surface.get_rect(), 1)


        self.sprite = surface
        return self.sprite

"""
0 : Herbe (L'extérieur du circuit)

1 : Barrière (Les murs pour les collisions)

2 : Asphalte (Friction normale)

3 : Terre (Friction réduite, glisse légère)

4 : Glace (Friction quasi nulle, glisse extrême)

5: Départ du joueur 1

6: Départ du joueur 2 

7: Case item (que l'on va rajouter après) 
"""