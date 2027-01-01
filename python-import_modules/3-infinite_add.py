#!/usr/bin/python3
import sys
if __name__ == '__main__':
    a = sys.argv
    s = 0
    for i in range(1, len(a)):
        s = s + int(a[i])
    print(s)
