def new_list():
    return {
        "size": 0,
        "first": None,
        "last": None
    }


def new_node(element):
    return {
        "info": element,
        "next": None
    }


def is_empty(my_list):
    return my_list["size"] == 0


def size(my_list):
    return my_list["size"]


def add_first(my_list, element):
    if is_empty(my_list):
        my_list["first"] = new_node(element)
        my_list["last"] = my_list["first"]
    else:
        node = new_node(element)
        node["next"] = my_list["first"]
        my_list["first"] = node
    my_list["size"] += 1
    return my_list


def add_last(my_list, element):
    if is_empty(my_list):
        my_list["first"] = new_node(element)
        my_list["last"] = my_list["first"]
    else:
        node = new_node(element)
        my_list["last"]["next"] = node
        my_list["last"] = node
    my_list["size"] += 1
    return my_list


def first_element(my_list):
    if is_empty(my_list):
        raise Exception('IndexError: list index out of range')
    else:
        return my_list["first"]["info"]


def last_element(my_list):
    if is_empty(my_list):
        raise Exception('IndexError: list index out of range')
    else:
        return my_list["last"]["info"]


def get_element(my_list, pos):
    if pos < 0 or pos >= size(my_list):
        raise Exception('IndexError: list index out of range')
    else:
        nodo_actual = my_list["first"]
        for i in range(0, pos):
            nodo_actual = nodo_actual["next"]
    return nodo_actual["info"]


def delete_element(my_list, pos):
    if pos < 0 or pos >= size(my_list):
        raise Exception('IndexError: list index out of range')
    if pos == 0:
        my_list["first"] = my_list["first"]["next"]
        if my_list["size"] == 1:
            my_list["last"] = None
    else:
        nodo_actual = my_list["first"]
        for i in range(0, pos - 1):
            nodo_actual = nodo_actual["next"]
        if pos == my_list["size"] - 1:
            my_list["last"] = nodo_actual
        nodo_actual["next"] = nodo_actual["next"]["next"]
    my_list["size"] -= 1
    return my_list


def remove_first(my_list):
    if is_empty(my_list):
        raise Exception('IndexError: list index out of range')
    removed_element = my_list["first"]["info"]
    if my_list["size"] == 1:
        my_list["first"] = None
        my_list["last"] = None
    else:
        my_list["first"] = my_list["first"]["next"]
    my_list["size"] -= 1
    return removed_element


def remove_last(my_list):
    if is_empty(my_list):
        raise Exception('IndexError: list index out of range')
    removed_element = my_list["last"]["info"]
    if my_list["size"] == 1:
        my_list["first"] = None
        my_list["last"] = None
    else:
        nodo_actual = my_list["first"]
        for i in range(0, my_list["size"] - 2):
            nodo_actual = nodo_actual["next"]
        nodo_actual["next"] = None
        my_list["last"] = nodo_actual
    my_list["size"] -= 1
    return removed_element


def insert_element(my_list, element, pos):
    if pos < 0 or pos > size(my_list):
        raise Exception('IndexError: list index out of range')
    if pos == 0:
        return add_first(my_list, element)
    if pos == size(my_list):
        return add_last(my_list, element)
    nuevo_nodo = new_node(element)
    nodo_actual = my_list["first"]
    for i in range(0, pos - 1):
        nodo_actual = nodo_actual["next"]
    nuevo_nodo["next"] = nodo_actual["next"]
    nodo_actual["next"] = nuevo_nodo

    my_list["size"] += 1
    return my_list


def default_function(element_1, element_2):
    if element_1 > element_2:
        return 1
    elif element_1 < element_2:
        return -1
    return 0


def is_present(my_list, element, cmp_function):
    if is_empty(my_list):
        return -1
    else:
        nodo_actual = my_list["first"]
        for i in range(0, size(my_list)):
            if cmp_function(nodo_actual["info"], element) == 0:
                return i
            nodo_actual = nodo_actual["next"]
        return -1


def change_info(my_list, pos, new_info):
    if pos < 0 or pos >= size(my_list):
        raise Exception('IndexError: list index out of range')
    nodo_actual = my_list["first"]
    for i in range(0, pos):
        nodo_actual = nodo_actual["next"]
    nodo_actual["info"] = new_info
    return my_list


def exchange(my_list, pos_1, pos_2):
    if (pos_1 < 0 or pos_1 >= size(my_list)) or (pos_2 < 0 or pos_2 >= size(my_list)):
        raise Exception('IndexError: list index out of range')
    if pos_1 == pos_2:
        return my_list

    nodo_1, nodo_2 = my_list["first"], my_list["first"]
    for i in range(0, pos_1):
        nodo_1 = nodo_1["next"]
    for i in range(0, pos_2):
        nodo_2 = nodo_2["next"]
    temp_info = nodo_1["info"]
    nodo_1["info"] = nodo_2["info"]
    nodo_2["info"] = temp_info
    return my_list


def sub_list(my_list, pos, num_elements):
    if pos < 0 or pos >= size(my_list):
        raise Exception('IndexError: list index out of range')
    sub_lista = new_list()
    nodo = my_list["first"]
    for i in range(0, pos):
        nodo = nodo["next"]
    for i in range(0, num_elements):
        if nodo is None:
            break
        add_last(sub_lista, nodo["info"])
        nodo = nodo["next"]
    return sub_lista


