from DataStructures.Map import map_linear_probing as mp
from DataStructures.Graph import vertex as V


def new_graph(order):
    graph = {
        "vertices": mp.new_map(num_elements=order, load_factor=0.5),
        "num_edges": 0
    }
    return graph


def insert_vertex(my_graph, key_u, info_u):
    vertex = V.new_vertex(key_u, info_u)
    mp.put(my_graph["vertices"], key_u, vertex)
    return my_graph


def add_edge(my_graph, key_u, key_v, weight=1.0):
    vertex_u = mp.get(my_graph["vertices"], key_u)
    if vertex_u is None:
        raise Exception("El vertice u no existe")
    if not mp.contains(my_graph["vertices"], key_v):
        raise Exception("El vertice v no existe")

    existed = mp.contains(vertex_u["adjacents"], key_v)
    V.add_adjacent(vertex_u, key_v, weight)
    if not existed:
        my_graph["num_edges"] += 1
    return my_graph


def contains_vertex(my_graph, key_u):
    return mp.contains(my_graph["vertices"], key_u)


def order(my_graph):
    return mp.size(my_graph["vertices"])


def size(my_graph):
    return my_graph["num_edges"]

def degree(my_graph, key_u):
    vertex = mp.get(my_graph["vertices"], key_u)
    if vertex is None:
        raise Exception("El vertice no existe")
    return V.degree(vertex)

def adjacents(my_graph, key_u):
    vertex = mp.get(my_graph["vertices"], key_u)
    if vertex is None:
        raise Exception("El vertice no existe")
    return mp.key_set(vertex["adjacents"])

def vertices(my_graph):
    return mp.key_set(my_graph["vertices"])

def edges_vertex(my_graph, key_u):
    vertex = mp.get(my_graph["vertices"], key_u)
    if vertex is None:
        raise Exception("El vertice no existe")
    return mp.value_set(vertex["adjacents"])

def get_vertex(my_graph, key_u):
    return mp.get(my_graph["vertices"], key_u)

def update_vertex_info(my_graph, key_u, info_u):
    vertex = mp.get(my_graph["vertices"], key_u)
    if vertex is None:
        raise Exception("El vertice no existe")
    V.set_value(vertex, info_u)
    return my_graph

def get_vertex_information(my_graph, key_u):
    vertex = mp.get(my_graph["vertices"], key_u)
    if vertex is None:
        raise Exception("El vertice no existe")
    return V.get_value(vertex)