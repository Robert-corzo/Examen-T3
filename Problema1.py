def imprimir(mat):
    for f in mat:
        print(f)
    print()

def validar(lab, f, c, res, vidas):
    if f < 0 or f >= 9 or c < 0 or c >= 9:
        return False
    if lab[f][c] == 0:
        return False
    if res[f][c] == 1:
        return False
    
    costo = 0
    if lab[f][c] < 0:
        costo = abs(lab[f][c])
    
    if vidas - costo <= 0:
        return False
    return True

def laberinto(lab, res, f, c, vidas):
    # vida en la celdas blancas
    vida_actual = vidas
    if lab[f][c] < 0:
        vida_actual -= abs(lab[f][c])
        
    # Has perdido todas las vidas
    if vida_actual <= 0:
        return False

    # Marcar paso
    res[f][c] = 1
    
    # Meta
    if f == 0 and c == 0:
        imprimir(res)
        return True
    
    # Abajo, Derecha, Arriba, Izquierda--- Respectivamente
    movs = [(f+1, c), (f, c+1), (f-1, c), (f, c-1)]
    
    for nf, nc in movs:
        if validar(lab, nf, nc, res, vida_actual):
            if laberinto(lab, res, nf, nc, vida_actual):
                return True
                
    res[f][c] = 0
    return False
lab = [
    [1, 1, 1, 1, 0, 1, 1, 1, 1],
    [-2, 0, 0, -1, 0, 1, 0, 1, 0],
    [1, 1, 0, 1, 1, 1, 0, 1, 0],
    [0, 1, 0, -1, 0, 0, 0, -1, 0],
    [1, 1, 1, 1, 1, 1, 1, 1, 0],
    [-1, 0, 0, 0, 0, 0, 0, 1, 1],
    [1, 1, 1, 1, -1, 1, 1, 1, 0],
    [1, 0, 0, 1, 0, 1, 0, 1, 0],
    [1, 1, -1, 1, 1, 1, 0, 1, 1]
]

res = [[0 for _ in range(9)] for _ in range(9)]
if laberinto(lab, res, 8, 0, 3):
    print("Escapamos!!!!")
else:
    print("Game Over")