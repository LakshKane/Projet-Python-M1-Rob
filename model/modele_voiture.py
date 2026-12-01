from constants import CAR_ACCELERATION, ANGLE_BRAQUAGE


class ModeleVoiture:
    """
    Caractéristiques d'un modèle de voiture que le joueur choisit dans le menu.

    Les coefficients valent 1.0 pour une voiture "normale" :
    au-dessus de 1.0 la voiture est meilleure, en dessous elle est moins bonne.
    """

    def __init__(self, nom: str, couleur: tuple, coef_acceleration: float, coef_maniabilite: float, description: str):
        self.nom = nom
        self.couleur = couleur
        self.coef_acceleration = coef_acceleration
        self.coef_maniabilite = coef_maniabilite
        self.description = description

        # Valeurs réellement utilisées par la classe Car
        self.acceleration = CAR_ACCELERATION * coef_acceleration
        self.angle_braquage = ANGLE_BRAQUAGE * coef_maniabilite


# Liste des voitures proposées dans le menu de sélection
MODELES_VOITURES = [
    ModeleVoiture("Classique", (220, 40, 40), 1.0, 1.0, "Équilibrée"),
    ModeleVoiture("Fusée", (240, 190, 30), 1.3, 0.75, "Rapide mais moins agile"),
    ModeleVoiture("Kart", (40, 170, 80), 0.8, 1.3, "Lente mais agile"),
]
