#!/usr/bin/python3
def max_integer(my_list=[]):
    mx = my_list[0]
    for i in my_list:
        if i > mx:
            mx = i
    return mx if len(my_list) != 0 else None
