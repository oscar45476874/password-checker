# Section that checks the characteristics of a password to decide if it is strong or weak.
#-------------------------------------------------------------
def check_length(password):
    length = len(password)
    points = 0
    if length < 5:
        points -=5
    elif length >= 8 and length <= 11:
        points += 15
    elif length >= 12 and length <= 15:
        points += 30
    elif length >= 16:
        points += 40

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
def check_for_repeated_characters(password):
    points = 10
    for char in password:
        if password.count(char) >= 3:
            points = 0
            return points

    return points
#-------------------------------------------------------------
def check_for_sequential_characters(password):
    points = 0
    sequential_count = 0
    for i in range(len(password) - 2):
        first = ord(password[i])
        second = ord(password[i+1])
        third = ord(password[i+2])

        if second == first + 1 and third == first + 2:
            sequential_count += 1
            points = -5 * sequential_count

    if points < -20:
        points = -20

    if sequential_count > 0:
        return points
    else:
        points = 5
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
    "hello",
    "football",
    "123"
]
#-------------------------------------------------------------
def check_for_common_passwords(password):
    points = 0
    password = password.lower()
    if password in common_passwords:
        points -= 5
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
    score += check_for_repeated_characters(password)
    score += check_for_common_passwords(password)
    score += check_for_sequential_characters(password)

    if score < 0:
        score = 0    

    return score
#-------------------------------------------------------------
def get_password_strength(score):
    if score <= 29:
        return "Very Weak"
    elif score <= 49:
        return "Weak"
    elif score <= 69:
        return "OK"
    elif score <= 89:
        return "Strong"
    else:
        return "Very Strong"
#-------------------------------------------------------------

password = input("Enter a password: ")

score = calculate_score(password)

print("Password Score: " + str(score) + "/100")
print("Password Strength: " + get_password_strength(score))

print("Length:", check_length(password))
print("Uppercase:", has_uppercase(password))
print("Lowercase:", has_lowercase(password))
print("Number:", has_number(password))
print("Special:", has_special_character(password))
print("Repeated:", check_for_repeated_characters(password))
print("Sequential:", check_for_sequential_characters(password))
print("Common:", check_for_common_passwords(password))