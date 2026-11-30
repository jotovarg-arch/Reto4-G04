from DataStructures.Tree import rbt_node
import DataStructures.List.array_list as al


def new_map():
    return {'root': None, 'type': 'RBT'}


def default_compare(key, element):
    if key == rbt_node.get_key(element):
        return 0
    elif key > rbt_node.get_key(element):
        return 1
    return -1


def is_red(node):
    if node is None:
        return False
    return node['color'] == rbt_node.RED


def flip_node_color(node):
    if node is not None:
        if is_red(node):
            node['color'] = rbt_node.BLACK
        else:
            node['color'] = rbt_node.RED
    return node


def flip_colors(node):
    flip_node_color(node)
    flip_node_color(node['left'])
    flip_node_color(node['right'])
    return node


def rotate_left(node):
    x = node['right']
    w = x['left']
    x['left'] = node
    node['right'] = w
    x['color'] = node['color']
    node['color'] = rbt_node.RED
    node['size'] = size_tree(node['left']) + size_tree(node['right']) + 1
    x['size'] = size_tree(x['left']) + size_tree(x['right']) + 1
    return x


def rotate_right(node):
    x = node['left']
    w = x['right']
    x['right'] = node
    node['left'] = w
    x['color'] = node['color']
    node['color'] = rbt_node.RED
    node['size'] = size_tree(node['left']) + size_tree(node['right']) + 1
    x['size'] = size_tree(x['left']) + size_tree(x['right']) + 1
    return x


def get(my_bst, key):
    if my_bst is None or my_bst.get("root") is None:
        return None
    node = get_node(my_bst["root"], key)
    if node is not None:
        return rbt_node.get_value(node)
    return None


def put(my_rbt, key, value):
    my_rbt["root"] = insert_node(my_rbt["root"], key, value)
    if my_rbt["root"] is not None:
        my_rbt["root"]["color"] = rbt_node.BLACK
    return my_rbt


def insert_node(root, key, value):
    if root is None:
        return rbt_node.new_node(key, value, color=rbt_node.RED)
    cmp = default_compare(key, root)

    if cmp < 0:
        root["left"] = insert_node(root["left"], key, value)
    elif cmp > 0:
        root["right"] = insert_node(root["right"], key, value)
    else:
        root["value"] = value

    if is_red(root["right"]) and not is_red(root["left"]):
        root = rotate_left(root)
    if is_red(root["left"]) and is_red(root["left"]["left"]):
        root = rotate_right(root)
    if is_red(root["left"]) and is_red(root["right"]):
        root = flip_colors(root)
    root["size"] = size_tree(root["left"]) + size_tree(root["right"]) + 1
    return root


def get_node(root, key):
    if root is None:
        return None
    cmp = default_compare(key, root)
    if cmp < 0:
        return get_node(rbt_node.get_left(root), key)
    elif cmp > 0:
        return get_node(rbt_node.get_right(root), key)
    else:
        return root


def size_tree(root):
    if root is None:
        return 0
    return root["size"]


def size(my_bst):
    return size_tree(my_bst["root"])


def contains(my_bst, key):
    return get_node(my_bst["root"], key) is not None


def is_empty(my_bst):
    return size_tree(my_bst["root"]) == 0


def key_set(my_bst):
    keys = al.new_list()
    key_set_tree(my_bst["root"], keys)
    return keys


def key_set_tree(root, keys):
    if root is not None:
        key_set_tree(rbt_node.get_left(root), keys)
        al.add_last(keys, rbt_node.get_key(root))
        key_set_tree(rbt_node.get_right(root), keys)


keys_set_tree = key_set_tree


def value_set(my_bst):
    values = al.new_list()
    value_set_tree(my_bst["root"], values)
    return values


def value_set_tree(root, values):
    if root is not None:
        value_set_tree(rbt_node.get_left(root), values)
        al.add_last(values, rbt_node.get_value(root))
        value_set_tree(rbt_node.get_right(root), values)


values_set_tree = value_set_tree


def get_min_node(root):
    if root is None:
        return None
    if rbt_node.get_left(root) is None:
        return root
    return get_min_node(rbt_node.get_left(root))


def get_min(my_bst):
    if is_empty(my_bst):
        return None
    node = get_min_node(my_bst["root"])
    if node is None:
        return None
    return rbt_node.get_key(node)


def get_max_node(root):
    if root is None:
        return None
    if rbt_node.get_right(root) is None:
        return root
    return get_max_node(rbt_node.get_right(root))


def get_max(my_bst):
    if is_empty(my_bst):
        return None
    node = get_max_node(my_bst["root"])
    if node is None:
        return None
    return rbt_node.get_key(node)


def left_key(my_bst):
    return get_min(my_bst)


def right_key(my_bst):
    return get_max(my_bst)


def height(my_bst):
    return height_tree(my_bst["root"])


def height_tree(root):
    if root is None:
        return -1
    height_left = height_tree(rbt_node.get_left(root))
    height_right = height_tree(rbt_node.get_right(root))
    return max(height_left, height_right) + 1


def keys(my_bst, key_initial, key_final):
    list_key = al.new_list()
    return keys_range(my_bst['root'], key_initial, key_final, list_key)


def keys_range(root, key_initial, key_final, list_key):
    if root is None:
        return list_key

    key = rbt_node.get_key(root)
    if key > key_initial:
        keys_range(rbt_node.get_left(root), key_initial, key_final, list_key)
    if key_initial <= key <= key_final:
        al.add_last(list_key, key)
    if key < key_final:
        keys_range(rbt_node.get_right(root), key_initial, key_final, list_key)

    return list_key


def values(my_bst, key_initial, key_final):
    list_value = al.new_list()
    return values_range(my_bst['root'], key_initial, key_final, list_value)


def values_range(root, key_initial, key_final, list_value):
    if root is None:
        return list_value

    key = rbt_node.get_key(root)
    if key > key_initial:
        values_range(rbt_node.get_left(root), key_initial, key_final, list_value)
    if key_initial <= key <= key_final:
        al.add_last(list_value, rbt_node.get_value(root))
    if key < key_final:
        values_range(rbt_node.get_right(root), key_initial, key_final, list_value)

    return list_value