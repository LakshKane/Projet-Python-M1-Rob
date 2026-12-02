WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 768
FPS = 60

TILE_SIZE = 64
GRID_COLS = 16
GRID_ROWS = 12


HUD_size = (260 , 46) #taille de l'hud


NB_BOOST_align = 2 #largeur du circuit 

CAR_ACCELERATION = 1.5
CAR_WIDTH = 15
CAR_HEIGHT = 30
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


# --- Couleurs UI ---
COLOR_BG = (15, 15, 25)
COLOR_TEXT = (240, 240, 240)
COLOR_ACCENT = (255, 200, 0)
COLOR_PANEL = (30, 30, 50)
COLOR_PANEL_BORDER = (60, 60, 100)