#!/usr/bin/python3
def roman_to_int(roman_string):
    s = 0
    r = roman_string
    a = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
    if type(roman_string) is not str or roman_string == "":
        return 0
    if len(roman_string) == 1:
        return a[roman_string]
    for i in range(len(roman_string) - 1):
        if a[r[i + 1]] > a[r[i]]:
            s -= a[roman_string[i]]
        else:
            s += a[roman_string[i]]
    s += a[roman_string[-1]]
    return s
