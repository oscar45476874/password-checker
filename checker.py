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

    length_points = check_length(password)
    uppercase_points = has_uppercase(password)
    lowercase_points = has_lowercase(password)
    number_points = has_number(password)
    special_points = has_special_character(password)
    repeated_points = check_for_repeated_characters(password)
    sequential_points = check_for_sequential_characters(password)
    common_points = check_for_common_passwords(password)

    score = length_points + uppercase_points + lowercase_points + number_points + special_points + repeated_points + sequential_points + common_points

    print("\033[1;4mPassword Strength\033[0m")
    print("Password Score: " + str(score) + "/100")
    print("Password Strength: " + get_password_strength(score))

    print("--------------------------------------------")
    print("\033[1;4mPoint Breakdown\033[0m")
    give_feedback(password)
    
    print("--------------------------------------------")
    print("\033[1;4mSuggestions\033[0m")
    give_suggestions(password)
    
    if score < 0:
        score = 0
    elif score > 100:
        score = 100    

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

def give_feedback(password):

    length_points = check_length(password)
    uppercase_points = has_uppercase(password)
    lowercase_points = has_lowercase(password)
    number_points = has_number(password)
    special_points = has_special_character(password)
    repeated_points = check_for_repeated_characters(password)
    sequential_points = check_for_sequential_characters(password)
    common_points = check_for_common_passwords(password)
       
    if length_points <0:
            print("Password too short: -5 Points")
    elif length_points == 0:
            print("Password could be longer: 0 Points")
    elif length_points > 0:
            print("Adequate length: + " + str(length_points)+ " Points")
    
    if uppercase_points == 0:
            print("Missing uppercase: 0 Points")
    else:
            print("Has an uppercase: + " + str(uppercase_points)+ " Points")
    
    if lowercase_points == 0:
            print("Missing lowercase: 0 Points")
    else:
            print("Has a lowercase: + " + str(lowercase_points)+ " Points")
    
    if number_points == 0:
            print("Missing number: 0 Points")
    else:
            print("Has a number: + " + str(number_points)+ " Points")
    
    if special_points == 0:
            print("Missing special character: 0 Points")
    else:
            print("Has a special character: + " + str(special_points)+ " Points")
    
    if repeated_points > 0:
            print("No excessive repeated characters: + " + str(repeated_points)+ " Points")
    else:
            print("Too many repeated characters: 0 Points")
    
    if sequential_points > 0:
            print("Has no sequential characters: + " + str(sequential_points)+ " Points")
    else:
            print("Sequential characters detected: " + str(sequential_points)+ " Points")
    
    if common_points == 0:
            print("Not a common password: ✅")
    else:
            print("Common password detected: " + str(common_points)+ " Points")

#-------------------------------------------------------------

def give_suggestions(password):
    length_points = check_length(password)
    uppercase_points = has_uppercase(password)
    lowercase_points = has_lowercase(password)
    number_points = has_number(password)
    special_points = has_special_character(password)
    repeated_points = check_for_repeated_characters(password)
    sequential_points = check_for_sequential_characters(password)
    common_points = check_for_common_passwords(password)

    if length_points <= 0:
         print("- Make your password longer")

    if uppercase_points == 0:
         print("- Add an uppercase character")

    if lowercase_points == 0:
        print("- Add a lowercase character")

    if number_points == 0:
         print("- Add a number")

    if special_points == 0:
         print("- Add a special character")

    if repeated_points == 0:
         print("- Avoid excessive repeated characters")

    if sequential_points < 0:
         print("- Avoid sequential characters")

    if common_points < 0:
        print("- Avoid using common passwords")
    print("--------------------------------------------")
#-------------------------------------------------------------

password = input("Enter a password: ")
print("--------------------------------------------")
calculate_score(password)