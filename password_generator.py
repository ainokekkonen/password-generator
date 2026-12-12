#password generator

import secrets
import string

def password_generator(length):

    random_password = ''.join([secrets.choice(string.ascii_letters + string.digits + string.punctuation) for _ in range(length)])
    return random_password

while True:

    keepgoing = input("Generate a new password? (y/n): ").lower()
    if keepgoing == "y":

        while True:
            try:
                wanted = int(input("Wanted password length (between 5-20 characters): "))

                if wanted > 20:
                    print("Too many characters, enter max 20 characters.")

                elif wanted < 5:
                    print("Not enough characters, enter min 5 characters.")

                else:
                    print(password_generator(wanted))
                    break

            except ValueError as e:
                print("Please only enter numbers.")

    elif keepgoing == "n":
        print("Thanks for generating passwords! :3")
        break

    else :
        print("Please enter 'y' or 'n'")
        keepgoing = input("Generate a new password? (y/n): ").lower()




