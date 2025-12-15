print("Hello World")

# Création de liste classique
carres = []
for x in range(10):
    carres.append(x ** 2)
    print(carres)

# Compréhension de liste - Python idiomatique !
carres = [x ** 2 for x in range(10)]

# Avec condition (filtre)
pairs = [x for x in range(10) if x % 2 == 0]
# [0, 2, 4, 6, 8]

# Avec transformation
mots = ["HELLO", "WORLD", "PYTHON"]
mots_lower = [mot. lower() for mot in mots]
# ['hello', 'world', 'python']

# Liste 2D
matrice = [[i + j for j in range(3)] for i in range(3)]
# [[0, 1, 2], [1, 2, 3], [2, 3, 43]