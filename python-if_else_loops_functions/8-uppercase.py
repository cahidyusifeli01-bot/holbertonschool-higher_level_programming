#!/usr/bin/python3
def uppercase(str):
    for i in str:
        if 96 < ord(i) < 123:
            a = chr(ord(i) - 32)
            print('{}'.format(a), end='')
        else:
            print(i, end ='')
    print('')
