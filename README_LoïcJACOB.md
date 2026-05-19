# FICHIER READ_ME

# Utilisation

Pour lancer le jeu, ouvrir un terminal dans le dossier contenant le script puis exécuter la commande : python pendu.py

Au démarrage, le programme demande à l'utilisateur le nom du fichier texte à utiliser.

Si l'utilisateur souhaite utiliser sa propre liste de mots, il doit impérativement déposer son fichier texte (au format .txt, un mot par ligne) dans le même répertoire que le script Python pendu.py, puis exécuter le script et entrer le nom du fichier lorsque cela lui est demandé.

Si l'utilisateur appuie simplement sur la touche Entrée sans saisir de nom, le fichier par défaut mots_pendu.txt sera utilisé.

# Règles du jeu

- Le programme choisit un mot au hasard dans le fichier texte.
- Le joueur commence la partie avec 6 vies.
- À chaque tour, le joueur propose une lettre.
- Si la lettre se trouve dans le mot, elle est révélée à sa ou ses positions.
- Si la lettre n'appartient pas au mot, le joueur perd une vie.
- La partie se termine quand le joueur a trouvé le mot complet (victoire) ou quand il n'a plus de vies (défaite).
- À la fin de la partie, le joueur peut choisir de rejouer ou de quitter.

# Fonctionnement du code

Le programme est composé uniquement de fonctions.

- charger_fichiertexte_contenant_les_mots() : demande à l'utilisateur le nom du fichier texte, l'ouvre, et retourne la liste des mots qu'il contient.
- choisir_mot_au_hasard(mots) : sélectionne un mot au hasard dans la liste et remplace les lettres accentuées par leurs équivalents sans accent (par exemple é devient e, ç devient c, etc…).
- renvoyer_liste_lettres_avec__(mot_choisi) : crée une liste de tirets bas qui représente le mot caché à afficher au joueur.
- jeu_lettres_appartient_au_mot_ou_pas() : fonction principale qui gère le déroulement du jeu (saisie des lettres, vérifications, mise à jour des vies, affichage, fin de partie), agit comme une fonction main
- relancer_partie() : permet de relancer une nouvelle partie avec un nouveau mot après une victoire ou une défaite.

Le programme effectue plusieurs vérifications sur la saisie du joueur :

- la lettre n'a pas déjà été proposée,
- la lettre ne contient pas d'accent,
- la lettre fait bien partie de l'alphabet et est une seule lettre.

Bonus : Lorsqu'il ne reste plus qu'une seule vie au joueur, le programme propose un indice en révélant au hasard une lettre qui n'appartient pas au mot.

# Format du fichier de mots

Le fichier texte doit contenir un mot par ligne, sans espace inutile. Les lignes vides sont automatiquement ignorées et les accents sont gérés par le programme.
