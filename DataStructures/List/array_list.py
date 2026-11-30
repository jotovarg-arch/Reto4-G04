def new_list():
    return {
        "size": 0,
        "elements": []
    }

def is_empty(my_list):
  if my_list["size"]==0:
    return True
  else:
    return False

""" def is_empty(my_list):
  return my_list["size"]==0: """

def size(my_list):
  return my_list["size"]


def add_first(my_list, element):
  my_list["elements"]+=[None]
  for i in range (my_list["size"],0,-1):
    my_list["elements"][i]=my_list["elements"][i-1]

  my_list["elements"][0]=element
  my_list["size"]+=1
  return my_list

def add_last(my_list, element):
  my_list["elements"]+=[None]
  my_list["elements"][my_list["size"]]=element
  my_list["size"]+=1

  return my_list

def first_element(my_list):
  if my_list["size"]==0:
    raise IndexError("list index out of range")
  else:
    return my_list["elements"][0]

def last_element(my_list):
  if my_list["size"]==0:
    raise IndexError("list index out of range")
  else:
    return my_list["elements"][my_list["size"]-1]

def get_element(my_list, pos):
  if 0 <= pos < my_list["size"]:
    return my_list["elements"][pos]
  else:
    raise IndexError("list index out of range")

def delete_element(my_list,pos):
  if 0 <= pos < my_list["size"]:
    for i in range(pos, my_list["size"]-1):
      my_list["elements"][i]=my_list["elements"][i+1]
    my_list["elements"].pop()
  else:
    raise IndexError("list index out of range")
  my_list["size"] -= 1
  return my_list

def remove_first(my_list):
  if my_list["size"]==0:
    raise IndexError("list index out of range")
  else:
    remove_element = my_list["elements"][0]
    for i in range (0, my_list["size"]-1):
      my_list["elements"][i]=my_list["elements"][i+1]
    my_list["elements"].pop()
  my_list["size"] -= 1
  return remove_element

def remove_last(my_list):
  if my_list["size"]==0:
    raise IndexError("list index out of range")
  remove_element = my_list["elements"][my_list["size"]-1]
  my_list["elements"].pop()
  #del my_list["elements"][my_list["size"] - 1]
  my_list["size"] -= 1
  return remove_element

def insert_element(my_list, element, pos):
  if not (0 <= pos <= my_list["size"]):
        raise IndexError("list index out of range")
  my_list["elements"] += [None]
  for i in range (my_list["size"],pos,-1):
    my_list["elements"][i]=my_list["elements"][i-1]
  my_list["elements"][pos]=element
  my_list["size"] += 1
  return my_list

def default_function(element_1, element_2):
   if element_1 > element_2:
      return 1
   elif element_1 < element_2:
      return -1
   return 0

def is_present(my_list, element, cmp_function):
  for i in range(0,my_list["size"]):
    if cmp_function(my_list["elements"][i],element)==0:
     return i
  return -1

def change_info(my_list, pos, new_info):
  if not (0 <= pos < my_list["size"]):
        raise IndexError("list index out of range")
  my_list["elements"][pos]=new_info
  return my_list

def exchange(my_list, pos_1, pos_2):
  if (0 <= pos_1 < my_list["size"] and 0 <= pos_2 < my_list["size"]):
    a = my_list["elements"][pos_1]
    my_list["elements"][pos_1] = my_list["elements"][pos_2]
    my_list["elements"][pos_2] = a
    return my_list
  else:
    raise IndexError("list index out of range")

def sub_list(my_list, pos_i, num_elements):
   if not (0 <= pos_i < my_list["size"]):
        raise IndexError("list index out of range")
   sub_lista = {
       "size": 0,
        "elements": []
       }
   for i in range (0, num_elements):
    sub_lista["elements"]+=[my_list["elements"][pos_i+i]]
    #o usar sub_lista["elements"].append(my_list[elements][pos_i+i])
   sub_lista["size"]=num_elements
   return sub_lista

def adjacents(my_list, element):
  pos = is_present(my_list, element, default_function)
  if pos == -1:
    return None
  elif pos == 0:
    if my_list["size"]==1:
      return []
    else:
      return [my_list["elements"][1]]
  elif pos == my_list["size"]-1:
    return [my_list["elements"][pos - 1]]
  else:
    return [my_list["elements"][pos-1],my_list["elements"][pos+1]]

