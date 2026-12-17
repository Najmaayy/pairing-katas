def sum_args(*args):
    if not args:
        return 0
    return sum(args)


# test suite

def test_no_arguements_returns_zero():
    assert sum_args() == 0

def test_one_arguement_returns_that_argument():
    assert sum_args(8) == 8
    assert sum_args(3) == 3

def test_mulitple_arguments_are_added():
    assert sum_args(2,9,11) == 22