from time import sleep
from random import randint

class Grille:
    def __init__(self, liste_jetons_joueurs=[]):
        self.liste_jetons_joueurs = liste_jetons_joueurs

        # CONSTANTES
        self.nb_jetons_a_aligner = 4 #4
        self.nb_colonnes = 7 #7 # Nombre de colonnes de la grille
        self.nb_lignes = 6 #6 # Nombre de lignes de la grille

        # CREATION GRILLE
        self.grille = []
        for _ in range( self.nb_colonnes ):
            self.grille.append( [' '] * self.nb_lignes )
        
        """ => donne la grille ci-dessous
        Chaque sous-liste représente une colonne du puissance 4.
        [[' ', ' ', ' ', ' ', ' ', ' '],
         [' ', ' ', ' ', ' ', ' ', ' '],
         [' ', ' ', ' ', ' ', ' ', ' '],
         [' ', ' ', ' ', ' ', ' ', ' '],
         [' ', ' ', ' ', ' ', ' ', ' '],
         [' ', ' ', ' ', ' ', ' ', ' '],
         [' ', ' ', ' ', ' ', ' ', ' ']]
        """
            
    def afficher(self, message=""):
        """
        | | | | | | | |
        | | | | | | | |
        | | | | | | | |
        | | | | | | | |
        | | | | | | | |
        | | | | | | | |
        |-|-|-|-|-|-|-|
        |0|1|2|3|4|5|6|
        
        O a joué en position 2
        """
        
        for i_ligne in range(self.nb_lignes):
            print('|', end='')
            for colonne in self.grille:
                case = colonne[i_ligne]
                print(case, end='|')
            print()
        
        # affichage des deux dernières lignes de la grille: le plancher & les numéros de colonnes
        """
        print('|-|-|-|-|-|-|-|')
        print('|0|1|2|3|4|5|6|')
        """
        print('|' + '-|'*self.nb_colonnes)
        print('|' + '|'.join( [ str(n) for n in range(self.nb_colonnes) ] ) + '|')
        
        # espace (esthétique) en-dessous de la grille
        print()
        # affichage d'un message. Par exemple: "O a joué en position 2"
        print(message)
    

    def peut_jouer_en_position(self, position):
        """
        Renvoie True si on peut jouer à la position en paramètre, False sinon.
        """
        return 0 <= position < self.nb_colonnes and self.grille[position][0] == ' '
    
    def jouer(self, position, jeton, afficher=True):
        """
        position = numéro de colonne
        afficher = annimation: on voit le jeton descendre: utilise plusieur fois self.afficher()
        """
        assert self.peut_jouer_en_position(position)
        
        # on met le jeton tout en haut de la case
        self.grille[position][0] = jeton
        
        # on va faire tomber le jeton jusqu'à qu'il y ait un jeton en-dessous de lui
        gravite = 0 # = position du jeton dans la colonne | 0 = tout en haut | -1 ou 5 = tout en bas
        while gravite + 1 < self.nb_lignes and self.grille[position][gravite + 1] == ' ': # tant qu'il n'y a rien en-dessous du jeton
            # on affiche la grille si demandé
            if afficher:
                self.afficher()
                sleep(0.3)
            
            self.grille[position][gravite + 1] = self.grille[position][gravite] # on copie le jeton en-dessous de lui
            self.grille[position][gravite] = ' ' # on supprime le jeton du dessus
            gravite += 1 # maintenant, on a le jeton qui est descendu
        
        # on affiche la grille si demandé
        if afficher:
            self.afficher(message=f"{jeton} a joué en position {position}")
            #sleep(0.3) # *** ê supprime cette ligne ?
    

    def il_y_a_un_gagnant(self):
        """
        Renvoie True s'il y a un gagnant, False sinon.
        """
        if self.get_gagnant() == None:
            return False
        else:
            return True
    
    def get_gagnant(self):
        """
        Vérifie si un joueur gagne.
        Renvoie: 'X', 'O' ou None s'il n'y a pas de vainqueur.
        """
        
        """
        Une combinaison_str est une chaîne de carcatères.
        Si on trouve 4 fois le même jeton à la suite ('XXXX' ou 'OOOO'),
        cela veut dire qu'il y a un gagnant.
        
        On créera la liste de toutes le combinaisons;
        Puis on vérifiera s'il y a un gagnant en parcourant cette liste.
        """
        liste_combinaisons_str = []
        
        # Vérifier s'il y a une colonne de 4
        for colonne in self.grille:
            str_colonne = ''.join(colonne)
            liste_combinaisons_str.append(str_colonne)
        
        # Vérifier s'il y a une ligne de 4
        for i_ligne in range(self.nb_lignes): # Pour chaque ligne
            # Création de str_ligne
            str_ligne = ''
            for colonne in self.grille:
                str_ligne += colonne[i_ligne]
            
            liste_combinaisons_str.append(str_ligne)
           
        # Vérifier s'il y a une diagonale de 4
        # diagonale dans sens /
        for ligne in range(self.nb_lignes):
            liste_combinaisons_str.append( self.get_diagonale_slash_str(0, ligne) )
        for colonne in range(1, self.nb_colonnes):
            liste_combinaisons_str.append( self.get_diagonale_slash_str(colonne, 5) )
        
        # diagonale dans sens \
        for ligne in range(self.nb_lignes):
            liste_combinaisons_str.append( self.get_diagonale_antislash_str(0, ligne) )
        for colonne in range(1, 7):
            liste_combinaisons_str.append( self.get_diagonale_antislash_str(colonne, 0) )
        
        # On vérifie s'il y a un gagnant # *** obtenir les jetons avec file_joueurs ?
        for combinaison_str in liste_combinaisons_str:
            for jeton_joueur in self.liste_jetons_joueurs:
                if jeton_joueur * self.nb_jetons_a_aligner in combinaison_str: # if "XXXX" in combinaison_str:
                    return jeton_joueur
                
        
        return None # Il n'y a aucun vainqueur
    
    def get_diagonale_slash_str(self, colonne, ligne): # slash signifie que la diagonale est dans le sens d'un /
        diagonale_str = self.grille[colonne][ligne]
        while ligne > 0 and colonne < self.nb_colonnes - 1:
            colonne += 1
            ligne -= 1
            diagonale_str += self.grille[colonne][ligne]
        return diagonale_str

    def get_diagonale_antislash_str(self, colonne, ligne): # antislash signifie que la diagonale est dans le sens d'un \
        diagonale_str = self.grille[colonne][ligne]
        while colonne < 6 and ligne < self.nb_lignes - 1:
            colonne += 1
            ligne += 1
            diagonale_str += self.grille[colonne][ligne]
        return diagonale_str


    def il_y_a_egalite(self):
        # Equivalent à savoir s'il n'y a pas de gagnant et qu'on ne peut jouer nulle part
        if self.il_y_a_un_gagnant():
            return False

        for position in range(self.nb_colonnes):
            if self.peut_jouer_en_position(position):
                return False

        return True

    def get_copie(self):
        copie = Grille(self.liste_jetons_joueurs.copy())
        
        copie_liste = []
        for colonne in self.grille:
            copie_liste.append( colonne.copy() )

        copie.grille = copie_liste
        return copie

