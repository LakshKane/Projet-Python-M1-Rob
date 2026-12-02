#Ce document est utilisé uniquement pour tester des fonctions avant de les implémenter 

import json
 #je vais faire le changement de list -> string dans le circuit2
list_circuit = ''' 
    {
        "circuit_1" : 
            {
                "name" : "circuit asphalte",
                "nb_tours" : 3,
                "nb_boost_align" : 2,
                "grille" : [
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
circuit = LISTE_CIRCUITS["circuit_1"]
print(LISTE_CIRCUITS['circuit_2']['grille'])
