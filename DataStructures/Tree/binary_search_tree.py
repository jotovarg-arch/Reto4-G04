
from DataStructures.Tree import bst_node
import DataStructures.List.single_linked_list as sll

def get(my_bst, key):
    if my_bst is None or my_bst.get("root") is None:
        return None
    node = get_node(my_bst["root"], key)
    if node is not None:
        return bst_node.get_value(node)
    return None

def get_node(root, key):
    if root is None:
        return None

    if key < root["key"]:
        return get_node(bst_node.get_left(root), key)
    elif key > root["key"]:
        return get_node(bst_node.get_right(root), key)
    else:
        return root
    
def size_tree(root):
    if root is None:
        return 0
    return root["size"]

def size(my_bst):
    return size_tree(my_bst["root"])

def insert_node(root, key, value):
    if root is None:
        return bst_node.new_node(key, value)


    if key < root["key"]:
        root["left"] = insert_node(root["left"], key, value)
    elif key > root["key"]:
        root["right"] = insert_node(root["right"], key, value)
    else:
        root["value"] = value

    root["size"] = 1 + size_tree(root["left"]) + size_tree(root["right"])

    return root

def put(tree, key, value):
    tree["root"] = insert_node(
        tree["root"],
        key,
        value
    )
    tree["size"] = size_tree(tree["root"])

def contains(my_bst, key):
   
    return get_node(my_bst["root"], key) is not None

def is_empty(my_bst):
 
    return size_tree(my_bst["root"]) == 0

def key_set(my_bst):
   
    keys = sll.new_list()
    keys_set_tree(my_bst["root"], keys)
    return keys

def keys_set_tree(root, keys):
    if root is not None:
        keys_set_tree(bst_node.get_left(root), keys)
        sll.add_last(keys, bst_node.get_key(root))
        keys_set_tree(bst_node.get_right(root), keys)

def value_set(my_bst):
    
    values = sll.new_list()
    values_set_tree(my_bst["root"], values)
    return values

def values_set_tree(root, values):
    if root is not None:
        values_set_tree(bst_node.get_left(root), values)
        sll.add_last(values, bst_node.get_value(root))
        values_set_tree(bst_node.get_right(root), values)
        
def get_min(my_bst):
    if is_empty(my_bst):
        return None
    return get_min_node(my_bst["root"])

def get_min_node(root):
    if root is None:
        return None
    if bst_node.get_left(root) is None:
        return root
    return get_min_node(bst_node.get_left(root))

def get_max(my_bst):
    if is_empty(my_bst):
        return None
    return get_max_node(my_bst["root"])

def get_max_node(root):
    if root is None:
        return None
    if bst_node.get_right(root) is None:
        return root
    return get_max_node(bst_node.get_right(root))

def delete_min(my_bst):
    if is_empty(my_bst):
        return None
    my_bst["root"] = delete_min_tree(my_bst["root"])
    my_bst["size"] = size_tree(my_bst["root"])
    return my_bst
    
def delete_min_tree(root):
    if bst_node.get_left(root) is None:
        return bst_node.get_right(root)
    root["left"] = delete_min_tree(bst_node.get_left(root))
    root["size"] = 1 + size_tree(bst_node.get_left(root)) + size_tree(bst_node.get_right(root))
    return root
    
def delete_max(my_bst):
    
    if is_empty(my_bst):
        return None
    my_bst["root"] = delete_max_tree(my_bst["root"])
    my_bst["size"] = size_tree(my_bst["root"])
    return my_bst
    
def delete_max_tree(root):
    if bst_node.get_right(root) is None:
        return bst_node.get_left(root)
    root["right"] = delete_max_tree(bst_node.get_right(root))
    root["size"] = 1 + size_tree(bst_node.get_left(root)) + size_tree(bst_node.get_right(root))
    return root
    
def height(my_bst):
    return height_tree(my_bst["root"])

def height_tree(root):
    if root is None:
        return -1
    height_left = height_tree(bst_node.get_left(root))
    height_right = height_tree(bst_node.get_right(root))
    return max(height_left, height_right) + 1

def keys(my_bst, key_initial, key_final):
    list_key = sll.new_list()
    return keys_range(my_bst['root'], key_initial, key_final, list_key)
    
def keys_range(root, key_initial, key_final, list_key):
    
    if root is None:
        return list_key
    
    key = bst_node.get_key(root)
    if key > key_initial:
        keys_range (bst_node.get_left(root), key_initial, key_final, list_key)
    if key_initial <= key <= key_final:
        sll.add_last(list_key, key)
    if key < key_final:
        keys_range(bst_node.get_right(root), key_initial, key_final, list_key)
        
    return list_key

def values(my_bst, key_initial, key_final):
    list_value = sll.new_list()
    return values_range(my_bst['root'], key_initial, key_final, list_value)

def values_range(root, key_initial, key_final, list_value):
    if root is None:
        return list_value

    key = bst_node.get_key(root)
    if key > key_initial:
        values_range(bst_node.get_left(root), key_initial, key_final, list_value)
    if key_initial <= key <= key_final:
        sll.add_last(list_value, bst_node.get_value(root))
    if key < key_final:
        values_range(bst_node.get_right(root), key_initial, key_final, list_value)
        
    return list_value