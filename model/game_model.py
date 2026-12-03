from constants import GameState, GRID_ROWS, GRID_COLS,donnees, GameItem,CAR_WIDTH, CAR_HEIGHT, TILE_SIZE
from model.car import Car
from model.circuit import Circuit, LISTE_CIRCUITS, CHAR_TO_TERRAIN
from model.road_tile import RoadTile
from model.modele_voiture import MODELES_VOITURES
from model.Item import Item
import pygame 
import math 

class GameModel:
    """Gère l'état du jeu, le circuit chargé et les véhicules en course."""

    def __init__(self) -> None:
        self.state: GameState = GameState.MENU
        self.circuit: Circuit | None = None

        # Gestion du nombre de joueurs, des cases départ et des items
        self.nb_player: int = 1
        self.case_depart: list[tuple[int, int]] = []
        self.cord_depart: list[list[int]] = []
        self.NB_BOOST_align : int = 2
        self.case_item: list[tuple[int, int]] = []
        self.vehicules: list[Car] = []

        #Gestion du système de win
        self.nb_turn: int = 3
        self.checkpoint: list[tuple[int , int]] = []
        self.gagnant: Car | None = None 

        #Gestion des menus de choix (voiture et circuit)
        self.modeles_voitures = MODELES_VOITURES
        self.choix_voitures: list[int] = [0, 0]  #indice de la voiture choisie par chaque joueur
        self.joueur_qui_choisit: int = 0         #0 = joueur 1, 1 = joueur 2

        #ça c'est juste pour l'animation du drapeau 
        self.dessine_drapeau: int = 0 
        self.voiture_drapeau: Car |None = None

        self.boites_en_recharge: list[Item] = []
        self.items: list[Item] = []

    def commencer_choix_voitures(self) -> None:
        """Remet le menu de choix des voitures au début (c'est le joueur 1 qui choisit)."""
        self.joueur_qui_choisit = 0

    def choisir_voiture(self, indice_voiture: int) -> bool:
        """
        Donne la voiture au joueur qui est en train de choisir, puis passe au joueur suivant.
        Renvoie True quand tous les joueurs ont choisi leur voiture.
        """
        self.choix_voitures[self.joueur_qui_choisit] = indice_voiture

        if self.joueur_qui_choisit + 1 < self.nb_player:
            self.joueur_qui_choisit += 1
            return False
        return True

    def load_circuit(self, plan_circuit: list[str]) -> None:
        """Construit la grille de tuiles et repère les cases départ et items."""
        grille_objets = []
        self.case_depart = []
        self.case_item = []
        self.checkpoint = []


        for row_idx, ligne in enumerate(plan_circuit):
            ligne_tuiles = []
            for col_idx, symbole in enumerate(ligne):

                #C'est ICI QUE LE PASSAGE AU STRING PREND TOUT SON SENS
                type_terrain = CHAR_TO_TERRAIN[symbole]

                tuile = RoadTile(col=col_idx, row=row_idx, terrain_type=type_terrain)
                if type_terrain in {5, 6}:
                    self.case_depart.append((col_idx, row_idx))
                if type_terrain == 7:
                    self.case_item.append((col_idx, row_idx))
                elif type_terrain in {8, 9, 10, 11}:
                    self.checkpoint.append((col_idx, row_idx))


                ligne_tuiles.append(tuile)
            grille_objets.append(ligne_tuiles)

        self.circuit = Circuit(grid=grille_objets)
        self.spawn_car()
        self.spawn_item()

    def spawn_car(self) -> None:
        """Place tous les joueurs actifs sur leur case de départ."""
        #On va chercher à faire le point de départ à partir de l'attribut case_depart 
        self.vehicules = []
        self.gagnant = None

        #On donne à chaque joueur la voiture qu'il a choisie dans le menu
        modele1 = self.modeles_voitures[self.choix_voitures[0]]
        modele2 = self.modeles_voitures[self.choix_voitures[1]]

        if not self.case_depart:
            joueur1 = Car(7, 1, color=modele1.couleur, modele=modele1)
        else: 
            joueur1 = Car(*self.cord_depart[0], color=modele1.couleur, modele=modele1)
        joueur1.nb_turn = self.nb_turn
        joueur1.checkpoint_valide = []
        self.vehicules.append(joueur1)

        #Création du deuxième joueur
        if self.nb_player == 2:
            if len(self.case_depart) >1:
                joueur2 = Car(*self.cord_depart[1], color=modele2.couleur, modele=modele2)
            elif self.case_depart:
                base_col, base_row = self.case_depart[0]
                joueur2 = Car(base_col + 1, base_row, color=modele2.couleur, modele=modele2)
            else:
                joueur2 = Car(8, 1, color=modele2.couleur, modele=modele2)
                
            joueur2.nb_turn = self.nb_turn
            joueur2.checkpoint_valide = []
            self.vehicules.append(joueur2)


    def respawn_single_car(self, player_idx: int) -> None:
        """Replace uniquement le véhicule sorti de piste sans toucher aux autres."""
        voiture = self.vehicules[player_idx]

            #Priorité au dernier checkpoint validé par ce véhicule
        if voiture.checkpoint_valide:
                col, row = voiture.checkpoint_valide[-1]

            #Sinon, case de départ attribuée au joueur
        elif player_idx < len(self.cord_depart):
                col, row = self.cord_depart[player_idx]

            #Sinon, décalage à côté de la première case de départ disponible
        elif self.cord_depart:
                base_col, base_row = self.cord_depart[0]
                col, row = base_col + player_idx, base_row

            #Position de secours par défaut
        else:
                col, row = 7 + player_idx, 3

        #Ensuite, on reset toutes les physiques pour éviter de continuer d'avancer en tombant
        tuile = self.circuit.get_tile(col, row)
        self.reset(voiture, col , row, tuile ) 

    def reset(self, voiture : Car, col, row, tuile : RoadTile )-> None:
        """Fonction qui permet de reset la voiture lorsque l'on sort de la piste"""
        voiture.x = col * TILE_SIZE + TILE_SIZE // 2
        voiture.y = row * TILE_SIZE + TILE_SIZE // 2

        voiture.reset = True

        voiture.duree_blocage = 20
        tuile = tuile.terrain_type
        
        if tuile == 8:
            voiture.angle = 90.0
        elif tuile == 9:
            voiture.angle = 0.
        elif tuile == 10:
            voiture.angle = 270.
        elif tuile == 11:
            voiture.angle = 180.
        voiture.speed = 0.0
        voiture.angle_volant = 0.0
        voiture.vit_rot = 0.0
        voiture.vitesse_dir = 90.0
        voiture.is_drifting = False

    def spawn_item(self) -> None:
        self.items = []
        self.boites_en_recharge = []

        for emplacement in self.case_item:
            nouvelle_item = Item(emplacement[0], emplacement[1])
            self.items.append(nouvelle_item)

    def turn_complete(self, voiture: Car) -> bool:
        """
        Valide un tour si tous les barrages de checkpoints ont été franchis.
        Returns:
            True si le véhicule vient de terminer la course (nb_turn <= 0), False sinon. On met <= pour que toutes les possiboilités soient prises
            en compte 
        """
        nb_checkpoints_requis = len(self.checkpoint) // self.NB_BOOST_align #On fait ça pour éviter que l'on doit passer par absolument TOUT les checkpoints

        if len(voiture.checkpoint_valide) >= nb_checkpoints_requis:
            voiture.nb_turn -= 1
            self.dessine_drapeau = 120
            self.voiture_drapeau = voiture

            voiture.checkpoint_valide.clear()

            if voiture.nb_turn <= 0:
                self.gagnant = voiture
                self.state = GameState.WIN
                return True

        return False

    def use_item(self, voiture : Car) -> None :
        if voiture.objet_en_main == None:
            return 
        else:
            
            objet = voiture.objet_en_main

            if objet in donnees.keys():
                #Items à effets immédiats 
                if objet == GameItem.CHAMPIGNON:
                    voiture.duree_boost = 60

                else:
                    #Items à poser/lancer sur la piste
                    #On calcule la case de la grille où se trouve la voiture
                    #Je vais le mettre légèrement en avant sinon on se prend instantannément son propre objet
                    rad = math.radians(voiture.angle)
                    dir_x = math.cos(rad)
                    dir_y = -math.sin(rad)  # Mets -math.sin(rad) si tu utilises -sin dans Car.update_position()

                    # Distance suffisante pour apparaître hors de la hitbox de la voiture
                    distance = max(CAR_WIDTH, CAR_HEIGHT) + 2
                    if objet == GameItem.BANANE:

                        spawn_x = voiture.x - dir_x * distance
                        spawn_y = voiture.y - dir_y * distance
                        color = "yellow"


                    elif objet == GameItem.CARAPACE_VERTE:
                        spawn_x = voiture.x + dir_x * distance
                        spawn_y = voiture.y + dir_y * distance
                        color = "green"

                    elif objet == GameItem.CARAPACE_ROUGE:
                        spawn_x = voiture.x + dir_x * distance
                        spawn_y = voiture.y + dir_y * distance
                        color = None 
        

                    nouvel_obstacle = Item(int(spawn_x // TILE_SIZE), int(spawn_y // TILE_SIZE))
                    nouvel_obstacle.x = spawn_x
                    nouvel_obstacle.y = spawn_y
                    nouvel_obstacle.item = objet
                    nouvel_obstacle.speed = donnees[objet][0]
                    nouvel_obstacle.angle = voiture.angle
                    nouvel_obstacle.item = objet # On lui donne son identité
                    nouvel_obstacle.speed = donnees[objet][0]#On donne aussi la vitesse de déplacement de l'item

                    if color == None:
                        nouvel_obstacle.sprite = nouvel_obstacle.build_item_sprite()
                    else:
                        nouvel_obstacle.sprite = nouvel_obstacle.build_item_sprite(color)

                    #On va venir faire directement la hitbox ici 
                    nouvel_obstacle.rect = nouvel_obstacle.sprite.get_rect(center = (nouvel_obstacle.x , nouvel_obstacle.y))
                    #On le rajoute dans la liste des items
                    self.items.append(nouvel_obstacle)

            voiture.objet_en_main = None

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

            #Ici on fait la gestion du passage des checkpoints 
            elif tuile_direction.est_un_checkpoint:
                pos = (tuile_direction.col, tuile_direction.row)
                #L'idée est de faire la distance entre le point de la tuile et le point du dernier checkpoint validé et si ce point est égale ou plus grand que la largeur
                #de notre circuit alors notre notre variable deja_pris devient False  
                deja_pris = any(
                    abs(pos[0] - c) + abs(pos[1] - r) <= self.NB_BOOST_align
                    for (c, r) in voiture.checkpoint_valide
                )
                if not deja_pris:
                    voiture.checkpoint_valide.append(pos)
                    voiture.duree_boost = 60.0
            elif tuile_direction.ligne_arrive:
                self.turn_complete(voiture)

            #Détection collision avec un objet
            surf_voit, rect_voit = voiture.get_rotated_sprite()
            mask_voit = pygame.mask.from_surface(surf_voit)

            for boite in self.items[:]:
                # Si c'est une boîte en cours de réapparition, on décrémente et on passe
                        if boite.item is None and boite.time_respawn > 0:
                            boite.time_respawn -= 1
                            continue

                        if rect_voit.colliderect(boite.rect):
                            mask_item = pygame.mask.from_surface(boite.sprite)
                            offset_x = boite.rect.x - rect_voit.x
                            offset_y = boite.rect.y - rect_voit.y

                            if mask_voit.overlap(mask_item, (offset_x, offset_y)):

                                if boite.item is None:
                                    boite.time_respawn = 180
                                    boite.handle_item()
                                    voiture.objet_en_main = boite.item
                                    boite.item = None  # La boîte redevient une caisse mystère pour sa réapparition

                                    #Gestion de la disparition et de la réaparrition des boites 
                                    boite.time_respawn = 180  # 3 secondes à 60 FPS
                                    self.boites_en_recharge.append(boite)
                                    self.items.remove(boite)
                                else:
                                    voiture.duree_blocage = 21 #On va venir se figer pendant 21 frames soit 0.3 secondes 
                                    self.items.remove(boite)

        for objet in self.items[:]:
            
            if objet.speed > 0:
                # 1. Le Modèle mémorise la position
                x0, y0 = objet.x, objet.y
                
                # 2. L'objet avance
                objet.update_position()
                
                # 3. Le Modèle vérifie la carte
                tuile = self.circuit.get_tile_at_pixel(objet.x, objet.y)
                
                if tuile is None or tuile.est_un_mur:
                    
                    # Le Modèle détruit la carapace rouge
                    if objet.item == GameItem.CARAPACE_ROUGE:
                        self.items.remove(objet)
                        
                    # Le Modèle ordonne à la carapace verte de rebondir
                    elif objet.item == GameItem.CARAPACE_VERTE:
                        objet.rebondir(x0, y0)
                        if objet.nb_rebond >=4:
                            self.items.remove(objet)

                
        # Réapparition des boîtes ramassées
        for boite in self.boites_en_recharge[:]:
            boite.time_respawn -= 1
            if boite.time_respawn <= 0:
                self.boites_en_recharge.remove(boite)
                self.items.append(boite)

        if self.dessine_drapeau > 0:
            self.dessine_drapeau-=1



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

8 : Checkpoint 
"""