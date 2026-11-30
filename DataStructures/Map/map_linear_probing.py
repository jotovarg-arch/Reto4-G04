
from DataStructures.List import array_list as lt
from DataStructures.Map import map_entry as me
from DataStructures.Map import map_functions as mf
import random

numero = random.randint(1, 10)


def new_map(num_elements, load_factor, prime=109345121):
    capacity = mf.next_prime(num_elements//load_factor)
    scale = random.randint(1, prime-1)
    shift = random.randint(0, prime-1)
    hash_table = {'prime': prime,
                  'capacity': capacity,
                  'scale': scale,
                  'shift': shift,
                  'table': lt.new_list(),
                  'current_factor': 0,
                  'limit_factor': load_factor,
                  'size': 0,
                  'type': 'PROBE_HASH_MAP'}
    for _ in range(capacity):
        entry = me.new_map_entry(None, None)
        lt.add_last(hash_table['table'], entry)
    return hash_table

def default_compare(key, entry):

   if key == me.get_key(entry):
      return 0
   elif key > me.get_key(entry):
      return 1
   return -1

def is_available(table, pos):

   entry = lt.get_element(table, pos)
   if me.get_key(entry) is None or me.get_key(entry) == "__EMPTY__":
      return True
   return False

def find_slot(my_map, key, hash_value):
   first_avail = None
   found = False
   ocupied = False
   while not found:
      if is_available(my_map["table"], hash_value):
            if first_avail is None:
               first_avail = hash_value
            entry = lt.get_element(my_map["table"], hash_value)
            if me.get_key(entry) is None:
               found = True
      elif default_compare(key, lt.get_element(my_map["table"], hash_value)) == 0:
            first_avail = hash_value
            found = True
            ocupied = True
      hash_value = (hash_value + 1) % my_map["capacity"]
   return ocupied, first_avail


def put(my_map, key, value):
    hash_value = mf.hash_value(my_map, key)
    occupied, espacio = find_slot(my_map, key, hash_value)
    
    if espacio is None:
        raise Exception("Tabla Hash llena")
        
    if occupied:
        entrada = lt.get_element(my_map["table"], espacio)
        me.set_value(entrada, value)
    else:
        new_entry = me.new_map_entry(key, value)
        lt.change_info(my_map["table"], espacio, new_entry)
        my_map["size"] += 1
        my_map["current_factor"] = my_map["size"] / my_map["table"]["size"]
        if my_map["current_factor"] >= my_map["limit_factor"]:
            my_map = rehash(my_map)
        
    return my_map

def rehash(my_map):
    new_capacity = mf.next_prime(my_map["capacity"] * 2)
    new_map_table = new_map(new_capacity, my_map["limit_factor"], my_map["prime"])
    for i in my_map["table"]["elements"]:
        key = me.get_key(i)
        if key is not None and key != "__EMPTY__":
            new_map_table = put(new_map_table, key, me.get_value(i))
            

    my_map["capacity"] = new_map_table["capacity"]
    my_map["scale"] = new_map_table["scale"]
    my_map["shift"] = new_map_table["shift"]
    my_map["table"] = new_map_table["table"]
    my_map["current_factor"] = new_map_table["current_factor"]
    my_map["size"] = new_map_table["size"]

    return my_map

def contains(my_map, key):
    hash_value = mf.hash_value(my_map, key)
    occupied, first_avail = find_slot(my_map, key, hash_value)
    return occupied
    

def get(my_map, key):
    hash_value = mf.hash_value(my_map, key)
    occupied, first_avail= find_slot(my_map, key, hash_value)
    if not occupied:
        return None
    else:
        return me.get_value(lt.get_element(my_map["table"], first_avail))
    
def remove(my_map, key):
    hash_value = mf.hash_value(my_map, key)
    occupied, first_avail = find_slot(my_map, key, hash_value)
    if occupied:
        entry = lt.get_element(my_map["table"], first_avail)
        me.set_key(entry, "__EMPTY__")
        me.set_value(entry, "__EMPTY__")
        my_map["size"] -= 1
        my_map["current_factor"] = my_map["size"] / my_map["table"]["size"]
        return my_map
    else:
        return my_map
    
def size(my_map) :
    size = my_map["size"]
    return size

def is_empty(my_map):
    return size(my_map) == 0

def key_set(my_map):
    keys = []
    for i in my_map["table"]["elements"]:
        key = me.get_key(i)
        if key is not None and key != "__EMPTY__":
            keys.append(key)
    return {
        "elements": keys,
        "size": len(keys)
    }

def value_set(my_map):
    values = []
    for i in my_map["table"]["elements"]:
        key = me.get_key(i)
        if key is not None and key != "__EMPTY__":
            values.append(me.get_value(i))
    return {
        "elements": values,
        "size": len(values)
    }