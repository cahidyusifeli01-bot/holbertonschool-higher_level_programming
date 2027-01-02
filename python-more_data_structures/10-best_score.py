#!/usr/bin/python3
def best_score(a_dictionary):
    if len(a_dictionary) == 0 or a_dictionary == None:
        return None
    a = a_dictionary[list(a_dictionary)[0]]
    b = list(a_dictionary)[0]
    for i in a_dictionary:
        if a_dictionary[i] > a:
            a = a_dictionary[i]
            b = i
    return b
