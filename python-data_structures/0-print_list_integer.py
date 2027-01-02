#!/usr/bin/python3
def print_list_integer(my_list=[]):
    a=[1,2,3,4,5,6,7,8,9,0]
    for i in my_list:
        if i in a: 
            print('{:d}'.format(i))
        else:
            break
