import sys
from App import logic
from DataStructures.List import array_list as lt
from DataStructures.Map import map_linear_probing as mp

limite_default = 1000
sys.setrecursionlimit(limite_default * 10)

def new_logic():
    """
        Se crea una instancia del controlador
    """
    return logic.new_logic()

def print_menu():
    print("Bienvenido")
    print("0- Cargar información")
    print("1- Ejecutar Requerimiento 1")
    print("2- Ejecutar Requerimiento 2")
    print("3- Ejecutar Requerimiento 3")
    print("4- Ejecutar Requerimiento 4")
    print("5- Ejecutar Requerimiento 5")
    print("6- Ejecutar Requerimiento 6")
    print("7- Salir")

def load_data(control):
    """
    Carga los datos e imprime el reporte de carga
    """
    sufijo = input("Ingrese el porcentaje del dataset a cargar (05, 25, 50, 75, 100): ").strip()
    print("\nCargando información de los archivos ....\n")
    reporte = logic.load_data(control, sufijo)

    print("=== REPORTE DE CARGA DE DATOS ===")
    print(f"Tiempo de carga: {mp.get(reporte, 'tiempo_carga'):.2f} ms")
    print(f"Total de nodos cargados: {mp.get(reporte, 'total_nodos')}")
    print(f"Total de arcos (Grafo Dirigido): {mp.get(reporte, 'total_arcos_dirigido')}")
    print(f"Total de arcos (Grafo No Dirigido): {mp.get(reporte, 'total_arcos_no_dirigido')}")
    print(f"ID del arco con mayor tiempo estimado: {mp.get(reporte, 'id_mayor_tiempo')}")
    print(f"ID del arco con mayor distancia: {mp.get(reporte, 'id_mayor_distancia')}")
    print(f"Número de nodos con traffic_signal=True: {mp.get(reporte, 'total_semaforos')}")
    print(f"Número de arcos de un solo sentido (oneway=True): {mp.get(reporte, 'total_un_sentido')}")

    nodos_muestra = mp.get(reporte, "nodos_muestra")
    print("\n--- Primeros 5 y últimos 5 nodos (ordenados por node_id) ---")
    for i in range(lt.size(nodos_muestra)):
        nodo = lt.get_element(nodos_muestra, i)
        if i == 5 and lt.size(nodos_muestra) == 10:
            print("...")
        print(
            f"ID: {lt.get_element(nodo, 0)} | "
            f"Latitud: {lt.get_element(nodo, 1)} | "
            f"Longitud: {lt.get_element(nodo, 2)} | "
            f"Semáforo: {lt.get_element(nodo, 3)}"
        )

    arcos_muestra = mp.get(reporte, "arcos_muestra")
    print("\n--- Primeros 5 y últimos 5 arcos (ordenados por edge_id) ---")
    for i in range(lt.size(arcos_muestra)):
        arco = lt.get_element(arcos_muestra, i)
        if i == 5 and lt.size(arcos_muestra) == 10:
            print("...")
        print(
            f"ID: {lt.get_element(arco, 0)} | "
            f"Origen: {lt.get_element(arco, 1)} | "
            f"Destino: {lt.get_element(arco, 2)} | "
            f"Distancia: {lt.get_element(arco, 3)} m | "
            f"Velocidad: {lt.get_element(arco, 4)} km/h | "
            f"Tiempo estimado: {lt.get_element(arco, 5)} s | "
            f"Clasificación: {lt.get_element(arco, 6)}"
        )

    return reporte


def print_data(control, id):
    """
        Función que imprime un dato dado su ID
    """
    #TODO: Realizar la función para imprimir un elemento
    pass

def print_req_1(control):
    """
        Función que imprime la solución del Requerimiento 1 en consola
    """
    # TODO: Imprimir el resultado del requerimiento 1
    pass


def print_req_2(control):
    """
        Función que imprime la solución del Requerimiento 2 en consola
    """
    # TODO: Imprimir el resultado del requerimiento 2
    pass


def print_req_3(control):
    """
        Función que imprime la solución del Requerimiento 3 en consola
    """
    # TODO: Imprimir el resultado del requerimiento 3
    pass


def print_req_4(control):
    """
        Función que imprime la solución del Requerimiento 4 en consola
    """
    # TODO: Imprimir el resultado del requerimiento 4
    pass


def print_req_5(control):
    """
        Función que imprime la solución del Requerimiento 5 en consola
    """
    # TODO: Imprimir el resultado del requerimiento 5
    pass


def print_req_6(control):
    """
        Función que imprime la solución del Requerimiento 6 en consola
    """
    # TODO: Imprimir el resultado del requerimiento 6
    pass

# Se crea la lógica asociado a la vista
control = new_logic()

# main del ejercicio
def main():
    """
    Menu principal
    """
    working = True
    #ciclo del menu
    while working:
        print_menu()
        inputs = input('Seleccione una opción para continuar\n')
        if int(inputs) == 0:
            print("Cargando información de los archivos ....\n")
            data = load_data(control)
        elif int(inputs) == 1:
            print_req_1(control)

        elif int(inputs) == 2:
            print_req_2(control)

        elif int(inputs) == 3:
            print_req_3(control)

        elif int(inputs) == 4:
            print_req_4(control)

        elif int(inputs) == 5:
            print_req_5(control)

        elif int(inputs) == 5:
            print_req_6(control)

        elif int(inputs) == 7:
            working = False
            print("\nGracias por utilizar el programa") 
        else:
            print("Opción errónea, vuelva a elegir.\n")
    sys.exit(0)
