import random

#ATTENTION AUX ESPACES INUTILES, CAR 1 ESPACE CORRESPOND À QUELQUE CHOSE SUR PYTHON ET CONSOMME UN ESPACE
def charger_fichiertexte_contenant_les_mots():
    """Charge les mots depuis un fichier texte fourni par l'utilisateur,
    ou depuis 'mots_pendu.txt' par défaut."""

    nom_fichier = input(
        "Entre le nom de ton fichier de mots (avec l'extension .txt), "
        "ou appuies sur Entrée pour utiliser 'mots_pendu.txt' par défaut : "
    ).strip()#sert à supprimer espaces inutiles

    # Si l'utilisateur n'a rien saisi, on va utiliser le fichier par défaut donné en cours
    if nom_fichier == "":
        nom_fichier = "mots_pendu.txt"

    # extraire les mots du fichier texte du pendu,
    # ATTENTION AUX ESPACES INUTILES, CAR 1 ESPACE CORRESPOND À QUELQUE CHOSE SUR PYTHON ET CONSOMME UN ESPACE
    with open(nom_fichier, "r", encoding="utf-8") as f:
        mots = [ligne.strip() for ligne in f if ligne.strip()]
    return mots


#UTILISATION DU RANDOM POUR CHOISIR UN MORT AU HASARD--> ON DOIT DONC IMPORTER RANDOM
def choisir_mot_au_hasard(mots):
    mot_choisi=random.choice(mots)
    #transormer les lettres avec accents, par leurs lettres respectives sans accents
    # dictionnaire pour gérer les accents et cédilles
    accents = {
        "é": "e", "è": "e", "ê": "e",
        "à": "a", "â": "a",
        "ù": "u", "û": "u",
        "î": "i", "ï": "i",
        "ô": "o",
        "ç": "c",
    }

    for lettre_accentuee, lettre_simple in accents.items():
        mot_choisi = mot_choisi.replace(lettre_accentuee, lettre_simple)
    return mot_choisi

#renvoie liste avec des _ à la place des lettres
def renvoyer_liste_lettres_avec__(mot_choisi):
    liste_vide_nombre_de_lettres=[]
    for i in range(len(mot_choisi)):
        liste_vide_nombre_de_lettres.append( "_" )
    return liste_vide_nombre_de_lettres

def relancer_partie(): #fonction pour directment relancer une partie
    mots=charger_fichiertexte_contenant_les_mots()
    nouveau_mot = choisir_mot_au_hasard(mots)
    nouvelle_liste = renvoyer_liste_lettres_avec__(nouveau_mot)
    jeu_lettres_appartient_au_mot_ou_pas(nouveau_mot, nouvelle_liste)

