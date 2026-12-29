# Puissance 4 en Python

Puissance 4 dans le terminal, contre un adversaire qui ne laisse pas passer les coups évidents, mais qu'on peut battre.
J'ai développé ce projet quand j'étais en Terminale, spécialité NSI (Numérique et Sciences Informatiques).
Je me suis fixé moi-même cet objectif et je l'ai mené sans étapes imposées par mon professeur.

## Fonctionnalités

- Plateau affiché en texte dans le terminal
- Animation du jeton qui tombe
- Détection de la victoire (ligne, colonne, deux diagonales) et de l'égalité
- Un adversaire joué par l'ordinateur

## Lancer le jeu

Il faut Python 3.6 ou plus récent. Aucune bibliothèque à installer.

Sous Windows :

```powershell
py main.py
```

Sous macOS ou Linux :

```bash
python3 main.py
```

## Comment jouer

Vous jouez les `X` et vous commencez. Tapez le numéro d'une colonne (de 0 à 6) puis Entrée.
Le premier à aligner 4 jetons gagne.

## Comment joue l'adversaire

À chaque tour, il applique trois règles, dans cet ordre :

1. S'il peut gagner en un coup, il gagne.
2. Sinon, si vous pouvez gagner au coup suivant, il vous bloque.
3. Sinon, il joue au hasard.

Pour trouver ces coups, il essaie chaque colonne sur une **copie de la grille**.

Il ne calcule pas toutes les possibilités, et c'est voulu : un adversaire imbattable ne serait pas amusant.
Plusieurs façons de le battre :

- **La fourchette** : créer deux possibilités de gagner en même temps. Il ne peut en bloquer qu'une.
- **Le piège par-dessus** : préparer une case gagnante juste au-dessus d'une autre case. Quand il joue en dessous, pour vous bloquer ou par hasard, il vous ouvre la voie.

## Organisation du code

| Classe | Rôle |
|---|---|
| `Grille` | état du plateau, affichage, chute du jeton, détection du gagnant |
| `Joueur` | saisie du joueur humain ou choix du coup par le programme |

## Pistes d'amélioration

**Pour augmenter la difficulté :**

- Vérifier, avant de jouer, que son coup ne vous permet pas de gagner juste après
- Repérer les fourchettes un coup à l'avance

**Pour le confort et la fiabilité :**

- Effacer l'écran entre deux affichages, pour que la grille reste au même endroit
- Afficher les jetons en couleur
- Refuser les saisies comme `²`, qui font actuellement planter le jeu