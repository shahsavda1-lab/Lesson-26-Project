import random
import string

def generate_password(length=12):

    characters = string.ascii_lowercase + string.ascii_uppercase + string.digits
    password = ''.join(random.choice(characters) for _ in range(length))
    password_list = list(password)
    random.shuffle(password_list)
    return ''.join(password_list)

print("Generated Password:", generate_password(12))