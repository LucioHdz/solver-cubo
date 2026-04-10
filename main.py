from cubo import cubo_resuelto, imprimir_cubo, desordenar_cubo,verificar_solucion
from ida_star import resolver_ida_star

def ejecutar_caso(nombre,estado_inicial,secuencia_desorden):
    print(f"\n[{nombre}] Movimientos aplicados: {' -> '.join(secuencia_desorden)}")
    estado = desordenar_cubo(estado_inicial,secuencia_desorden)
    imprimir_cubo(estado)
    solucion = resolver_ida_star(estado)
    if solucion is not None:
        print(f"Solucion: {' -> '.join(solucion)}")
        verificacion = verificar_solucion(estado,solucion)
        print(f"Verificacion: {'Correcta' if verificacion else 'Incorrecta'}")


if __name__ == '__main__':
    ejecutar_caso("Caso 1",cubo_resuelto(),["U"])
    ejecutar_caso("Caso 2",cubo_resuelto(),["U","R","F'"])
    ejecutar_caso("Caso 3",cubo_resuelto(),["U","U","U"])
    ejecutar_caso("CASO 4", cubo_resuelto(), ["D", "D", "F", "R", "U","L'","F'","F'"])