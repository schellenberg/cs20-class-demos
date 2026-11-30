# def sum_to(number):
#     '''Returns the sum of the numbers from 1 to number'''
#     #initialize
#     total = 0
#     #repeat
#     for counter in range(number + 1):
#         #change variable
#         total = total + counter
#     
#     return total

def sum_to(number):
    '''Returns the sum of the numbers from 1 to number using Gauss'''    
    return number * (number + 1) / 2

print(sum_to(100))