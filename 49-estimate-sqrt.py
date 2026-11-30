def estimate_sqrt(n, number_of_guesses):
    '''Returns the approximate square root of n.'''
    #initialize
    root = n / 2
    #repeat
    for counter in range(number_of_guesses):
        #change variable
        root = 0.5 * (root + (n/root))
    return root

print(estimate_sqrt(9, 6))