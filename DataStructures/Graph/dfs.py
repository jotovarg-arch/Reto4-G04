from DataStructures.Graph import digraph as G
from DataStructures.Map import map_linear_probing as mp
from DataStructures.List import array_list as al


def dfs(my_graph, source):
    visited_map = mp.new_map(
        num_elements=G.order(my_graph), load_factor=0.5
    )
    if G.contains_vertex(my_graph, source):
        mp.put(visited_map, source, {"marked": True, "edge_from": None})
        dfs_vertex(my_graph, source, visited_map)
    return visited_map


def dfs_vertex(my_graph, vertex, visited_map):
    adj_list = G.adjacents(my_graph, vertex)
    for i in range(al.size(adj_list)):
        adj = al.get_element(adj_list, i)
        if not mp.contains(visited_map, adj):
            mp.put(visited_map, adj, {"marked": True, "edge_from": vertex})
            dfs_vertex(my_graph, adj, visited_map)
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