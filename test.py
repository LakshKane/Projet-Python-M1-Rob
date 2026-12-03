#Ce document est utilisé uniquement pour tester des fonctions avant de les implémenter 
"""
import json
 #je vais faire le changement de list -> string dans le circuit2
list_circuit = ''' 
    {   
        "circuit_1" : 
            {
                "name" : "circuit asphalte",
                "nb_tours" : 3,
                "nb_boost_align" : 5,
                "cord_depart": [
                    [15, 5],
                    [15, 7]
                    ],
                "grille": [
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000",
                    "00111111111111111111111111111100",
                    "00111111111111111111111111111100",
                    "00112222222222662222222222221100",
                    "00112222222222662222222222221100",
                    "00112222222222552222222222221100",
                    "00112222222222552222222222221100",
                    "00112222VV111111111111VV44441100",
                    "00112222V11111111111111V44441100",
                    "00112222210000000000001144441100",
                    "00112222210000000000001144441100",
                    "00117777710000000000001133331100",
                    "00119999910000000000001133331100",
                    "00112222V111111111111111BBBBB100",
                    "00113333VVV111111111111144440100",
                    "0011333333333333333A333333330100",
                    "0011333333333333333A333333330100",
                    "0011333333333333333A333333330100",
                    "0011333333333333333A333333330100",
                    "0010000000000000000A000000000100",
                    "00111111111111111111111111111100",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000"
                ]

            }
        , 
        "circuit_2" : 
            {
                "name" : "circuit glace",
                "nb_tours" : 4,
                "nb_boost_align" : 4,
                "cord_depart": [
                    [11, 5],
                    [11, 7]
                    ],
                "grille": [
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000",
                    "00333333333333333333333333333300",
                    "00333333333333333333333333333300",
                    "00112222226644444444444444444400",
                    "00112222226644444444444444444400",
                    "33112222225544444444444444444433",
                    "33112222225544444444444444444433",
                    "11222233331111111111113333444433",
                    "11222233331111111111113333444433",
                    "11999944333311111111113333BBBB00",
                    "11222244333311111111113333222200",
                    "11222233444433331111111133444400",
                    "11222233444433331111111133444400",
                    "11222244443300111111003344443300",
                    "11222244443300111111003344443300",
                    "11222233001111111111003333441100",
                    "11222233001111111111003333441100",
                    "11442211111111111111110033444411",
                    "11442211111111111111110033444411",
                    "00334444444444444444444444444411",
                    "00334444444444444444444444444411",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000"
                ]

            }
        ,
        "circuit_3": 
            {
                "name": "Boucle des Epingles",
                "nb_tours": 3,
                "nb_boost_align": 4,
                "cord_depart": [
                    [14, 3],
                    [14, 5]
                    ],
                "grille": [
                    "00000000000000000000000000000000",
                    "01111111111111111111111111111110",
                    "01VVV2222222266222222282222VVV10",
                    "01V22222222226622222228222222V10",
                    "01V22222222225522222228222222V10",
                    "012222V222222552222222822V222210",
                    "01222V11111111111111111111V22210",
                    "0122221001VVV22222A222222V222210",
                    "0122221001V2222222A2222222222V10",
                    "0122221001V2222222A2222222222V10",
                    "01222210012222V222A22222222VVV10",
                    "0199991001222V111111111111111110",
                    "01222210012222V222222222222VVV10",
                    "0122221001V222222222772222222V10",
                    "0122221001V222222222772222222V10",
                    "0122221001VVV22222222222VV222210",
                    "01222V11111111111111111111BBBB10",
                    "012222V4444444444444444444222210",
                    "01V22224444444444444444444422V10",
                    "01V22444444444444444444444422V10",
                    "01VVV2222222222222222222222VVV10",
                    "01111111111111111111111111111110",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000"
                ]
            }
    }
'''

LISTE_CIRCUITS = json.loads(list_circuit)
circuit = LISTE_CIRCUITS["circuit_1"]['cord_depart'][0]
print(*circuit)
"""

import math
import pygame


def dessiner_drapeau_damier(
    surface: pygame.Surface,
    x: int = 6,
    y: int = 4,
    largeur: int = 20,
    hauteur: int = 14,
    phase: float = 0.0,
) -> None:
    # 1. Mât du drapeau
    pygame.draw.line(surface, (210, 210, 210), (x, y), (x, y + hauteur + 10), 2)

    # 2. Toile à damier ondulée colonne par colonne
    nb_cols, nb_lignes = 4, 3
    case_w = largeur / nb_cols
    case_h = hauteur / nb_lignes

    for dx in range(largeur):
        amplitude = 3.0 * (dx / largeur)
        decalage_y = math.sin(dx * 0.35 + phase) * amplitude
        col = int(dx // case_w)

        for ligne in range(nb_lignes):
            couleur = (255, 255, 255) if (col + ligne) % 2 == 0 else (25, 25, 25)
            y_haut = round(y + ligne * case_h + decalage_y)
            y_bas = round(y + (ligne + 1) * case_h + decalage_y)
            pygame.draw.line(surface, couleur, (x + 1 + dx, y_haut), (x + 1 + dx, y_bas), 1)


def main() -> None:
    pygame.init()
    ecran = pygame.display.set_mode((500, 350))
    pygame.display.set_caption("Test Drapeau Pygame")
    clock = pygame.time.Clock()

    en_cours = True
    while en_cours:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (
                event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
            ):
                en_cours = False

        ecran.fill((60, 65, 75))  # Fond gris type asphalte

        # Mets phase = 0.0 si tu veux tester le rendu fixe sans animation
        phase = pygame.time.get_ticks() * 0.008

        # 1. Aperçu à taille réelle dans une tuile 32x32 px
        tuile = pygame.Surface((32, 32), pygame.SRCALPHA)
        dessiner_drapeau_damier(tuile, phase=phase)
        ecran.blit(tuile, (90, 150))
        pygame.draw.rect(ecran, (130, 130, 140), (90, 150, 32, 32), 1)

        # 2. Même tuile zoomée x5 pour vérifier les détails
        tuile_zoom = pygame.transform.scale(tuile, (32 * 5, 32 * 5))
        ecran.blit(tuile_zoom, (230, 85))
        pygame.draw.rect(ecran, (130, 130, 140), (230, 85, 32 * 5, 32 * 5), 1)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()