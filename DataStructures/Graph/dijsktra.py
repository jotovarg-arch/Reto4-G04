import math
from DataStructures.Map import map_linear_probing as mp
from DataStructures.Stack import stack as st
from DataStructures.Priority_queue import priority_queue as pq
from DataStructures.Priority_queue import pq_entry as pqe
from DataStructures.Graph import edge as E
from DataStructures.Graph import digraph as G
from DataStructures.Graph import dijsktra_structure as ds

def dijkstra(my_graph, source):
    aux_structure = ds.new_dijsktra_structure(source, G.order(my_graph))
    if G.contains_vertex(my_graph, source):
        visited_map = aux_structure["visited"]
        heap = aux_structure["pq"]
        mp.put(visited_map, source, {"marked": False, "edge_from": None, "dist_to": 0.0})
        pq.insert(heap, 0.0, source)
        while not pq.is_empty(heap):
            vertice = pqe.get_value(pq.remove(heap))
            info_v = mp.get(visited_map, vertice)
            info_v["marked"] = True
            arcos = G.edges_vertex(my_graph, vertice)
            for arco in arcos["elements"]:
                destino = E.to(arco)
                nueva_dist = info_v["dist_to"] + E.weight(arco)
                visto = mp.get(visited_map, destino)
                if visto is None or (not visto["marked"] and nueva_dist < visto["dist_to"]):
                    mp.put(visited_map, destino, {"marked": False, "edge_from": vertice, "dist_to": nueva_dist})
                    if pq.contains(heap, destino):
                        pq.improve_priority(heap, nueva_dist, destino)
                    else:
                        pq.insert(heap, nueva_dist, destino)
    return aux_structure

def dist_to(key_v, aux_structure):
    visto = mp.get(aux_structure["visited"], key_v)
    if visto is not None:
        return visto["dist_to"]
    return math.inf

def has_path_to(key_v, aux_structure):
    visto = mp.get(aux_structure["visited"], key_v)
    if visto is not None and visto["marked"]:
        return True
    return False

def path_to(key_v, aux_structure):
    if has_path_to(key_v, aux_structure):
        visited_map = aux_structure["visited"]
        ruta = st.new_stack()
        st.push(ruta, key_v)
        edge_from = mp.get(visited_map, key_v)["edge_from"]
        while edge_from is not None:
            st.push(ruta, edge_from)
            edge_from = mp.get(visited_map, edge_from)["edge_from"]
        return ruta
    return None