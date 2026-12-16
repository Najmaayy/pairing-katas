# vowel = ["a", "e", "i", "o", "u"]

# string = "Hello"
# letter = ""

# for i in string:
#     if vowel in i:
#Only thing that matters with py test is that it starts with test in the function
#you will declare but never call/invoke a function
#assert means if this is true everything is okay if this comes out as false it will return an out that my test is failing
#it will be human readable. what the behaviour was intended 

def shift_vowels(text, shift):

    vowels = ["a","e","i", "o", "u"]
    shifted_text = ""

    #is text inside the vowel list if so do this

    if text in vowels:
        #what index position we have 
        shifted_index = (vowels.index(text) + shift) % len(vowels)
        shifted_text += vowels[shifted_index]
    else:
        shifted_text += text
    
    
    return shifted_text






    # if text == "a" and shift != 0:
    #     shifted_text += "e"
    # elif text == "e" and shift != 0:
    #     shifted_text += "i"
    # else:
    #     shifted_text += text

    # return shifted_text


#test suit

def test_empty_string_input_gives_empty_string():

    # arrange act and assert 
    assert shift_vowels("", 1) == "" 

def test_consonants_are_not_shifted(): 
    assert shift_vowels("g", 1) == "g"

def test_multiple_consonants_are_not_shifted():
    assert shift_vowels("gjhdf", 1) == "gjhdf"

def test_shift_zero_changes_nothing():
    assert shift_vowels('g', 0) == "g"
    assert shift_vowels("a", 0) == "a"
    

def test_shift_of_a_by_1_becomes_e():
    assert shift_vowels("a", 1) == "e" 

def test_shift_of_e_by_1_becomes_1():
    assert shift_vowels("e," 1) == "i"

def test_shift_of_e_by_1_becomes_1():
    assert shift_vowels("i," 1) == "o"

def test_shift_of_e_by_1_becomes_1():
    assert shift_vowels("o," 1) == "u"

        