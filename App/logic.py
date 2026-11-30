import time
import csv
import os
import time
from DataStructures.Graph import digraph as dg
from DataStructures.List import array_list as lt
from DataStructures.Map import map_linear_probing as mp

csv.field_size_limit(2147483647)

def new_logic():
    """
    Crea el catalogo para almacenar las estructuras de datos
    """
    catalogo = mp.new_map(num_elements=4, load_factor=0.5)
    mp.put(catalogo, "grafo_dirigido", None)
    mp.put(catalogo, "grafo_no_dirigido", None)
    return catalogo


def obtener_extremos_lista(lista_ordenada, N):
    """
    Retorna un array_list con los primeros 'N' y los ultimos 'N'
    elementos de una lista ordenada. Si el total es menor o igual a 2*N,
    retorna todos los elementos.
    """
    extremos = lt.new_list()
    total = lt.size(lista_ordenada)

    if total <= N * 2:
        for i in range(total):
            lt.add_last(extremos, lt.get_element(lista_ordenada, i))
    else:
        for i in range(N):
            lt.add_last(extremos, lt.get_element(lista_ordenada, i))
        for i in range(total - N, total):
            lt.add_last(extremos, lt.get_element(lista_ordenada, i))

    return extremos


# Funciones para la carga de datos

def load_data(catalogo, sufijo_archivo):
    """
    Carga los datos de los archivos nodes-<sufijo>.csv y edges-<sufijo>.csv
    en una unica lectura por archivo y construye los grafos dirigido y no dirigido.
    """
    tiempo_inicio = get_time()

    ruta_nodos = os.path.join("Data", "nodes-" + sufijo_archivo + ".csv")
    ruta_arcos = os.path.join("Data", "edges-" + sufijo_archivo + ".csv")
    lista_nodos = lt.new_list()
    total_semaforos = 0

    # 1. Lectura unica de nodos
    with open(ruta_nodos, mode="r", encoding="utf-8") as archivo_nodos:
        lector_nodos = csv.DictReader(archivo_nodos)
        for fila in lector_nodos:
            id_nodo = int(fila["node_id"])
            latitud = float(fila["latitude"])
            longitud = float(fila["longitude"])
            tiene_semaforo = fila["traffic_signal"].strip().lower() == "true"

            if tiene_semaforo:
                total_semaforos += 1

            info_nodo = lt.new_list()
            lt.add_last(info_nodo, id_nodo)         # pos 0: node_id
            lt.add_last(info_nodo, latitud)         # pos 1: latitude
            lt.add_last(info_nodo, longitud)        # pos 2: longitude
            lt.add_last(info_nodo, tiene_semaforo)  # pos 3: traffic_signal

            lt.add_last(lista_nodos, info_nodo)

    cantidad_nodos = lt.size(lista_nodos)
    grafo_dirigido = dg.new_graph(cantidad_nodos)
    grafo_no_dirigido = dg.new_graph(cantidad_nodos)

    for i in range(cantidad_nodos):
        valor = lt.get_element(lista_nodos, i)
        id_nodo = lt.get_element(valor, 0)
        dg.insert_vertex(grafo_dirigido, id_nodo, valor)
        dg.insert_vertex(grafo_no_dirigido, id_nodo, valor)

    # 2. Lectura unica de arcos
    lista_arcos = lt.new_list()
    total_un_sentido = 0
    id_arco_mayor_tiempo = -1
    mayor_tiempo = -1.0
    id_arco_mayor_distancia = -1
    mayor_distancia = -1.0

    with open(ruta_arcos, mode="r", encoding="utf-8") as archivo_arcos:
        lector_arcos = csv.DictReader(archivo_arcos)
        for fila in lector_arcos:
            id_arco = int(fila["edge_id"])
            origen = int(fila["source"])
            destino = int(fila["target"])
            distancia = float(fila["distance_m"])
            velocidad = float(fila["speed_kph"])
            tiempo_viaje = float(fila["travel_time_s"])
            tipo_via = fila["highway"].strip()
            un_sentido = fila["oneway"].strip().lower() == "true"
            nombre_via = fila["name"].strip()
            if nombre_via == "":
                nombre_via = "Vía sin nombre"

            info_arco = lt.new_list()
            lt.add_last(info_arco, id_arco)       # pos 0: edge_id
            lt.add_last(info_arco, origen)        # pos 1: source
            lt.add_last(info_arco, destino)       # pos 2: target
            lt.add_last(info_arco, distancia)     # pos 3: distance_m
            lt.add_last(info_arco, velocidad)     # pos 4: speed_kph
            lt.add_last(info_arco, tiempo_viaje)  # pos 5: travel_time_s
            lt.add_last(info_arco, tipo_via)      # pos 6: highway
            lt.add_last(info_arco, un_sentido)    # pos 7: oneway
            lt.add_last(info_arco, nombre_via)    # pos 8: name

            lt.add_last(lista_arcos, info_arco)

            # Insercion en grafo dirigido
            dg.add_edge(grafo_dirigido, origen, destino, info_arco)

            # Insercion en grafo no dirigido
            dg.add_edge(grafo_no_dirigido, origen, destino, info_arco)
            if un_sentido:
                total_un_sentido += 1
                dg.add_edge(grafo_no_dirigido, destino, origen, info_arco)

            # Arco con mayor tiempo estimado (desempate: menor edge_id)
            if tiempo_viaje > mayor_tiempo or (
                tiempo_viaje == mayor_tiempo and (id_arco_mayor_tiempo == -1 or id_arco < id_arco_mayor_tiempo)
            ):
                mayor_tiempo = tiempo_viaje
                id_arco_mayor_tiempo = id_arco

            # Arco con mayor distancia (desempate: mayor edge_id)
            if distancia > mayor_distancia or (
                distancia == mayor_distancia and id_arco > id_arco_mayor_distancia
            ):
                mayor_distancia = distancia
                id_arco_mayor_distancia = id_arco

    mp.put(catalogo, "grafo_dirigido", grafo_dirigido)
    mp.put(catalogo, "grafo_no_dirigido", grafo_no_dirigido)

    # 3. Extraccion de primeros 5 y ultimos 5 (ya vienen ordenados desde el CSV)
    nodos_muestra = obtener_extremos_lista(lista_nodos, 5)
    arcos_muestra = obtener_extremos_lista(lista_arcos, 5)

    tiempo_fin = get_time()
    tiempo_carga = delta_time(tiempo_inicio, tiempo_fin)

    reporte = mp.new_map(num_elements=12, load_factor=0.5)
    mp.put(reporte, "tiempo_carga", tiempo_carga)
    mp.put(reporte, "total_nodos", dg.order(grafo_dirigido))
    mp.put(reporte, "total_arcos_dirigido", dg.size(grafo_dirigido))
    mp.put(reporte, "total_arcos_no_dirigido", dg.size(grafo_no_dirigido))
    mp.put(reporte, "id_mayor_tiempo", id_arco_mayor_tiempo)
    mp.put(reporte, "id_mayor_distancia", id_arco_mayor_distancia)
    mp.put(reporte, "total_semaforos", total_semaforos)
    mp.put(reporte, "total_un_sentido", total_un_sentido)
    mp.put(reporte, "nodos_muestra", nodos_muestra)
    mp.put(reporte, "arcos_muestra", arcos_muestra)

    return reporte


def req_1(catalog):
    """
    Retorna el resultado del requerimiento 1
    """
    # TODO: Modificar el requerimiento 1
    pass


def req_2(catalog):
    """
    Retorna el resultado del requerimiento 2
    """
    # TODO: Modificar el requerimiento 2
    pass


def req_3(catalog):
    """
    Retorna el resultado del requerimiento 3
    """
    # TODO: Modificar el requerimiento 3
    pass


def req_4(catalog):
    """
    Retorna el resultado del requerimiento 4
    """
    # TODO: Modificar el requerimiento 4
    pass


def req_5(catalog):
    """
    Retorna el resultado del requerimiento 5
    """
    # TODO: Modificar el requerimiento 5
    pass

def req_6(catalog):
    """
    Retorna el resultado del requerimiento 6
    """
    # TODO: Modificar el requerimiento 6
    pass


# Funciones para medir tiempos de ejecucion

def get_time():
    """
    devuelve el instante tiempo de procesamiento en milisegundos
    """
    return float(time.perf_counter()*1000)


def delta_time(start, end):
    """
    devuelve la diferencia entre tiempos de procesamiento muestreados
    """
    elapsed = float(end - start)
    return elapsed
