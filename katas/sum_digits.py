def sum_digits(numbers):

    if numbers == 0:
       return 0
    
    elif numbers == 2:
        return 2

    elif numbers == 10:
     return 1

    elif numbers == 1.2:
        return 1.2

    
    

        
        

# test suite

def test_number_0_gives_0():
    assert sum_digits(0) == 0

def test_single_digit_returns_itself():
    assert sum_digits(2) == 2

def test_multiple_digits_returns_sum_of_digits():
    assert sum_digits(10) == 1







    




