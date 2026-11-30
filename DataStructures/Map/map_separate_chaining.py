from DataStructures.List import array_list as lt
from DataStructures.List import single_linked_list as sll
from DataStructures.Map import map_entry as me
from DataStructures.Map import map_functions as mf
import random


def new_map(num_keys, load_factor, prime=109345121):
    capacity = mf.next_prime(num_keys//load_factor)
    scale = random.randint(1, prime-1)
    shift = random.randint(0, prime-1)
    hash_table = {'prime': prime,
                  'capacity': capacity,
                  'scale': scale,
                  'shift': shift,
                  'table': lt.new_list(),
                  'size': 0,
                  'limit_factor': load_factor,
                  'current_factor': 0}
    for _ in range(capacity):
        bucket = sll.new_list()
        lt.add_last(hash_table['table'], bucket)
    return hash_table

def default_compare(key, entry):

   if key == me.get_key(entry):
      return 0
   elif key > me.get_key(entry):
      return 1
   return -1
        
    
def put(my_map, key, value):
    
    key_hash = mf.hash_value(my_map,key)
    bucket = lt.get_element(my_map['table'],key_hash)
    puntero = bucket["first"]
    control = False
    for i in range (sll.size(bucket)):
        if default_compare(key,puntero['info']) == 0:
            control = True
            break
        puntero = puntero['next']
        
    if control == True:
        me.set_value(puntero["info"],value)
        
    else:
        sll.add_first(bucket,me.new_map_entry(key,value))
        my_map['size']+=1
        my_map['current_factor'] = my_map['size']/my_map['capacity']
        if my_map ['current_factor'] > my_map['limit_factor']:
         rehash(my_map)
        
    return my_map

def contains(my_map,key):
    key_hash = mf.hash_value(my_map,key)
    bucket = lt.get_element(my_map['table'],key_hash)
    puntero = bucket['first']
    while puntero is not None:
        entry = puntero['info']
        if default_compare (key,entry) == 0:
            return True
        puntero = puntero['next']
    return False

def get(my_map,key):
    key_hash = mf.hash_value(my_map,key)
    bucket = lt.get_element(my_map['table'],key_hash)
    puntero = bucket['first']
    while puntero is not None:
        entry = puntero['info']
        if default_compare (key,entry) == 0:
            return me.get_value(entry)
        puntero = puntero['next']
    return None

def remove(my_map, key):
    key_hash = mf.hash_value(my_map,key)
    bucket = lt.get_element(my_map['table'],key_hash)
    
    puntero = bucket['first']
    anterior = None
    while puntero is not None:
        entry = puntero['info']
        
        if default_compare(key, entry) == 0:
            if anterior is None:
                bucket['first']=puntero['next']
            else:
                anterior['next']=puntero['next']  
            if bucket['last'] == puntero:
                bucket['last'] = anterior
            my_map['size'] -= 1 
            bucket['size'] -= 1
            my_map['current_factor'] = my_map['size']/my_map['capacity']
            break
        
        anterior = puntero    
        puntero = puntero['next'] 
    return my_map

def rehash(my_map):
    nuevas_llaves = int(my_map['capacity'] * 2 * my_map['limit_factor'])
    new_rehash = new_map(nuevas_llaves, my_map['limit_factor']) 
    for i in range(0,my_map['capacity']):
        bucket = lt.get_element(my_map['table'],i)
        puntero = bucket['first']
        
        while puntero is not None:
            put(new_rehash, me.get_key(puntero['info']), me.get_value(puntero['info']))
            puntero = puntero['next']
            
    my_map["capacity"] = new_rehash["capacity"]
    my_map["scale"] = new_rehash["scale"]
    my_map["shift"] = new_rehash["shift"]
    my_map["table"] = new_rehash["table"]
    my_map["current_factor"] = new_rehash["current_factor"]
    my_map["size"] = new_rehash["size"]
    
    return(my_map)
    
def size(my_map):
    return my_map['size']

def is_empty(my_map):
    return size(my_map) == 0

def key_set(my_map):
    
    Lista = lt.new_list()
    for i in range(0,my_map['capacity']):
        bucket = lt.get_element(my_map['table'],i)
        puntero = bucket['first']
        
        while puntero is not None:
            entry = puntero['info']
            llave = me.get_key(entry)
            lt.add_last(Lista,llave)
            puntero = puntero['next']
    return Lista        
        
def value_set(my_map):
    
    Lista = lt.new_list()
    for i in range(0,my_map['capacity']):
        bucket = lt.get_element(my_map['table'],i)
        puntero = bucket['first']
        
        while puntero is not None:
            entry = puntero['info']
            llave = me.get_value(entry)
            lt.add_last(Lista,llave)
            puntero = puntero['next']
    return Lista

    