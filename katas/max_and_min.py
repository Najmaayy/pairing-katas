def nc_max(numbers):

    biggest = numbers[0]
    for i in numbers:
        if i > biggest:
            biggest = i
    return biggest

print(nc_max([11,67,33,9,0,55]))


            

