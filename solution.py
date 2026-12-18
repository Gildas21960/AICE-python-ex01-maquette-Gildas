def faces_laterales(ligne):
    """Cette fonction est utilisée pour gérer les trous
    que j'avais pas pu gérer au début."""
    # on ajoute du vide (0) de chaque côté
    ligne = [0] + list(ligne) + [0]
    return sum(abs(ligne[i] - ligne[i + 1]) for i in range(len(ligne) - 1))


def solution(matrice):
    nbr_faces = 0

    # dessus + dessous (cases non vides) 
    nbr_cases_non_nulles = sum(len(ligne) - ligne.count(0) for ligne in matrice)
    nbr_faces += nbr_cases_non_nulles * 2

    # faces vues de gauche et de droite (ligne par ligne)
    nbr_faces += sum(faces_laterales(ligne) for ligne in matrice)

    # faces vues de devant et de derrière (colonne par colonne)
    colonnes = list(zip(*matrice))
    nbr_faces += sum(faces_laterales(colonne) for colonne in colonnes)

    return nbr_faces


# print(solution([[1, 0], [2, 1]]))
print(solution([[1, 3, 4], [2, 2, 3], [1, 2, 4]]))

print(solution([[2, 2], [2, 2]]))