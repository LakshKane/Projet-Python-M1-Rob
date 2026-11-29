from constants import GameState, GRID_ROWS, GRID_COLS
from model.car import Car
from model.circuit import Circuit
from model.road_tile import RoadTile
import pygame 


class GameModel:
    """Gère l'état du jeu, le circuit chargé et les véhicules en course."""

    def __init__(self) -> None:
        self.state: GameState = GameState.MENU
        self.circuit: Circuit | None = None

        # Gestion du nombre de joueurs, des cases départ et des items
        self.nb_player: int = 1
        self.case_depart: list[tuple[int, int]] = []
        self.case_item: list[tuple[int, int]] = []
        self.vehicules: list[Car] = []

    def load_circuit(self, plan_circuit: list[list[int]]) -> None:
        """Construit la grille de tuiles et repère les cases départ et items."""
        grille_objets = []
        self.case_depart = []
        self.case_item = []

        for row_idx, ligne in enumerate(plan_circuit):
            ligne_tuiles = []
            for col_idx, type_terrain in enumerate(ligne):
                tuile = RoadTile(col=col_idx, row=row_idx, terrain_type=type_terrain)

                if type_terrain in {5, 6}:
                    self.case_depart.append((col_idx, row_idx))
                elif type_terrain == 7:
                    self.case_item.append((col_idx, row_idx))

                ligne_tuiles.append(tuile)
            grille_objets.append(ligne_tuiles)

        self.circuit = Circuit(grid=grille_objets)
        self.spawn_car()

    def spawn_car(self) -> None:
        """Place tous les joueurs actifs sur leur case de départ."""
        #On va chercher à faire le point de départ à partir de l'attribut case_depart 
        self.vehicules = []
        if not self.case_depart:
            joueur1 = Car(7, 1)
        else: 
            joueur1 = Car(*self.case_depart[0])
        self.vehicules.append(joueur1)

        #Création du deuxième joueur
        if self.nb_player == 2:
            if len(self.case_depart) >1:
                joueur2 = Car(*self.case_depart[1], color= (0,0,255))

            else:
                joueur2 = Car(self.vehicules[0].x + 1 , self.vehicules[0].y +1, color=(0,0,255))
            self.vehicules.append(joueur2)


    def respawn_single_car(self, player_idx: int) -> None:
        """Replace uniquement le véhicule sorti de piste sans toucher aux autres."""

        if player_idx == 0:
            if not self.case_depart:
                self.vehicules[player_idx] = Car(7, 1)
            else: 
                self.vehicules[player_idx] = Car(*self.case_depart[0])

        else: 
            if len(self.case_depart) >1:
                joueur2 = Car(*self.case_depart[1], color= (0,0,255))

            else:
                joueur2 = Car(self.vehicules[0].x + 1 , self.vehicules[0].y +1, color=(0,0,255))
            self.vehicules.append(joueur2)


    def update(self) -> None:
        """Met à jour la physique et les collisions des véhicules."""
        if self.state != GameState.RACING or self.circuit is None:
            return


        #Ici on fait la gestion de la collision entre les voitures 
        if len(self.vehicules) > 1:
            joueur1 = self.vehicules[0]
            joueur2 = self.vehicules[1]

            #On récupère directement l'image et le rectangle de notre fonction existante
            surf1, rect1 = joueur1.get_rotated_sprite()
            surf2, rect2 = joueur2.get_rotated_sprite()

            #On vérifie d'abord si les rectangles se touchent
            if rect1.colliderect(rect2):

                #Rajouter par l'ia, Peaufiner par l'homme 
                # 3. On crée les masques "à la volée" à partir des images
                mask1 = pygame.mask.from_surface(surf1)
                mask2 = pygame.mask.from_surface(surf2)

                # 4. Calcul du décalage et vérification au pixel près
                offset_x = rect2.x - rect1.x
                offset_y = rect2.y - rect1.y
                
                if mask1.overlap(mask2, (offset_x, offset_y)):
                    
                    #Collision entre les voitures c'est exactement la même qu'avec un mur 
                    joueur1.speed = -joueur1.speed * 0.8
                    joueur2.speed = -joueur2.speed * 0.8
                    
                    # En cas d'encastrement je dois absolument replacer les voitures 
                    if joueur1.x < joueur2.x:
                        joueur1.x -= 5
                        joueur2.x += 5
                    else:
                        joueur1.x += 5
                        joueur2.x -= 5


        # Mise à jour de chaque véhicule et gestion du terrain
        for idx, voiture in enumerate(self.vehicules):
            tuile_actuelle = self.circuit.get_tile_at_pixel(voiture.x, voiture.y)
            x0, y0 = voiture.x, voiture.y

            if tuile_actuelle is None or tuile_actuelle.adhérence is None:
                adhérence_act = 0.98
                seuil_act = 15.0
                friction_act = 0.05
            else:
                adhérence_act = tuile_actuelle.adhérence
                seuil_act = tuile_actuelle.seuil_derapage
                friction_act = tuile_actuelle.friction_derapage

            voiture.update_position(
                seuil_derapage=seuil_act,
                adhérence=adhérence_act,
                friction_derapage=friction_act,
            )

            tuile_direction = self.circuit.get_tile_at_pixel(voiture.x, voiture.y)

            # Sortie de la carte : on ne replace que la voiture concernée
            if tuile_direction is None:
                self.respawn_single_car(idx)

            # Collision avec un mur / une barrière
            elif tuile_direction.est_un_mur:
                voiture.x, voiture.y = x0, y0
                voiture.speed = -voiture.speed * 0.7
#Je remets la légende ici pour ne pas avoir a le refaire plus tard 


#LEGENDE A LIRE ATTENTIVEMENT POUR FAIRE UN NOUVEAU CIRCUIT 
"""
0 : Herbe (L'extérieur du circuit)

1 : Barrière (Les murs pour les collisions)

2 : Asphalte (Friction normale)

3 : Terre (Friction réduite, glisse légère)

4 : Glace (Friction quasi nulle, glisse extrême)

5: Départ (c'est de l'asphalte)

6: 2ème départ 

7 : Case Item 
"""