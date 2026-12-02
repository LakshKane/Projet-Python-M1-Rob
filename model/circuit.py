from model.road_tile import RoadTile
from constants import TILE_SIZE


class Circuit:

    def __init__(self,  grid: list[list[RoadTile]]):
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0]) if grid else 0

    def get_tile(self, col: int, row: int) -> RoadTile | None:
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.grid[row][col]
        return None

    def get_tile_at_pixel(self, px: float, py: float) -> RoadTile | None:
        col = int(px // TILE_SIZE)
        row = int(py // TILE_SIZE)
        return self.get_tile(col, row)

    def pixel_width(self) -> int:
        return self.cols * TILE_SIZE

    def pixel_height(self) -> int:
        return self.rows * TILE_SIZE

#On va venir créer un premier circuit soit une grille 2D qui va ensuite être lu dans notre fonction game_controller puis envoyer au draw_circuit
#Pour faire un circuit on va utiliser les constantes GRID_COLS et GRID_ROWS qui sont respectivement le nombre de colonnes et le nombre de ligne d'un circuit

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

#Je vais essayer de faire les circuits en json pour que ce soit plus lisible et plus facile à gérer 
import json

list_circuit = ''' 
    {   
        "circuit_1" : 
            {
                "name" : "circuit asphalte",
                "nb_tours" : 3,
                "nb_boost_align" : 2,
                "grille": [
                    "0000000000000000",
                    "0111111111111110",
                    "0122222622222210",
                    "0122222522222210",
                    "0122111111114410",
                    "0122100000014410",
                    "0177100000013310",
                    "019911111111BB10",
                    "013333333A333310",
                    "013333333A333310",
                    "0111111111111110",
                    "0000000000000000"
                ]


            }
        , 
        "circuit_2" : 
            {
                "name" : "circuit glace",
                "nb_tours" : 4,
                "nb_boost_align" : 2,
                "grille": [
                    "0000000000000000",
                    "0333333333333330",
                    "0122264444444440",
                    "3122254444444443",
                    "1223311111133443",
                    "1994331111133BB0",
                    "1223443311113440",
                    "1224430111034430",
                    "1223011111033410",
                    "1421111111103441",
                    "0344444444444441",
                    "0000000000000000"
                ]

            }
    }
'''

LISTE_CIRCUITS = json.loads(list_circuit)
#Super important pour éviter de changer tout notre code. En passant par la méthode d'un string plutôt que la méthode de list que l'on avait
#déjà implémenter et décrite. On va faire un dictionnaire avec toutes les propriétés de nos tuiles, pour garder l'idée du début et la fusionner avec 
#l'idée du string(je parle de CHAR_TO_TERRAIN)
CHAR_TO_TERRAIN: dict[str, int] = {
    "0": 0,   # Mur / Vide
    "1": 1,   # Herbe
    "2": 2,   # Asphalte
    "3": 3,   # Terre
    "4": 4,   # Glace
    "5": 5,   # Départ / Arrivée J1
    "6": 6,   # Départ / Arrivée J2
    "7": 7,   # Case item
    "8": 8,   # Boost gauche
    "9": 9,   # Boost haut
    "A": 10,  # Boost droite (remplace 10)
    "B": 11,  # Boost bas (remplace 11)
    "V": 12,  # Vibreur (nouveau terrain)
}


"""

#Liste des circuits proposés dans le menu : (nom affiché, grille)
LISTE_CIRCUITS = [
    ("Circuit 1", grille_circuit1),
    ("Circuit Asphalte", grille_cicuit_asphalte),
]

Je garde ici la version précédente de la description des circuits pour ne pas le perdre au cas où
grille_circuit1 = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 1, 2, 2, 2, 2, 2, 6, 2, 2, 2, 2, 2, 2, 1, 0],
    [0, 1, 2, 2, 2, 2, 2, 5, 2, 2, 2, 2, 2, 2, 1, 0],
    [0, 1, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 4, 4, 1, 0],
    [0, 1, 2, 2, 1, 0, 0, 0, 0, 0, 0, 1, 4, 4, 1, 0],
    [0, 1, 7, 7, 1, 0, 0, 0, 0, 0, 0, 1, 3, 3, 1, 0],
    [0, 1, 9, 9, 1, 1, 1, 1, 1, 1, 1, 1, 11, 11, 1, 0],
    [0, 1, 3, 3, 3, 3, 3, 3, 3, 10, 3, 3, 3, 3, 1, 0],
    [0, 1, 3, 3, 3, 3, 3, 3, 3, 10, 3, 3, 3, 3, 1, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
]

grille_cicuit_asphalte = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0],
    [0, 1, 2, 2, 2, 6, 4, 4, 4, 4, 4, 4, 4, 4, 4, 0],
    [3, 1, 2, 2, 2, 5, 4, 4, 4, 4, 4, 4, 4, 4, 4, 3],
    [1, 2, 2, 3, 3, 1, 1, 1, 1, 1, 1, 3, 3, 4, 4, 3],
    [1, 9, 9, 4, 3, 3, 1, 1, 1, 1, 1, 3, 3, 11, 11, 0],
    [1, 2, 2, 3, 4, 4, 3, 3, 1, 1, 1, 1, 3, 4, 4, 0],
    [1, 2, 2, 4, 4, 3, 0, 1, 1, 1, 0, 3, 4, 4, 3, 0],
    [1, 2, 2, 3, 0, 1, 1, 1, 1, 1, 0, 3, 3, 4, 1, 0],
    [1, 4, 2, 1, 1, 1, 1, 1, 1, 1, 1, 0, 3, 4, 4, 1],
    [0, 3, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 1],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
]
"""
