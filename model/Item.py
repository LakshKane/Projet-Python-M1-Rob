import pygame
import random
import math
from model.road_tile import RoadTile
from constants import (
    TILE_SIZE , GameItem, donnees, BOX_SIZE, ITEM_SIZE
)


class Item: 

    def __init__(self, col: int, row: int ):
        self.x = col * TILE_SIZE +  TILE_SIZE//2
        self.y = row * TILE_SIZE +  TILE_SIZE//2
        self.speed: float = 0
        self.angle =  0

        self.item: str | None = None 
        self.rect: pygame.Rect = None 
        self.sprite = self.build_box_sprite()
        self.time_respawn = 0
        self.nb_rebond = 0


    def handle_item(self):
        
        list_items = list(donnees.keys())
        #On va venir prendre dans ces items mais pas avec la même probabilité car c'est plus réaliste 
        self.item = random.choices(
            list_items,
            weights= [0, 30, 40, 10 , 20] #J'ai mis 0 au premier pour qu'il ne soit pas possible de pick une autre boite 
            )[0]

#Cette méthode est la même que pour la fonction car à quelques exceptions près notamment niveau adhérence
    def update_position(self) -> None:
        
        rad  = math.radians(self.angle)

        self.x += self.speed*math.sin(rad)
        self.y -= self.speed * math.cos(rad)

        #Obliger de faire cette ligne sinon la hitbox ne va pas bouger également
        self.rect.center = (self.x , self.y)

    def rebondir(self, x_prec: float, y_prec: float) -> None:
        """Fait rebondir l'objet en le ramenant à sa position précédente et en inversant son angle."""
        # On annule le mouvement qui a causé l'impact
        self.x = x_prec
        self.y = y_prec
        self.nb_rebond+=1
        
        # On inverse la direction
        self.angle = (self.angle + 90) % 360
        
        # On met à jour la hitbox
        self.rect.center = (self.x, self.y)

    def build_box_sprite(self) -> pygame.Surface:
        surf = pygame.Surface(BOX_SIZE, pygame.SRCALPHA)
        pygame.draw.rect(surf, (255, 195, 20), (0, 0, *BOX_SIZE))

        self.rect = surf.get_rect(center=(self.x, self.y))
        #Point d'interrogation blanc avec ombre portée
        
        font = pygame.font.SysFont("arial", 25, bold=True)
        cx , cy = BOX_SIZE[0] // 2, BOX_SIZE[0] // 2

        ombre_txt = font.render("?", True, (90, 55, 10))
        surf.blit(ombre_txt, ombre_txt.get_rect(center=(cx+2 , cy+2 )))

        texte = font.render("?", True, (255, 255, 255))
        surf.blit(texte, texte.get_rect(center=(cx, cy)))

        return surf 

    def build_item_sprite(self, color: str = "red") -> pygame.Surface:
        surf = pygame.Surface(ITEM_SIZE, pygame.SRCALPHA)
        pygame.draw.rect(surf, color, (0,0, *ITEM_SIZE))
        
        return surf 
   