def adjacents(my_list, element):
    posible_posicion = is_present(my_list, element, default_function)
    if posible_posicion == -1:
        return None
    if posible_posicion == size(my_list) - 1:
        return []
    else:
        return [get_element(my_list, posible_posicion + 1)]


def to_py_list(my_list):
    py_list = []
    nodo_actual = my_list["first"]
    while nodo_actual is not None:
        py_list.append(nodo_actual["info"])
        nodo_actual = nodo_actual["next"]
    return py_list



def default_sort_criteria(element_1, element_2):
    """Criterio de ordenamiento por defecto (ascendente)."""
    return element_1 < element_2


# 1. SELECTION SORT

def selection_sort(my_list, sort_crit=default_sort_criteria):
    if my_list["size"] <= 1:
        return my_list

    current = my_list["first"]
    while current is not None:
        min_node = current
        runner = current["next"]
        while runner is not None:
            if sort_crit(runner["info"], min_node["info"]):
                min_node = runner
            runner = runner["next"]
        if min_node != current:
            current["info"], min_node["info"] = min_node["info"], current["info"]
        current = current["next"]
    return my_list


# 2. INSERTION SORT

def insertion_sort(my_list, sort_crit=default_sort_criteria):
    if my_list["size"] <= 1:
        return my_list

    sorted_head = None
    current = my_list["first"]

    while current is not None:
        next_node = current["next"]
        if sorted_head is None or sort_crit(current["info"], sorted_head["info"]):
            current["next"] = sorted_head
            sorted_head = current
        else:
            search = sorted_head
            while search["next"] is not None and not sort_crit(current["info"], search["next"]["info"]):
                search = search["next"]
            current["next"] = search["next"]
            search["next"] = current
        current = next_node

    my_list["first"] = sorted_head
    tail = sorted_head
    while tail is not None and tail["next"] is not None:
        tail = tail["next"]
    my_list["last"] = tail

    return my_list


# 3. SHELL SORT

def shell_sort(my_list, sort_crit=default_sort_criteria):
    nodos = []
    actual = my_list["first"]
    while actual is not None:
        nodos.append(actual)
        actual = actual["next"]

    n = len(nodos)
    gap = n // 2
    while gap > 0:
        for i in range(gap, n):
            info = nodos[i]["info"]
            j = i
            while j >= gap and sort_crit(info, nodos[j - gap]["info"]):
                nodos[j]["info"] = nodos[j - gap]["info"]
                j -= gap
            nodos[j]["info"] = info
        gap //= 2
    return my_list


# 4. MERGE SORT

def get_middle(head):
    if head is None:
        return head
    slow = head
    fast = head["next"]
    while fast is not None and fast["next"] is not None:
        slow = slow["next"]
        fast = fast["next"]["next"]
    return slow


def merge(left, right, sort_crit):
    aux = {"info": None, "next": None}
    actual = aux
    while left is not None and right is not None:
        if sort_crit(left["info"], right["info"]):
            actual["next"] = left
            left = left["next"]
        else:
            actual["next"] = right
            right = right["next"]
        actual = actual["next"]

    if left is not None:
        actual["next"] = left
    if right is not None:
        actual["next"] = right
    return aux["next"]


def merge_sort_nodes(head, sort_crit):
    if head is None or head["next"] is None:
        return head
    mid = get_middle(head)
    siguiente_mid = mid["next"]
    mid["next"] = None

    izquierda = merge_sort_nodes(head, sort_crit)
    derecha = merge_sort_nodes(siguiente_mid, sort_crit)
    return merge(izquierda, derecha, sort_crit)


def merge_sort(my_list, sort_crit=default_sort_criteria):
    if is_empty(my_list):
        return my_list

    my_list["first"] = merge_sort_nodes(my_list["first"], sort_crit)
    
    actual = my_list["first"]
    while actual is not None and actual["next"] is not None:
        actual = actual["next"]
    my_list["last"] = actual

    return my_list

# 5. QUICK SORT

def reordenamiento_nodos(sort_crit, nodo_inicio, nodo_fin):
    pivote_val = nodo_fin["info"]
    i_nodo = nodo_inicio
    actual = nodo_inicio

    while actual is not None and actual != nodo_fin:
        if sort_crit(actual["info"], pivote_val):
            i_nodo["info"], actual["info"] = actual["info"], i_nodo["info"]
            i_nodo = i_nodo["next"]
        actual = actual["next"]

    i_nodo["info"], nodo_fin["info"] = nodo_fin["info"], i_nodo["info"]
    return i_nodo


def quick_sort_nodos_rec(sort_crit, nodo_inicio, nodo_fin):
    if (nodo_inicio is None or nodo_fin is None or 
        nodo_inicio == nodo_fin or nodo_inicio == nodo_fin["next"]):
        return

    nodo_pivote = reordenamiento_nodos(sort_crit, nodo_inicio, nodo_fin)

    if nodo_inicio != nodo_pivote:
        temp = nodo_inicio
        while temp is not None and temp["next"] != nodo_pivote:
            temp = temp["next"]
        quick_sort_nodos_rec(sort_crit, nodo_inicio, temp)

    if nodo_pivote != nodo_fin:
        quick_sort_nodos_rec(sort_crit, nodo_pivote["next"], nodo_fin)


def quick_sort(my_list, sort_crit=default_sort_criteria):
    if not is_empty(my_list):
        quick_sort_nodos_rec(sort_crit, my_list["first"], my_list["last"])
    return my_list