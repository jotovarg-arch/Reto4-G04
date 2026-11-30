from DataStructures.List import array_list as ls


def new_stack():
    return ls.new_list()


def push(my_stack, element):
    return ls.add_last(my_stack, element)


def pop(my_stack):
    if ls.is_empty(my_stack):
        raise Exception("EmptyStructureError: stack is empty")
    return ls.remove_last(my_stack)


def is_empty(my_stack):
    return ls.is_empty(my_stack)


def top(my_stack):
    if ls.is_empty(my_stack):
        raise Exception("EmptyStructureError: stack is empty")
    return ls.last_element(my_stack)


def size(my_stack):
    return ls.size(my_stack)