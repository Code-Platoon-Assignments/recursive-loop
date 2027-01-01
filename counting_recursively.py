# * Write a function that takes an integer.  The function should print all the integers from 0 to the integer.
# * Same thing, but count down to 0.

def counting_recursively(num):

    if num == 0:
        print(0)
        return
    else:
        counting_recursively(num - 1)
        print(num)
         

    
    
counting_recursively(7)
print("And now the reverse.")

def counting_recursively_down(num):

    if num == 0:
        print(0)
        return
    else:
        print(num)
        counting_recursively_down(num - 1)
         

    
    
counting_recursively_down(7)