lab = [
    ['F', 1, 1, 1, 0, 1, 1, 1, 1],
    [-2, 0, 0, -1, 0, 1, 0, 1, 0],
    [1, 1, 0, 1, 1, 1, 0, 1, 0],
    [0, 1, 0, -1, 0, 0, 0, -1, 0],
    [1, 1, 1, 1, 1, 1, 1, 1, 0],
    [-1, 0, 0, 0, 0, 0, 0, 1, 1],
    [1, 1, 1, 1, -1, 1, 1, 1, 0],
    [1, 0, 0, 1, 0, 1, 0, 1, 0],
    ['I', 1, -1, 1, 1, 1, 0, 1, 1]
]


def imprime(mat):
    for fila in mat:
        print(fila)
    print()


def valido(lab, res, f, c):
    if f < 0 or f >= len(lab):
        return False

    if c < 0 or c >= len(lab[0]):
        return False

    if lab[f][c] == 0:
        return False

    if res[f][c] == 1:
        return False

    return True


def costo(valor):
    if valor == -1:
        return 1

    if valor == -2:
        return 2

    return 0


def sollab(lab, res, f, c, vidas):

    if not valido(lab, res, f, c):
        return False

    valor = lab[f][c]

    vidas_restantes = vidas

    if valor not in ['I', 'F']:
        vidas_restantes -= costo(valor)

    if vidas_restantes <= 0:
        return False

    res[f][c] = 1

    print("Posición del :", f, c, "Vidas:", vidas_restantes)
    imprime(res)

    # Llegó a F
    if f == 0 and c == 0:
        return True

    # abajo, derecha, arriba, izquierda
    movimientos = [
        (1, 0),
        (0, 1),
        (-1, 0),
        (0, -1)
    ]

    for df, dc in movimientos:

        if sollab(
            lab,
            res,
            f + df,
            c + dc,
            vidas_restantes
        ):
            return True

    res[f][c] = 0
    return False


filas = len(lab)
cols = len(lab[0])

res = [[0] * cols for _ in range(filas)]

print("LABERINTO ORIGINAL")
imprime(lab)

if sollab(lab, res, 8, 0, 3):
    print("¡Salida encontrada!")
    print("Matriz solución:")
    imprime(res)
else:
    print("No hay salida válida")
