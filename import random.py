import random
import string

def generate_password(length):
    # Define possible characters: letters, digits, and punctuation
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Generate a random password
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

# Ask user for desired password length
length = int(input("Enter the desired password length: "))

# Generate and display password
password = generate_password(length)
print("\nYour generated password is:", password)
