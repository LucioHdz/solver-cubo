import math
from cubo import esta_resulto, obtener_sucesores
from heuristicas import heuristica_combinada


def buscar(camino, movimientos_realizados, g, umbral,ultimo_mov):
    estado_actual = camino[-1]
    h = heuristica_combinada(estado_actual)

    f = g+h

    if f > umbral:
        return f
    if esta_resulto(estado_actual):
        return "ENCONTRADO"
    minimo_siguiente = math.inf
    for nom_mov,nuevo_estado in obtener_sucesores(estado_actual,ultimo_mov):
        if nuevo_estado in camino:
            continue
        camino.append(nuevo_estado)
        movimientos_realizados.append(nom_mov)
        resultado = buscar(camino,movimientos_realizados,g+1,umbral,nom_mov)
        if resultado == "ENCONTRADO":
            return resultado
        if  isinstance(resultado,(int,float)) and resultado < minimo_siguiente:
             minimo_siguiente = resultado
        camino.pop()
        movimientos_realizados.pop()
    return minimo_siguiente


def resolver_ida_star(estado_inicial, max_iteraciones=30):
    if esta_resulto(estado_inicial):
        print("El cubo ya esta resuleto")
        return []
    umbral = heuristica_combinada(estado_inicial)
    camino = [estado_inicial]
    movimientos = []

    for iteracion in range(max_iteraciones):
        print(f"Iteracion {iteracion+1} | Umbral: {umbral}")
        resultado = buscar(camino, movimientos,0,umbral,None)
        if resultado == "ENCONTRADO":
            print(f"Solucion encontrada en {len(movimientos)} movimientos...")
            return movimientos
        if resultado == math.inf:
            print("No existe solucion.")
            return None
        umbral = resultado
    print("Se alcanzo el limite de iteraciones")
    return None