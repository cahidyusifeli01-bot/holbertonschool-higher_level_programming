#!/usr/bin/python3
def new_in_list(my_list, idx, element):
    if idx < 0 or idx > len(my_list) - 1:
        return my_list
    else:
        a = []
        for i in range(len(my_list)):
            if i == idx:
                a = a + [element]
            else:
                a = a + [my_list[i]]
        return a
