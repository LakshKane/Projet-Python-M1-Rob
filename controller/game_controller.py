import pygame
import sys
from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, FPS,
    GameState
)
from model.game_model import GameModel
from view.game_view import GameView
from controller.input_handler import InputHandler
from model.circuit import (
    Circuit, LISTE_CIRCUITS
)


class GameController:

    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()
        self.model = GameModel()
        self.view = GameView(self.screen)
        self.input_handler = InputHandler()
        self.running = True

        self.grille_actuelle = None


        

    def run(self) -> None:
        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(FPS)

    def handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit()

            elif event.type == pygame.KEYDOWN:
                self.handle_keydown(event.key)





    def handle_keydown(self, key: int) -> None:

        state = self.model.state

        if state == GameState.MENU:
            self.handle_menu_key(key)

        if state == GameState.RACING:
            if key == pygame.K_ESCAPE:
                self.model.state = GameState.PAUSE

        if state == GameState.PAUSE:
            self.handle_pause(key)

        if state == GameState.SELECT_CIRCUIT:
            self.handle_select_circuit(key)

        if state == GameState.SELECT_PLAYER:
            self.handle_select_player(key)

        if state == GameState.SELECT_VOITURE:
            self.handle_select_voiture(key)
            
        if state == GameState.WIN: 
            self.handle_win(key)

    def handle_select_player(self, key: int)->None :
        """
    Gère les entrées clavier du joueur lorsque le jeu est en pause.

    Interprète la touche pressée pour modifier le nombre de joueur (1 ou 2):
        -Touche 1 : le joueur met le jeu en solo 
        -Touche 2 : Mode de jeu 2 joueurs 
        -Echap : on retourne sur le menu 
    Toute autre touche est ignorée.
        """
        if key == pygame.K_1:
            self.model.nb_player = 1
            self.model.commencer_choix_voitures()
            self.model.state = GameState.SELECT_VOITURE

        elif key == pygame.K_2:
            self.model.nb_player = 2 
            self.model.commencer_choix_voitures()
            self.model.state = GameState.SELECT_VOITURE

        elif key == pygame.K_ESCAPE:
            self.model.state = GameState.MENU

    def handle_select_voiture(self, key: int) -> None:
        """
        Gère les entrées clavier dans le menu de choix de la voiture.

            - 1, 2 ou 3 : choisir la voiture 1, 2 ou 3 (puis c'est au joueur 2 de choisir s'il y a 2 joueurs)
            - Echap : revenir au choix du joueur 1, ou au menu du nombre de joueurs
        """
        indice_voiture = None
        if key == pygame.K_1:
            indice_voiture = 0
        elif key == pygame.K_2:
            indice_voiture = 1
        elif key == pygame.K_3:
            indice_voiture = 2

        if indice_voiture is not None:
            tout_le_monde_a_choisi = self.model.choisir_voiture(indice_voiture)
            if tout_le_monde_a_choisi:
                self.model.state = GameState.SELECT_CIRCUIT

        elif key == pygame.K_ESCAPE:
            if self.model.joueur_qui_choisit > 0:
                self.model.joueur_qui_choisit -= 1
            else:
                self.model.state = GameState.SELECT_PLAYER

    def lancer_circuit(self, circuit: str) -> None:
        """Charge le circuit numéro indice de LISTE_CIRCUITS et lance la course."""
        grille = LISTE_CIRCUITS[circuit]["grille"]
        self.grille_actuelle = grille
        self.model.nb_turn = LISTE_CIRCUITS[circuit]['nb_tours']
        #Ce sera utile pour la distance que l'on calcule dans update
        self.model.NB_BOOST_align = LISTE_CIRCUITS[circuit]['nb_boost_align']
        self.model.cord_depart = LISTE_CIRCUITS[circuit]['cord_depart']

        self.model.load_circuit(grille)
        self.model.state = GameState.RACING

    def handle_win(self, key: int) -> None:
        """
        Gère les entrées clavier sur l'écran de victoire.
        """
        if key == pygame.K_r:
            self.model.load_circuit(self.grille_actuelle)
            self.model.state = GameState.RACING
        elif key == pygame.K_c:
            self.model.state = GameState.SELECT_CIRCUIT
        elif key == pygame.K_ESCAPE:
            self.quit()


    def handle_pause(self, key:int) -> None:
        """
    Gère les entrées clavier du joueur lorsque le jeu est en pause.

    Interprète la touche pressée pour modifier l'état du modèle de jeu ou
    relancer le circuit actuelle :
        - Entrée (`pygame.K_RETURN`) : reprend la course en cours.
        - R (`pygame.K_r`) : recharge le circuit actuel et relance la course.
        - C (`pygame.K_c`) : retourne à l'écran de sélection des circuits.
        - Échap (`pygame.K_ESCAPE`) : quitte proprement l'application.

    Toute autre touche est ignorée.
        """
        if key == pygame.K_RETURN:
            self.model.state = GameState.RACING

        elif key == pygame.K_r:
            self.model.load_circuit(self.grille_actuelle)
            self.model.state = GameState.RACING

        elif key == pygame.K_c:
            self.model.state = GameState.SELECT_CIRCUIT

        elif key == pygame.K_ESCAPE:
            self.quit()



#permet de faire les manipulations dans le menu de sélection des circuits
    def handle_select_circuit(self, key: int)-> None:
        """
    Gère les entrées clavier du joueur lorsque le jeu est dans le menu selection des circuits.

    Interprète la touche pressée pour modifier l'état du modèle de jeu pour rentrer dans le mode race:

        -Key 1 : lancer le circuit 1
        -Key 2 : lancer le circuit 2
        -Echap : revenir au choix des voitures

    
    Toute autre touche est ignorée.
        """
        circuit = "circuit_"

        if key == pygame.K_1:
            circuit += f"{1}"
            self.lancer_circuit(circuit)

        elif key == pygame.K_2:
            circuit += f"{2}"
            self.lancer_circuit(circuit)

        elif key == pygame.K_3:
            circuit += f"{3}"
            self.lancer_circuit(circuit)

        elif key == pygame.K_ESCAPE:
            self.model.commencer_choix_voitures()
            self.model.state = GameState.SELECT_VOITURE
            

    def handle_menu_key(self, key: int) -> None:
        if key == pygame.K_RETURN:
            self.model.state = GameState.SELECT_PLAYER
        elif key == pygame.K_ESCAPE:
            self.quit()




    def update(self) -> None:
        if self.model.state != GameState.RACING:
            return

        p1_input = self.input_handler.get_inputs_p1()
        car = self.model.vehicules[0]
        self.apply_input(car, p1_input)

        if self.model.nb_player == 2: 
            car2 = self.model.vehicules[1]
            car2.name = "player 2"
            self.apply_input(car2, self.input_handler.get_inputs_p2())

        self.model.update()




    def apply_input(self, car, player_input) -> None:
        if player_input['accelerate']:
            car.accelerate()
        elif  player_input['decelerate']:
            car.decelerate()
        car.angle_volant = 0
        if player_input['turn_right']:
            car.turn_right()
        if player_input['turn_left']:
            car.turn_left()
        if player_input["Use item"]:
            self.model.use_item(car)
        else:
            car.rien()
    



    def render(self) -> None:
        self.view.draw(self.model)



    def quit(self) -> None:
        self.running = False
        pygame.quit()
        sys.exit()
