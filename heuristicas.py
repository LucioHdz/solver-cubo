
from cubo import cubo_resuelto

def heuristica_piezas_mal_colocadas(estado):
    objetivo = cubo_resuelto()
    mal_colocadas = sum(1 for i in range(54) if estado[i] != objetivo[i] )
    return mal_colocadas // 8

def heuristica_esquinas(estado):
    objetivo = cubo_resuelto()
    ESQUINAS =[
        (2,9,20),
        (0,18,38),
        (8,11,47),
        (6,36,45),

        (29,15,26),
        (27,24,44),
        (35,17,53),
        (33,42,51)
    ]
    mal_colocadas = 0
    for esquina in ESQUINAS:
        if any(estado[i] != objetivo[i] for i in esquina ):
            mal_colocadas += 1
    return mal_colocadas // 2


def heuristica_combinada(estado):
    return max(
        heuristica_piezas_mal_colocadas(estado),
        heuristica_esquinas(estado)
    )