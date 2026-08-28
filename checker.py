# Section that checks the characteristics of a password to decide if it is strong or weak.
#-------------------------------------------------------------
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
common_passwords = [
    "password",
    "123456",
    "12345678",
    "123456789",
    "qwerty",
    "1234567890",
    "password1",
    "1234567",
    "123123",
    "111111",
    "12345678910",
    "abc123",
    "qwerty123",
    "letmein",
    "welcome",
    "admin",
    "321",
    "54321",
    "dragon",
    "football",
    "123"
]
#-------------------------------------------------------------
def check_for_common_passwords(password):
    points = 0
    password = password.lower()
    if password in common_passwords:
        points += 0
    else:
        points += 20

    return points
#-------------------------------------------------------------
def calculate_score(password):
    score = 0

    score += check_length(password)
    score += has_uppercase(password)
    score += has_lowercase(password)
    score += has_number(password)
    score += has_special_character(password)
    score += check_for_common_passwords(password)

    return score
#-------------------------------------------------------------
def get_password_strength(score):
    if score <= 29:
        return "Very Weak"
    elif score <= 49:
        return "Weak"
    elif score <= 69:
        return "Decent"
    elif score <= 89:
        return "Strong"
    else:
        return "Very Strong"
#-------------------------------------------------------------

password = input("Enter a password: ")

score = calculate_score(password)

print("Password Score: " + str(score) + "/100")
print("Password Strength: " + get_password_strength(score))