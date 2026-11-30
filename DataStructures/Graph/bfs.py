from DataStructures.Graph import digraph as G
from DataStructures.Map import map_linear_probing as mp
from DataStructures.List import array_list as al
from DataStructures.Queue import queue as q


def bfs(my_graph, source):
    visited_map = mp.new_map(
        num_elements=G.order(my_graph), load_factor=0.5
    )
    if G.contains_vertex(my_graph, source):
        mp.put(visited_map, source, {"marked": True, "edge_from": None})
        bfs_vertex(my_graph, source, visited_map)
    return visited_map

def bfs_vertex(my_graph, vertex, visited_map):
    cola = q.new_queue()
    q.enqueue(cola, vertex)
    while not q.is_empty(cola):
        actual = q.dequeue(cola)
        adjacente = G.adjacents(my_graph, actual)
        for i in range(al.size(adjacente)):
            adj = al.get_element(adjacente, i)
            if not mp.contains(visited_map, adj):
                mp.put(visited_map, adj, {"marked": True, "edge_from": actual})
                q.enqueue(cola, adj)
    return visited_map

def has_path_to(key_v, visited_map):
    info = mp.get(visited_map, key_v)
    return info is not None and info["marked"]


def path_to(key_v, visited_map):
    if not has_path_to(key_v, visited_map):
        return None
    path = al.new_list()
    actual = key_v
    while actual is not None:
        al.add_last(path, actual)
        info = mp.get(visited_map, actual)
        actual = info["edge_from"]
    return path

