#!/usr/bin/python3
def uppercase(str):
    a=''
    for i in str:
        if 96 < ord(i) < 123:
            a = a + chr(ord(i) - 32)
        else:
            a = a + i
    return a