def to_py_list(my_list):
  return my_list["elements"]


def default_sort_criteria(element_1, element_2):
    """Criterio de ordenamiento por defecto (ascendente)."""
    return element_1 < element_2

# 1. SELECTION SORT


def selection_sort(my_list, sort_crit=default_sort_criteria):
    sz = size(my_list)
    for i in range(sz):
        minimo = i
        for j in range(i + 1, sz):
            if sort_crit(get_element(my_list, j), get_element(my_list, minimo)):
                minimo = j
        if minimo != i:
            exchange(my_list, i, minimo)
    return my_list

# 2. INSERTION SORT

def insertion_sort(my_list, sort_crit=default_sort_criteria):
    tamano = size(my_list)
    for i in range(1, tamano):
        key = get_element(my_list, i)
        j = i - 1
        while j >= 0 and sort_crit(key, get_element(my_list, j)):
            change_info(my_list, j + 1, get_element(my_list, j))
            j -= 1
        change_info(my_list, j + 1, key)
    return my_list

# 3. SHELL SORT

def insertion_sort_h(my_list, sort_crit, salto):
    tamano = size(my_list)
    for i in range(salto, tamano):
        temporal = get_element(my_list, i)
        j = i
        while j >= salto and sort_crit(temporal, get_element(my_list, j - salto)):
            change_info(my_list, j, get_element(my_list, j - salto))
            j -= salto
        change_info(my_list, j, temporal)


def shell_sort(my_list, sort_crit=default_sort_criteria):
    tamano = size(my_list)
    if tamano <= 1:
        return my_list

    salto = tamano // 2
    while salto > 0:
        insertion_sort_h(my_list, sort_crit, salto)
        salto //= 2

    return my_list


# 4. MERGE SORT

def merge(my_list, aux_list, sort_criteria, low, mid, high):
    k = low
    while k <= high:
        aux_list[k] = get_element(my_list, k)
        k += 1

    i = low
    j = mid + 1
    k = low

    while i <= mid and j <= high:
        if sort_criteria(aux_list[i], aux_list[j]):
            change_info(my_list, k, aux_list[i])
            i += 1
        else:
            change_info(my_list, k, aux_list[j])
            j += 1
        k += 1

    while i <= mid:
        change_info(my_list, k, aux_list[i])
        i += 1
        k += 1

    while j <= high:
        change_info(my_list, k, aux_list[j])
        j += 1
        k += 1


def merge_sort_recursive(my_list, aux_list, sort_criteria, low, high):
    if low >= high:
        return
    mid = (low + high) // 2
    merge_sort_recursive(my_list, aux_list, sort_criteria, low, mid)
    merge_sort_recursive(my_list, aux_list, sort_criteria, mid + 1, high)
    merge(my_list, aux_list, sort_criteria, low, mid, high)


def merge_sort(my_list, sort_criteria=default_sort_criteria):
    tamano = size(my_list)
    if tamano <= 1:
        return my_list

    aux_list = [None] * tamano
    merge_sort_recursive(my_list, aux_list, sort_criteria, 0, tamano - 1)
    return my_list


# 5. QUICK SORT

def reordenamiento(sort_crit, my_list, low, high):
    pivote = get_element(my_list, high)
    minor = low
    for i in range(low, high):
        if sort_crit(get_element(my_list, i), pivote):
            exchange(my_list, minor, i)
            minor += 1
    exchange(my_list, minor, high)
    return minor


def quick_sort_recursive(sort_crit, my_list, low, high):
    if low >= high:
        return my_list
    pos = reordenamiento(sort_crit, my_list, low, high)
    quick_sort_recursive(sort_crit, my_list, low, pos - 1)
    quick_sort_recursive(sort_crit, my_list, pos + 1, high)
    return my_list


def quick_sort(my_list, sort_crit=default_sort_criteria):
    tamano = size(my_list)
    if tamano <= 1:
        return my_list

    quick_sort_recursive(sort_crit, my_list, 0, tamano - 1)
    return my_list