Le projet avait été débuté en amont, dès l'annonce, mais suite à un problème de matérielle (changement de PC), on a perdu du temps à récupérer le projet.

Dans ce projet on s'est énormément aidé du code que l'on nous a fourni en début du projet. Notamment pour tout ce qui est dessin des menus car commme vous allez le remarquer ils sont tous similaires.

Ensuite pour le mouvement de la voiture et d'autres fonctionnalités on s'est aussi aidé de pas mal de vidéo tuto disponible sur Youtube(Toutes les références seront données à la fin de ce README).

Concernant l'utilisation de L'IA:

Au début du projet elle a surtout servis de professeur dans la compréhension de la bibliothèque Pygame

Dans le projet l'IA a été utilisé uniquement pour le debuggage du code. Par exemple, pendant la réalisation des checkpoints et plus globalement de la méthode pour gagner. On est resté plusieurs minutes sans comprendre pourquoi notre code ne fonctionnait pas et cela  était dû car à la base on avait mis la ligne d'arrivée en tant que checkpoint.

Si on doit donner en toute honnêteté le pourcentage humain machine celui-ci serait de 80%(humain) et 20%(machine)

Dans la description de notre circuit nous avions premièrement utilisé la méthode de liste avec des int pour décrire chaque case. Le gros soucis que l'on a eu lorsque l'on a voulue faire des circuits plus détaillé est que si on veut faire de plus petites cases pour avoir plus de détails, notre grille qui est une liste devient exponentiellement grande. Par exemple si on veut une taille de tuile plus petite par exemple des Tuiles de 16 pixels. On va nécessairement devoir faire une grille (liste) de taille 64x48 ce qui fait une liste ENORME surtout si on veut créer des circuits à la main.
Pour y remédier, on va devoir trouver une autre méthode de description de circuit et donc faire des changements majeurs que ce soit sur le Circuit que dans la classe ROADTILE. L'idée est de passé les arguments de la grille en un string qui va ensuite être lu et traduit par notre classe RoadTile à l'aide d'un dictionnaire. Cela semble être la solution la plus simple et la plus efficace sans perdre trop de temps à refaire tout le code et sans utilisé l'ia pour convertir nos grilles 16*12 en 64*48



Bibliographie :

vidéos/chaines youtube :

&#x20;   -https://youtu.be/L3ktUWfAMPg?si=6JhztgERYn5SFS6I
    
    -Tech with Tim
    
    -daFluffyPotato
    
    -Grave (les 10 vidéos pour faire son premier jeu sur Pygame) 

&#x09;

&#x20;   -**https://www.youtube.com/watch?v=lCvic77kf0M (Vidéo de mécanique sur la force centrifuge pour le drift**
 

IA utilisée:

&#x20;   -Google Gemini Uniquement


Machine Virtuel utilisée:

&#x20;   -Visual Studio Code 
    

