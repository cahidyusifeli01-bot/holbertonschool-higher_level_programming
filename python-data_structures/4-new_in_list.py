#!/usr/bin/python3
 def new_in_list(my_list, idx, element):
     if idx > 0 or idx < len(my_list) - 1:
         return my_list
     else:
         for i in my_list:
             if i == idx:
                 print('{:d}'.format(element))
             else:
                 print('{:d}'.format(i))
