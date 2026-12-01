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

5: Départ du joueur 1

6: Départ du joueur 2 

7: Case item (que l'on va rajouter après) 

8,9,10,11: sont des checkpoints et des boosts(chacun ayant sont orientations) ; 8 = Droite, 9 = Haut, 10 = Gauche, 11 = Bas
"""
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


#Liste des circuits proposés dans le menu : (nom affiché, grille)
LISTE_CIRCUITS = [
    ("Circuit 1", grille_circuit1),
    ("Circuit Asphalte", grille_cicuit_asphalte),
]
