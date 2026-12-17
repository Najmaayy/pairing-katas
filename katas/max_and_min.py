def nc_max(numbers):
    if len(numbers) == 0:
        return 0

    biggest = numbers[0]

    for number in numbers:
       if number > biggest:
           biggest = number

    return biggest
        

def nc_min(numbers):
    if len(numbers) == 0:
        return 0

    smallest = numbers[0]

    for number in numbers:
        if number < smallest:
            smallest = number

    return smallest

print(nc_max([3, 7, 2, 9, 4]))
print(nc_min([3, 7, 2, 9, 4]))
print (nc_max([]))



# test suite
def test_nc_max_empty_list():
   assert nc_max([]) == 0

def test_nc_min_empty_list():
  assert nc_min([]) == 0

def test_biggest_nc_max_list():
    assert nc_max([33,44,3,555]) == 555

def test_smallest_nc_min_list():
    assert nc_min([22,3,44,6]) == 3


