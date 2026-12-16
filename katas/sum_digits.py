def sum_digits(numbers):
    total = 0
    number_string = str(numbers)

    for digit in number_string:
        if digit != ".":
            total += int(digit)

    return total
        

# test suite

def test_zero_returns_zero():
    assert sum_digits(0) == 0


def test_single_digit_returns_itself():
    assert sum_digits(2) == 2
    assert sum_digits(7) == 7


def test_two_digits_are_added():
    assert sum_digits(23) == 5
    assert sum_digits(99) == 18


def test_three_digits_are_added():
    assert sum_digits(123) == 6
    assert sum_digits(234) == 9


def test_decimal_numbers_are_added():
    assert sum_digits(10.5) == 6
    assert sum_digits(12.34) == 10
   









    




