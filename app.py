import string
import secrets


while True:
    try:
        length = int(input("Enter your desired length for the password: "))
        if length >= 15:
            print("Great Length")
            break
        else: print("Insecure choice! Length must be 15 or more.")

    except ValueError:
        print("Invalid input!")


character_pool = string.ascii_letters + string.digits + string.punctuation

password_list = []

for i in range(length):
    random_char = secrets.choice(character_pool)
    password_list.append(random_char)

final_password = ''.join(password_list)
print(f"Your Secure Password is: {final_password}")



