
#colores de las caras
BLANCO = 0      # U (Up)
ROJO = 1        # R (Right)
VERDE = 2       # F (Front)
AMARILLO = 3    # D (Down)
NARANJA = 4     # L (left)
AZUL = 5        # B (Back)

NOMBRES_COLORES ={0:'B',1:'R',2:'V',3:'A',4:'N',5:'Z'}

# Permutaciones de movimientos básicos
PERM_U = [
    (0,6),(1,3),(2,0),(3,7),(5,1),(6,8),(7,5),(8,2),
    (9,18),(10,19),(11,20),
    (18,36),(19,37),(20,38),
    (36,45),(37,46),(38,47),
    (45,9),(46,10),(47,11)
]
PERM_D = [
    (27,33),(28,30),(29,27),(30,34),(32,28),(33,35),(34,32),(35,29),
    (24,15),(25,16),(26,17),
    (15,51),(16,52),(17,53),
    (51,42),(52,43),(53,44),
    (42,24),(43,25),(44,26)
]
PERM_R = [
    (9,15),(10,12),(11,9),(12,16),(14,10),(15,17),(16,14),(17,11),
    (2,20),(5,23),(8,26),
    (20,29),(23,32),(26,35),
    (29,47),(32,46),(35,45),
    (47,2),(46,5),(45,8)
]
PERM_L = [
    (36,42),(37,39),(38,36),(39,43),(41,37),(42,44),(43,41),(44,38),
    (0,53),(3,50),(6,47),
    (53,35),(50,32),(47,29),
    (35,18),(32,21),(29,24),
    (18,0),(21,3),(24,6)
]
PERM_F = [
    (18,24),(19,21),(20,18),(21,25),(23,19),(24,26),(25,23),(26,20),
    (6,44),(7,41),(8,38),
    (44,27),(41,30),(38,33),
    (27,9),(30,12),(33,15),
    (9,6),(12,7),(15,8)
]
PERM_B = [
    (45,51),(46,48),(47,45),(48,52),(50,46),(51,53),(52,50),(53,47),
    (2,9),(1,12),(0,15),
    (9,33),(12,34),(15,35),
    (33,44),(34,41),(35,38),
    (44,2),(41,1),(38,0)
]

def invertir_permutacion(permutacion):
    return [(origen,destino) for destino,origen in permutacion]

MOVIMIENTOS = {
    'U': PERM_U, "U'":invertir_permutacion(PERM_U),
    'D': PERM_D,"D'":invertir_permutacion(PERM_D),
    'R': PERM_R,"R'":invertir_permutacion(PERM_R),
    'L': PERM_L,"L'":invertir_permutacion(PERM_L),
    'F': PERM_F,"F'":invertir_permutacion(PERM_F),
    'B': PERM_B,"B'":invertir_permutacion(PERM_B),
}

OPUESTOS = {
    'U':"U'","U'":'U',
    "D":"D'","D'":'D',
    "R":"R'","R'":'R',
    "L":"L'","L'":'L',
    "F":"F'","F'":'F',
    "B":"B'","B'":'B',
}


def desordenar_cubo(estado,movimientos_lista):
    for mov in movimientos_lista:
        if mov in MOVIMIENTOS:
            estado = aplicar_movimiento(estado,MOVIMIENTOS[mov])
        else:
            raise ValueError(f"movimiento desconocido> {mov}")
    return estado



def verificar_solucion(estado_inicial,movimientos_solucion):
    estado = estado_inicial
    for movimiento in movimientos_solucion:
        estado = aplicar_movimiento(estado,MOVIMIENTOS[movimiento])
    return esta_resulto(estado)


def obtener_sucesores(estado,ultimo_movimiento=None):
    sucesores = []
    for nombre,perm in MOVIMIENTOS.items():
        if ultimo_movimiento and nombre == OPUESTOS.get(ultimo_movimiento):
            continue
        nuevo = aplicar_movimiento(estado,perm)
        sucesores.append((nombre,nuevo))
    return sucesores




def aplicar_movimiento(estado,permutacion):
    nuevo = list(estado)
    for destino,origen in permutacion:
        nuevo[destino] = estado[origen]
    return tuple(nuevo)


def imprimir_cubo(estado):
    c = [NOMBRES_COLORES[x] for x in estado]
    print(f"         {c[0]}{c[1]}{c[2]}")
    print(f"         {c[3]}{c[4]}{c[5]}")
    print(f"         {c[6]}{c[7]}{c[8]}")
    print(f"{c[36]}{c[37]}{c[38]} {c[18]}{c[19]}{c[20]} {c[9]}{c[10]}{c[11]} {c[45]}{c[46]}{c[47]}")
    print(f"{c[39]}{c[40]}{c[41]} {c[21]}{c[22]}{c[23]} {c[12]}{c[13]}{c[14]} {c[48]}{c[49]}{c[50]}")
    print(f"{c[42]}{c[43]}{c[44]} {c[24]}{c[25]}{c[26]} {c[15]}{c[16]}{c[17]} {c[51]}{c[52]}{c[53]}")
    print(f"         {c[27]}{c[28]}{c[29]}")
    print(f"         {c[30]}{c[31]}{c[32]}")
    print(f"         {c[33]}{c[34]}{c[35]}")

def esta_resulto(estado):
    return estado == cubo_resuelto()


def cubo_resuelto():
    estado = []
    for color in range(6):
        estado.extend([color] * 9)
    return tuple(estado)
    