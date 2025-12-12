
import numpy as np


A = np.array([10, 20, 30, 40, 50])

M = np.array([
    [ 1,  2,  3,  4],
    [ 5,  6,  7,  8],
    [ 9, 10, 11, 12]
])

print("Tableau 1D A :", A)
print("Tableau 2D M :\n", M)

# Task 2.1 – Indexer un tableau 1D

element_3 = A[2]      
element_fin = A[-1]   

print("A[2] =", element_3)
print("A[-1] =", element_fin)

# Discussion :
# Indice 0     → premier élément (10)
# Indice 2     → troisième élément (30)
# Indice -1    → dernier élément (50)


# Task 2.2 – Indexer une matrice 2D


valeur_12 = M[1, 2]    
valeur_dernier = M[-1, -1]

print("M[1, 2] =", valeur_12)
print("M[-1, -1] =", valeur_dernier)

# M[1, 2] → 7
# M[-1, -1] → 12
# Préférer la syntaxe M[i, j] à M[i][j] (plus idiomatique et efficace).

# Task 3.1 – Extraire une plage de valeurs


segment = A[1:4]      
print("A[1:4] =", segment)   






print("A[:-1] =", A[:-1])  
print("A[-3:] =", A[-3:])   

# Task 4.1 – Extraire un bloc : M[0:2, 1:]


sous_bloc = M[0:2, 1:]
print("M[0:2, 1:] =\n", sous_bloc)



# Task 4.2 – Récupérer une ligne complète


ligne_2 = M[1, :]  
print("Ligne 2 :", ligne_2)   


# Task 4.3 – Récupérer une colonne complète


colonne_3 = M[:, 2]  
print("Colonne 3 :", colonne_3)   




# Task 5.1 – Blocs centrés, colonnes multiples


bloc_central = M[0:3, 1:3]
print("Bloc central :\n", bloc_central)




# Task 5.2 – Slicing avec saut (step)


colonnes_alternées = M[:, ::2]   
print("Colonnes 0 et 2 :\n", colonnes_alternées)

# Task 5.1 – Blocs centrés, colonnes multiples
bloc_central = M[0:3, 1:3]
print("Bloc central :\n", bloc_central)



# Task 5.2 – Slicing avec saut (step)

colonnes_alternées = M[:, ::2]   # colonnes 0 et 2
print("Colonnes 0 et 2 :\n", colonnes_alternées)


# Task 7.1 – Sous-tableau indépendant


sous_copie = M[0:2, 1:3].copy()
print("Copie avant modification :\n", sous_copie)

# Modification de la copie
sous_copie[0, 0] = 999
print("Copie modifiée :\n", sous_copie)

# Vérifier que M n'a pas changé
print("M restée intacte :\n", M)

# Exercise 8.1 – Dernière colonne ×10


M[:, -1] *= 10
print("M après multiplication de la dernière colonne :\n", M)

M = np.array([
    [ 1,  2,  3,  4],
    [ 5,  6,  7,  8],
    [ 9, 10, 11, 12]
])

# Exercise 8.2 – Bloc modifié (via vue)


bloc_vue = M[1:, :2]   
bloc_vue[:] = -1
print("M après bloc -1 (via vue) :\n", M)

# Réinitialiser M
M = np.array([
    [ 1,  2,  3,  4],
    [ 5,  6,  7,  8],
    [ 9, 10, 11, 12]
])

# Exercise 8.3 – Bloc indépendant (via copie)


bloc_copy = M[1:, :2].copy()
bloc_copy[:] = -1
print("Bloc copy modifié :\n", bloc_copy)
print("M (copie intacte) :\n", M)



# Exercise 8.4 – Vecteur 1D slicing


A_original = A.copy()
A[1:-1] = 0      
print("A modifié :", A)

A = A_original
