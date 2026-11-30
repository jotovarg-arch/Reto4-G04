from DataStructures.Priority_queue import priority_queue as pq
from DataStructures.Priority_queue import pq_entry as pqe
from DataStructures.List import array_list as al
def new_heap(is_min_pq=True):
    
    if is_min_pq:
        cmp_function = default_compare_lower_value
    else:
        cmp_function = default_compare_higher_value
    heap={
        'elements':al.new_list(),
        'size': 0,
        'cmp_function': cmp_function
    }
    al.add_last(heap['elements'],None)
    
    return heap

def default_compare_lower_value(father_node, child_node):
    
    if pqe.get_priority(father_node) >= pqe.get_priority(child_node):
        return True
    return False
    
def default_compare_higher_value(father_node, child_node):
    if pqe.get_priority(father_node) <= pqe.get_priority(child_node):
        return True
    return False


def swim(my_heap, pos):
    elements = my_heap["elements"]
    while pos > 1 and priority(my_heap, al.get_element(elements, pos // 2), al.get_element(elements, pos)):
        al.exchange(elements, pos // 2, pos)
        pos = pos // 2
    return my_heap    

def priority(my_heap, parent, child):
    cmp_function = my_heap["cmp_function"]
    return cmp_function(parent, child)

def size(my_heap):
    return my_heap["size"]

def is_empty(my_heap):
    espacio = size(my_heap)
    if espacio == 0:
        return True
    else:
        return False
    
def insert(my_heap, priority, value):
    entry = pqe.new_pq_entry(priority, value)
    al.add_last(my_heap["elements"], entry)
    my_heap["size"] += 1
    swim(my_heap, my_heap["size"])
    return my_heap

def remove(my_heap):
    if is_empty(my_heap):
        return None
    else:
        elements = my_heap["elements"]
        al.exchange(elements,1, my_heap["size"])
        removed_entry = al.remove_last(elements)
        my_heap["size"] -= 1
        if my_heap["size"] > 1:
            sink(my_heap, 1)
        return removed_entry

def sink(my_heap, pos):
    elements = my_heap["elements"]
    cmp_function = my_heap["cmp_function"]
    while 2*pos <= my_heap["size"]:
        left_child = 2*pos
        right_child = 2*pos + 1
        target = left_child
        if right_child <= my_heap["size"] and cmp_function(al.get_element(elements, left_child), al.get_element(elements, right_child)):
            target = right_child
        if not cmp_function(al.get_element(elements, pos), al.get_element(elements, target)):
            break
        al.exchange(elements, pos, target)
        pos = target
    return my_heap

    
def is_present_value(my_heap, value):
    elements = my_heap["elements"]
    for i in range(1, my_heap["size"] + 1):
        elemento = al.get_element(elements, i)
        if pqe.get_value(elemento) == value:
            return i
    return -1
            
def get_first_priority(my_heap):
    if is_empty(my_heap):
        return None
    else:
        elements = my_heap["elements"]
        elemento_mayor_prioridad = al.get_element(elements, 1)
        return pqe.get_value(elemento_mayor_prioridad)
    
def contains(my_heap, value):
    if is_present_value(my_heap, value) != -1:
        return True
    else:
        return False
    
def improve_priority(my_heap, priority, value):
    index = is_present_value(my_heap, value)
    if index != -1:
        entry = al.get_element(my_heap["elements"], index)
        pqe.set_priority(entry, priority)
        swim(my_heap, index)
        return my_heap
    else:
        return my_heap
    