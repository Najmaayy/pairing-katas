def are_ordered(numbers):

    if numbers == []:
        return False

    for i in range(len(numbers)-1):
        if numbers [i] > numbers [i + 1]:
            return False

    return True



# test suite
def test_if_list_is_empty():
    assert are_ordered([]) == False

def test_numbers_are_ascending():
    assert are_ordered([22,35,66,111]) == True

def test_numbers_are_descending():
    assert are_ordered([777,56,3,1,0]) == False




