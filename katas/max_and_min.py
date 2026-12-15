def nc_max(numbers):

    
    if numbers == []:
        return 0 
    
    biggest = numbers[0]

    for i in numbers:
        if i > biggest:
            biggest = i
    return biggest

def nc_min(numbers):

    if numbers == []:
        return 0

    smallest = numbers[0]

    for i in numbers:
        if i < smallest:
            smallest = i
    return smallest

print(nc_max([11,67,33,9,0,55]))
print(nc_max([]))
print(nc_min([]))
print(nc_min([11,67,33,9,55]))



            

