#ercici 1:
import math
def Ct(C0, k, t):
    return C0 * math.exp(-k*t)

T = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25]
llista = []

for i in T:
    CT = Ct(200, 3, i)
    print(CT)
    llista.append(CT)

print(llista)
#exercici 2:
LL = [1,2,3,4,5,6,7,8,9,2,2,2,2]
v = bool
def analitzar_element(llista, element):
    contador = 0
    for e in llista:
        if e == element:
            for i in llista:
                if i == element:
                    contador += 1
                else:
                    pass
            v = True
            return True, contador  
        else:
            v = False
            pass
    if v == False:
        return f"{element} no esta a la llista."
    

print(analitzar_element(LL, 2))
#exercici 3:
def fibonacci(n):
    if n<=0:
        return [0]
    elif n == 1:
        return[0,1]
    else:
        S = [0,1]
    for r in range(0, n+1):
        c = S[-2] + S[-1]
        S.append(c)
    return S
print(fibonacci(30))
#exercici 4:
def creixemntbact(P0, r):
    P1 = P0 * (1 + r)
    return P1

P0 = 1000
llista_365 = []
for dia in range(365):
    i = creixemntbact(P0, 0.01)
    print(f"Dia {dia + 1}: {i:.2f} bacteris")
    P0 = i

#exercici 5:
from IPython.display import clear_output
def mostra_taulell(taulell, diccionari_jugadors):
    print("    " + "   ".join(str(i) for i in range(N)))
    for fila in range(N):
        contingut = " | ".join(diccionari_jugadors[taulell[fila][columna]] for columna in range(N))
        print(f" {fila}  {contingut}")
        if fila < N - 1:
            print("   " + "---+" *(N - 1) + "---")
    print()
    return
def demana_posicio():
    try:
        fila = int(input("Dona'm la fila on vols posar la peça (valor entre 0 i {}): ".format(N-1)))
        while fila < 0 or fila > N - 1:
            fila = int(input("Siusplau, dona'm be la fila on vols posar la peça (valor entre 0 i {}): ".format(N-1)))
    except:
        return None, None
    try:
        columna = int(input("Dona'm la columna on vols posar la peça (valor entre 0 i {}): ".format(N-1)))
        while columna < 0 or columna > N - 1:
            columna = int(input("Siusplau, dona'm be la columna on vols posar la peça (valor entre 0 i {}): ".format(N-1)))
    except:
        return None, None
    return fila, columna
def actualitza_taulell(taulell,fila,columna,jugador):
    taulell[fila][columna] = jugador
    return taulell
def canvi_jugador(jugador):
    return jugador*(-1)
def comprovar_victoria(taulell,jugador):
    # Victoria files
    for fila in range(0,N):
        suma = 0 
        for columna in range(0,N):
            suma += taulell[fila][columna]
        if suma == N*jugador:
            return True
    # Victoria columnes
    for columna in range(0,N):
        suma = 0
        for fila in range(0,N):
            suma += taulell[fila][columna]
        if suma == N*jugador:
            return True
    # Victoria diagonal principal
    suma = 0
    for diagonal in range(0,N):
        suma += taulell[diagonal][diagonal]
    if suma == N*jugador:
        return True
    # Victoria diagonal secundària
    suma = 0
    for diagonal in range(0,N):
        suma += taulell[diagonal][N-1-diagonal]
    if suma == N*jugador:
        return True
    return False

def jugar_partida():
    global taulell, jugador_actual, diccionari_jugadors
    taulell = []
    for i in range(N):
        taulell.append([0]*N)
    condicio_victoria = False
    comptador = 0
    mostra_taulell(taulell, diccionari_jugadors)
    while not condicio_victoria and comptador < N*N:
        fila, columna = demana_posicio()
        if fila is None or columna is None:
            print("Entrada no vàlida. Torna-ho a intentar.")
            continue
        if taulell[fila][columna] != 0:
            print("Posició ocupada, torna-ho a intentar.")
            continue
        taulell = actualitza_taulell(taulell, fila, columna, jugador_actual)
        comptador += 1
        clear_output(wait=True)
        mostra_taulell(taulell, diccionari_jugadors)
        condicio_victoria = comprovar_victoria(taulell, jugador_actual)
        if condicio_victoria:
            if jugador_actual == 1:
                print("Jugador 1 ha guanyat!")
            else:
                print("Jugador 2 ha guanyat!")
            return
        jugador_actual = canvi_jugador(jugador_actual)
    print("La partida ha acabat en empat!")
    return

#-------------------------------------------main-------------------------------------------
taulell = []
diccionari_jugadors = {
    0:".",
    1:"X", 
    -1:"O"
}
jugador_actual = 1
N = int(input("De quantes files i columnes vols el taulell? "))
for i in range(N):
    taulell.append([0]*N)
jugar_partida()