def are_ordered(numbers):

    if numbers == []:
        return False

    biggest = numbers[0]

    for i in numbers[1:]:
        if i > biggest:
            biggest = i
        else:
            return False  

    return True 

print(are_ordered([]))
print(are_ordered([1,2,3,4]))
print(are_ordered([1,2,4,2,1]))


# 1. write a function called are_ordered
# 2. function takes a list of numbers = [1,2,3,4,5]
# 3. it returns true if the numbers are ascending 
# 4.returns false if they are not 
# 5. if list is empty it should return false





