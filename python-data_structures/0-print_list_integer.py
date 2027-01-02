#!/usr/bin/python3
def print_list_integer(my_list=[]):
    a='1234567890'
    for i in my_list:
        if i in a: 
            print('{:d}'.format(i))