class Joueur:
    def __init__(self, jeton, automatique=False, liste_jetons_adversaires=[]):
        self.jeton = jeton
        self.automatique = automatique # Un joueur automatique est un robot.
        self.liste_jetons_adversaires = liste_jetons_adversaires # Utile seulement si le paramètre `automatique` = True | Permet au robot de vérifier si les adversaires peuvent gagner

    def jouer(self, grille):
        if self.automatique:
            self.robot_joue(grille)
        else:
            self.humain_joue(grille)
    
    def robot_joue(self, grille):
        # Vérifier si peut gagner en 1 coup
        for position in range(grille.nb_colonnes):
            simulation_grille = grille.get_copie()

            if simulation_grille.peut_jouer_en_position(position):
                simulation_grille.jouer(position, self.jeton, afficher=False)

                if simulation_grille.get_gagnant() == self.jeton:
                    grille.jouer(position, self.jeton)
                    return
        
        
        # Vérifier si peut perdre en 1 coup
        for jeton_adversaire in self.liste_jetons_adversaires:
            for position in range(grille.nb_colonnes):
                simulation_grille = grille.get_copie()

                if simulation_grille.peut_jouer_en_position(position):
                    simulation_grille.jouer(position, jeton_adversaire, afficher=False)

                    if simulation_grille.get_gagnant() == jeton_adversaire:
                        grille.jouer(position, self.jeton)
                        return
        
        # Sinon le robot joue au hasard
        position = -1
        while not grille.peut_jouer_en_position(position):
            position = randint(0, grille.nb_colonnes - 1)
        
        grille.jouer(position, self.jeton)

    def humain_joue(self, grille):
        position = "-1"
        while not ( position.isdigit() and grille.peut_jouer_en_position(int(position)) ):
            position = input(self.jeton + ": ")
        position = int(position)

        grille.jouer(position, self.jeton)

# ***
if True:
    file_joueurs = []
    liste_jetons_joueurs = ['X', 'O']
    
    joueur1 = Joueur('X')
    joueur2 = Joueur('O', automatique=True, liste_jetons_adversaires=[ joueur1.jeton ])
    
    file_joueurs.append( joueur1 )
    file_joueurs.append( joueur2 )
else:
    nb_joueurs = 4
    file_joueurs = []
    for i in range(nb_joueurs):
        liste_jetons_adversaires = [ str(j) for j in range(nb_joueurs) if j != i]
        file_joueurs.append( Joueur(str(i), True, liste_jetons_adversaires) )
    
    liste_jetons_joueurs = [ str(j) for j in range(nb_joueurs) ]


grille = Grille(liste_jetons_joueurs)
grille.afficher()
# BOUCLE DE JEU
while not grille.il_y_a_un_gagnant() and not grille.il_y_a_egalite():
    joueur_actuel = file_joueurs[0]
    joueur_actuel.jouer(grille)

    # Changement de joueur
    file_joueurs.append( file_joueurs.pop(0) )

    #input() # ***

if grille.il_y_a_un_gagnant():
    print(grille.get_gagnant(), "a gagné !")
elif grille.il_y_a_egalite():
    print("Egalité")