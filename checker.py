# Section that checks the characteristics of a password to decide if it is strong or weak.

def check_length(password):
    length = len(password)
    points = 0
    if length >= 8 and length <= 11:
        points += 15
    elif length >= 12 and length <= 15:
        points += 25
    elif length >= 16:
        points += 35

    return points
#-------------------------------------------------------------
def has_uppercase(password):
    points = 0
    if password != password.lower():
        points += 10
        
    return points
#-------------------------------------------------------------
def has_lowercase(password):
    points = 0
    if password != password.upper():
        points += 10

    return points
#-------------------------------------------------------------    
def has_number(password):
    points = 0
    for char in password:
        if char.isdigit():
            points += 10
            return points

    return points
#-------------------------------------------------------------
def has_special_character(password):
    points = 0
    for char in password:
        if not char.isalpha() and not char.isdigit():
            points += 15
            return points

    return points
#-------------------------------------------------------------
def calculate_score(password):
    score = 0

    score += check_length(password)
    score += has_uppercase(password)
    score += has_lowercase(password)
    score += has_number(password)
    score += has_special_character(password)

    return score

password = input("Enter a password: ")

print(calculate_score(password))