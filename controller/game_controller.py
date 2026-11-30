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
    Circuit, grille_circuit1,grille_cicuit_asphalte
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
            self.model.state = GameState.SELECT_CIRCUIT

        elif key == pygame.K_2:
            self.model.nb_player = 2 
            self.model.state = GameState.SELECT_CIRCUIT

        elif key == pygame.K_ESCAPE:
            self.model.state = GameState.MENU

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

        -Key 1 : Le joueur a choisi le circuit 1
        -Key 2 : Le joueur a choisi le circuit 2

    
    Toute autre touche est ignorée.
        """

        if key == pygame.K_1:
            self.grille_actuelle = grille_circuit1

            self.model.load_circuit(grille_circuit1)#On va venir charger le circuit sélectionné 
            self.model.state = GameState.RACING

        
        elif key == pygame.K_2:
            self.grille_actuelle = grille_cicuit_asphalte

            self.model.load_circuit(grille_cicuit_asphalte)
            self.model.state = GameState.RACING

        elif key == pygame.K_ESCAPE:
            self.model.state = GameState.SELECT_PLAYER
            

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
        else:
            car.rien()
    



    def render(self) -> None:
        self.view.draw(self.model)



    def quit(self) -> None:
        self.running = False
        pygame.quit()
        sys.exit()
