#!/usr/bin/python3
def print_list_integer(my_list=[]):
    for i in my_list:
        if 47 < ord(str(i)) < 58: 
            print('{:d}'.format(i))
