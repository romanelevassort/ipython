def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):    # verify if the plate pass all the required characteristics
    if nb_characters(s)==False:
        return False
    elif start_two_letters(s)==False:
        return False
    elif number_in_plate(s)==False:
        return False
    elif only_letters_and_numbers(s)==False:
        return False
    else:
        return True

def nb_characters(s):       #verify if there is between 2 and 6 characters
    n=len(s)                #n is en integer
    if n>6 or n<2:
        return False
    else:
        return True

def start_two_letters(s):       #verify if the 2 first characters are letters
    if s[:2].isalpha():
        return True
    else:
        return False

def number_in_plate(s):     #verify if the numbers are at the end of the plate and if the fisrt number is not a "0"
    for i, elem in enumerate(s):
        if elem.isdigit():
            if elem=="0" and (i==0 or s[i-1].isalpha()):
                return False
            if not s[i:].isdigit():
                return False

def only_letters_and_numbers(s):    #verify if there is only letters and numbers in the plate
    return s.isalnum()

main()

