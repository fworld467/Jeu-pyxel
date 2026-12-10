import pyxel

niveau1 = """
#######
#J....#
#.###.#
#.#C#.#
#...#S#
#######
""".strip()

niveau2 = """
########
#J..#..#
#.#.#C.#
#.#.X..#
#.....S#
########
""".strip()

niveau3 = """
#########
#J.#....#
#..#.##.#
#....C..#
#..X....#
#.###..S#
#########
""".strip()

niveaux = [niveau1, niveau2, niveau3]

niveau_actuel = 0
cle = False

def creer_grille(texte):
    grille = []
    lignes = texte.split("\n")
    for ligne in lignes:
        grille.append(list(ligne))
    return grille

def trouver_joueur(grille):
    for row in range(len(grille)):
        for col in range(len(grille[row])):
            if grille[row][col] == "J":
                return row, col

grille = creer_grille(niveaux[niveau_actuel])

def bouger(dy, dx):
    global grille, niveau_actuel, cle

    row, col = trouver_joueur(grille)
    new_row = row + dy
    new_col = col + dx
    case = grille[new_row][new_col]

    if case == ".":
        grille[row][col] = "."
        grille[new_row][new_col] = "J"

    elif case == "C":
        cle = True
        grille[row][col] = "."
        grille[new_row][new_col] = "J"

    elif case == "X":
        cle = False
        grille = creer_grille(niveaux[niveau_actuel])

    elif case == "S" and cle == True:
        niveau_actuel = niveau_actuel + 1
        cle = False
        if niveau_actuel >= len(niveaux):
            niveau_actuel = 0
        grille = creer_grille(niveaux[niveau_actuel])

def update():
    global grille, cle

    if pyxel.btnp(pyxel.KEY_UP):
        bouger(-1, 0)
    elif pyxel.btnp(pyxel.KEY_DOWN):
        bouger(1, 0)
    elif pyxel.btnp(pyxel.KEY_LEFT):
        bouger(0, -1)
    elif pyxel.btnp(pyxel.KEY_RIGHT):
        bouger(0, 1)
    elif pyxel.btnp(pyxel.KEY_R):
        cle = False
        grille = creer_grille(niveaux[niveau_actuel])

def draw():
    pyxel.cls(0)
    taille = 14

    for row in range(len(grille)):
        for col in range(len(grille[row])):
            case = grille[row][col]
            x = col * taille
            y = row * taille

            if case == "#":
                pyxel.rect(x, y, taille, taille, 5)
            elif case == "J":
                pyxel.rect(x, y, taille, taille, 11)
            elif case == "C":
                pyxel.rect(x, y, taille, taille, 10)
            elif case == "S":
                pyxel.rect(x, y, taille, taille, 8)
            elif case == "X":
                pyxel.rect(x, y, taille, taille, 2)

    pyxel.text(5, 110, "Niveau " + str(niveau_actuel + 1) + "/3", 7)

pyxel.init(130, 125, title="Labyrinthe")
pyxel.run(update, draw)
