# Section that checks the characteristics of a password to decide if it is strong or weak.

def check_length(password):
    length = len(password)
    if length >= 8:
        return True
    else:
        return False