#debut du jeu, l'utilisateur sait mtn le nombre de lettres qui composent le nom, il va mtn devoir choisir des mots au hasard
def jeu_lettres_appartient_au_mot_ou_pas ():
    mots = charger_fichiertexte_contenant_les_mots()
    mot_choisi = choisir_mot_au_hasard(mots)
    liste_vide_nombre_de_lettres = renvoyer_liste_lettres_avec__(mot_choisi)
    nombre_de_vie = 6  # nombre de vie initialisé à 6
    print("\n") #print de lignes vides pour améliorer la visibilité du programme pour l'utilisateur
    print (f"le jeu va commencer, vous avez {nombre_de_vie} vies!")
    print("À noter que le mot à trouver ne comporte aucun accent, ni aucune cédille")
    print(f"la longueur de lettres du mot secret est égale à {len(mot_choisi)}")
    print(f"voici le nombre de lettres de ton mot : {liste_vide_nombre_de_lettres} caractères, bonne chance à toi! ")
    print("\n")
    liste_lettres_choisies_par_utilisateur = [] #liste vide au début du jeu car pas encore commencé
    alphabet = ["a", "z", "e", "r", "t", "y", "u", "i", "o", "p", "m", "l", "k", "j", "h", "g", "f",
                "d", "s", "q", "w", "x", "c", "v", "b", "n"] #liste qui stocke chaque lettre de l'alphabet
    while nombre_de_vie>0:
        lettre_choisie_par_utilisateur=input("saisis ta lettre: ").lower() #utilisation de lower() pour transformer majuscules en minuscules

        #vérification si la lettre n'a pas déjà été dit
        while lettre_choisie_par_utilisateur in liste_lettres_choisies_par_utilisateur:
            print("\n")
            print("veuillez choisir une autre lettre car celle ci a déjà été dit!")
            print(f"pas de panique, voici la liste des lettres déjà dites: {liste_lettres_choisies_par_utilisateur}")
            print(f"pour t'aider, je te remontre la forme du mot secret: {liste_vide_nombre_de_lettres} ")
            lettre_choisie_par_utilisateur=input("saisis une nouvelle lettre: ").lower()

        # vérification que la lettre saisie ne contient pas d'accent

        # dictionnaire pour gérer les accents et cédilles
        accents = {
            "é": "e", "è": "e", "ê": "e",
            "à": "a", "â": "a",
            "ù": "u", "û": "u",
            "î": "i", "ï": "i",
            "ô": "o",
            "ç": "c",
        }
        while lettre_choisie_par_utilisateur in accents:
            print("\n")
            print("attention, le mot secret ne comporte aucun accent, donc tu ne dois pas saisir d'accent")
            print(f"voici la liste des lettres déjà dites {liste_lettres_choisies_par_utilisateur}")
            print(f"pour t'aider, je te remontre la forme du mot secret: {liste_vide_nombre_de_lettres} ")
            lettre_choisie_par_utilisateur = input("saisis une nouvelle lettre: ").lower()
            print("\n")

        #vérification si la lettre est bien une lettre de l'alphabet ou si la lettre est unique et pas "ab" par exemple
        #on vérifie avant si ça ne comporte pas d'accent car ci cette section de while était placée avant la section de l'accent cela ne renverrait pas la présence d'accents ou non
        while lettre_choisie_par_utilisateur not in alphabet:
            print("attention, veilles bien à saisir une lettre valide qui fait bien partie de l'alphabet, ou saisis bien une seule lettre de l'alphabet à la fois")
            print(f"voici la liste des lettres déjà dites {liste_lettres_choisies_par_utilisateur}")
            print(f"pour t'aider, je te remontre la forme du mot secret: {liste_vide_nombre_de_lettres} ")
            lettre_choisie_par_utilisateur = input("saisis une nouvelle lettre: ").lower()

        # on est sorti de la boucle while donc on sait que la lettre est nouvelle, sans accent et valide et est donc ajoutée à la liste des lettres déja dites

        if lettre_choisie_par_utilisateur in mot_choisi:
            print("\n")
            print(f"bingo, la lettre {lettre_choisie_par_utilisateur} appartient bien au mot")
            liste_lettres_choisies_par_utilisateur.append(lettre_choisie_par_utilisateur)
            # on parcourt chaque indice du mot car la lettre peut apparaitre plusieurs fois dans le mot
            for indice in range(len(mot_choisi)):
                if mot_choisi[indice] == lettre_choisie_par_utilisateur:
                    liste_vide_nombre_de_lettres[indice] = lettre_choisie_par_utilisateur
            if "_" not in liste_vide_nombre_de_lettres: #vérification si il a trouvé l'entiéreté du mot ou pas
                print("\n")
                print("bravo tu as trouvé le bon mot, félicitations à toi mon champion!")
                choix_suite_jeu_utilisateur = input("Tu as maintenant le choix de rejouer ou de te stopper ici, réponds \"oui\", si tu veux rejouer ou \"non\" si tu veux te stopper ici")
                if choix_suite_jeu_utilisateur == "oui":
                    relancer_partie()
                    return #ici return permet de sortir de la fonction principale une fois que la fonction relancer _partie s'arrête
                elif choix_suite_jeu_utilisateur == "non":
                    print("À la prochaine fois!")
                    break # permet de sortir de la fonction
                else:  # dans le cas ou la réponse n'est pas "oui" ou "non"
                    print("ta réponse à ma question comporte une erreur, par défaut le jeu se termine ici! ")
                    break
            else: #quand tout le mot n'a pas été trouvé le jeu doit continuer
                print(f"voici maintenant à quoi ressemble le mot: {liste_vide_nombre_de_lettres}")
                print(f"voici la liste des lettres déjà dites: {liste_lettres_choisies_par_utilisateur}") #aide pour le joueur
                print(f"il te reste encore {nombre_de_vie} vies ")
        else: #si la lettre ne compose pas le mot
            print("\n")
            nombre_de_vie -= 1
            print(f"hélas cette lettre n'appartient pas au mot, il te reste encore {nombre_de_vie} chances!")
            liste_lettres_choisies_par_utilisateur.append(lettre_choisie_par_utilisateur)
            print(f"voici la liste des lettres déjà dites: {liste_lettres_choisies_par_utilisateur}")
            print(f"voici à quoi ressemble le mot :  {liste_vide_nombre_de_lettres}")

            if nombre_de_vie==1: #bonus
                print("\n")
                choix_indice_ou_non=input("Il te reste maintenant une seule vie, veux tu un indice ? réponds \"oui\" si tu en veux et réponds \"non\" si tu en veux pas")
                #\" --> permet d'afficher dans un print les guillemets
                if choix_indice_ou_non=="oui":
                    print("\n")
                    print("tu es chanceux aujourd'hui, je vais te donner une lettre qui n'appartient pas au mot choisi ")

                    # faire une liste des lettres qui n'appartiennent pas au mot choisi ni à la liste des lettres déjà dites
                    liste_lettres_indice = []  # initialisation de la liste
                    for i in range(len(alphabet)):
                        if alphabet[i] not in liste_lettres_choisies_par_utilisateur and alphabet[i] not in mot_choisi:
                            liste_lettres_indice.append(alphabet[i])  # on rajoute chaque lettre de l'alphabet qui ne compose ni le mot et qui n'a pas déjà été dit dans cette liste
                    # une fois la liste créé, on utilise la fonction random pour piocher au hasard une lettre contenue dans la liste_lettres_indice
                    lettre_choisie_indice = random.choice(liste_lettres_indice)
                    print(f"voici une lettre qui n'appartient pas au mot choisi {lettre_choisie_indice} ")
                    liste_lettres_choisies_par_utilisateur.append(
                        lettre_choisie_indice)  # ajout de cette nouvelle lettre aux lettres déjà dites
                    print(f"voici maintenant la liste des lettres déjà choisies par vous : {liste_lettres_choisies_par_utilisateur}")

    if nombre_de_vie==0: #fin du jeu
        print("\n")
        print(f"hélas, tu as perdu, le mot était : {mot_choisi}")
        choix_suite_jeu_utilisateur=input("Tu as maintenant le choix de rejouer ou de te stopper ici, réponds \"oui\", si tu veux rejouer ou \"non\" si tu veux te stopper ici")
        if choix_suite_jeu_utilisateur=="oui":
            relancer_partie()
            return
        elif choix_suite_jeu_utilisateur=="non":
            print("À la prochaine fois!")

        else: #dans le cas ou la réponse n'est pas "oui" ou "non"
            print("ta réponse à ma question comporte une erreur, par défaut le jeu se termine ici! ")



jeu_lettres_appartient_au_mot_ou_pas () #lancement du jeu, appelation de la fonction qui lance le jeu

