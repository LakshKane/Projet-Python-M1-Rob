import pygame
import math
from model.Item import Item
from constants import (
    CAR_ACCELERATION, CAR_WIDTH, CAR_HEIGHT,MAX_SPEED,MAX_REVERSE, TILE_SIZE, ANGLE_BRAQUAGE
)
from model.modele_voiture import ModeleVoiture, MODELES_VOITURES


def dessiner_voiture(couleur: tuple, largeur: int = CAR_WIDTH, hauteur: int = CAR_HEIGHT) -> pygame.Surface:
    """
    Dessine une voiture vue de dessus sur une cercle transparent.

    La fonction est en dehors de la classe Car pour que la vue puisse aussi
    l'utiliser pour afficher un aperçu de la voiture dans le menu.
    """
    surf = pygame.Surface((largeur, hauteur), pygame.SRCALPHA)
    couleur_sombre = (couleur[0] // 2, couleur[1] // 2, couleur[2] // 2)

    #Les 4 roues noires
    roue_l = max(2, largeur // 5)
    roue_h = max(4, hauteur // 5)
    for y_roue in (hauteur // 6, hauteur - hauteur // 6 - roue_h):
        pygame.draw.rect(surf, (20, 20, 20), (0, y_roue, roue_l, roue_h), border_radius=1)
        pygame.draw.rect(surf, (20, 20, 20), (largeur - roue_l, y_roue, roue_l, roue_h), border_radius=1)

    #La carrosserie
    carrosserie = pygame.Rect(roue_l // 2, 0, largeur - roue_l, hauteur)
    pygame.draw.rect(surf, couleur, carrosserie, border_radius=max(2, largeur // 3))

    #Le pare-brise à l'avant et l'aileron plus sombre à l'arrière
    pare_brise = pygame.Rect(largeur // 4, hauteur // 5, largeur // 2, hauteur // 6)
    pygame.draw.rect(surf, (170, 220, 255), pare_brise, border_radius=1)
    pygame.draw.rect(surf, couleur_sombre, (roue_l // 2, hauteur - hauteur // 10, largeur - roue_l, hauteur // 10))

    #Bande du milieu
    pygame.draw.line(surf, couleur_sombre, (largeur // 2, hauteur // 2.5), (largeur // 2, hauteur - hauteur // 6), max(1, largeur // 8))

    #Phares avant (jaunes) et phares arrière (rouges)
    phare_l = max(2, largeur // 5)
    phare_h = max(2, hauteur // 17)
    pygame.draw.rect(surf, (255, 245, 170), (roue_l // 2 + 1, 1, phare_l, phare_h))
    pygame.draw.rect(surf, (255, 245, 170), (largeur - roue_l // 2 - 1 - phare_l, 1, phare_l, phare_h))
    pygame.draw.rect(surf, (255, 60, 40), (roue_l // 2 + 1, hauteur - 1 - phare_h, phare_l, phare_h))
    pygame.draw.rect(surf, (255, 60, 40), (largeur - roue_l // 2 - 1 - phare_l, hauteur - 1 - phare_h, phare_l, phare_h))
    return surf



class Car:

    def __init__(self, start_col: int, start_row: int, color: tuple =(255,100,0), name = 'player 1', modele: ModeleVoiture | None = None):
        self.x = start_col * TILE_SIZE + TILE_SIZE // 2
        self.y = start_row * TILE_SIZE + TILE_SIZE // 2
        self.speed: float = 0.0
        self.angle: float = 90.0
        self.angle_volant: float = 0.0
        #Modèle de voiture choisi dans le menu (accélération, maniabilité, couleur)
        if modele is None:
            modele = MODELES_VOITURES[0]
        self.modele = modele
        self.color = color 
        self.vit_rot =0.

        self.name = name #ça c'est juste pour tester si mes checkpoints validés marchent bien 
        #Gestion des tours 
        self.nb_turn: int = 0
        self.checkpoint_valide: list = []  


        #Gestion Drift
        self.vitesse_dir: float = 0.0
        self.is_drifting: bool = False

        #Gestion Boost et de blocage
        self.duree_boost = 0.0
        self.duree_blocage = .0
        self.reset: bool = False
        
        self.sprite = self.build_sprite()

        self.objet_en_main: Item | None = None 

    def __str__(self):
        return self.name

    def __repr__(self):
        return str(self)

    def accelerate(self) -> None:

        # Changement de type d'acceleration d'un mode linéaire (avant) à un  mode logarithmique, plus naturelle
        # L'accélération dépend du modèle de voiture choisi dans le menu
        if self.speed < 0:
            self.speed += self.modele.acceleration * 1.5 
        else:
            multiplicateur = 1.0 - (self.speed / MAX_SPEED)
            self.speed += self.modele.acceleration * multiplicateur

        if self.duree_boost <= 0:
            if self.speed >= MAX_SPEED:
                self.speed = MAX_SPEED
            self.duree_boost = 0.0
        else:
            self.speed = MAX_SPEED*1.5
            self.duree_boost -= 1.0



    def decelerate(self) -> None:
        self.speed -= 1.0 # en reverse la voiture est plus lente
        if self.speed < MAX_REVERSE:
            self.speed = MAX_REVERSE


    def update_position(self, seuil_derapage=15., adhérence = 0.98, friction_derapage=0.05,) -> None:
        """
        Cette fonction sert à update la position de notre véhicule, elle va notamment gérer les notions d'adhérence de notre circuit.
    
        Attributs : 

        seuil_derapage : Détermine la facilité à déraper, varie en fonction de la surface

        adhérence : float (initialisé à 0.98 pour les cases "normales" de bitume)

        friction_derapage= : friction lors du dérapage diminuant l'angle de rotation
    
        """
        #on va chercher à ce que la voiture puisse tourner aussi à la verticale en fonction de la valeur de l'angle


        #Blocage si on se prend un item 
        if self.duree_blocage > 0:
            if not self.reset:
                self.angle +=18

            self.speed = 0 
            self.duree_blocage -= 1
        else:
            self.reset = False


        #direction roues
        rad_volant = math.radians(self.angle_volant)

        #vitesse de rotation
        self.vit_rot = (self.speed / CAR_HEIGHT)*math.tan(rad_volant)

        #angle direction voiture
        self.angle += math.degrees(self.vit_rot)

        diff_angle = (self.angle - self.vitesse_dir + 180) % 360 - 180

        force_virage = abs(math.degrees(self.vit_rot)) * self.speed
        
        if force_virage > seuil_derapage:
            self.is_drifting = True

        #si vitesse assez basse on reprend le controle
        elif abs(diff_angle) < 2.0: 
            self.is_drifting = False

        if self.is_drifting:
            #dérapage et adhérence
            self.vitesse_dir += diff_angle * friction_derapage
            self.speed *= adhérence 
        else:
            self.vitesse_dir = self.angle

        rad_vitesse = math.radians(self.vitesse_dir)

        #dans les vecteurs x et y 
        self.x += self.speed * math.sin(rad_vitesse)
        self.y -= self.speed * math.cos(rad_vitesse)

    def turn_left(self):
            self.direction = 1 if self.speed >0 else -1
    
            if self.speed != 0:
                self.angle_volant = -self.modele.angle_braquage*self.direction
    
    def turn_right(self):
        self.direction = 1 if self.speed >0 else -1
    
        if self.speed != 0:
            self.angle_volant = self.modele.angle_braquage*self.direction

    def rien(self) -> None:
        if self.speed > 0:
            self.speed -= 0.015
            if self.speed < 0:
                self.speed = 0
        else:
            self.speed += 0.015
            if self.speed > 0:
                self.speed = 0

    def build_sprite(self) -> pygame.Surface:
        return dessiner_voiture(self.color)

    def get_rotated_sprite(self) -> tuple[pygame.Surface, pygame.Rect]:
        rotated = pygame.transform.rotate(self.sprite, -self.angle)
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))
        return rotated, rect
