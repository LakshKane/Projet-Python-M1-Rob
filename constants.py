WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 768
FPS = 60

TILE_SIZE = 32
GRID_COLS = 32
GRID_ROWS = 24


HUD_size = (260 , 46) #taille de l'hud



NB_BOOST_align = 4 #largeur du circuit 

CAR_ACCELERATION = 1.5
CAR_WIDTH = 18
CAR_HEIGHT = 34
ANGLE_BRAQUAGE = 20
MAX_SPEED= 4.5
MAX_REVERSE = -2



class GameState:
    MENU = "menu"
    RACING = "racing"
    PAUSE = "pause"
    SELECT_CIRCUIT  = "sélection du circuit"
    SELECT_PLAYER = "Sélection des joueurs" 
    SELECT_VOITURE = "Sélection de la voiture"
    WIN = "Jeu gagné"



# Gestion des boîtes
BOX_WIDTH = 30
BOX_HEIGHT = 30

BOX_SIZE = (BOX_WIDTH, BOX_HEIGHT)
ITEM_SIZE = (TILE_SIZE //3, TILE_SIZE//3)

class GameItem:
    BOITE = 'Boite mystère'
    CHAMPIGNON = "champignon"
    BANANE = "banane"
    CARAPACE_ROUGE = "Carapace rouge"
    CARAPACE_VERTE = "Carapace verte"
    
donnees: dict = {
    GameItem.BOITE : (0, "ramassage"),
    GameItem.CHAMPIGNON :  (0 , "boost"),
    GameItem.BANANE : (0 , "stop"), 
    GameItem.CARAPACE_ROUGE : (MAX_SPEED + 2, "stop"),
    GameItem.CARAPACE_VERTE : (MAX_SPEED + 2, "stop"),
}


# --- Couleurs UI ---
COLOR_BG = (15, 15, 25)
COLOR_TEXT = (240, 240, 240)
COLOR_ACCENT = (255, 200, 0)
COLOR_PANEL = (30, 30, 50)
COLOR_PANEL_BORDER = (60, 60, 100)
COULEUR_TEXTE_SOMBRE = (25, 25, 35)