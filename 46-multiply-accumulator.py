def multiply(first_number, second_number):
    '''Return the product of first_number and second_number'''
    #initialize
    total = 0
    #repeat
    for counter in range(first_number):
        #change variable
        total = total + second_number
    
    return total

print(multiply(5,7))
