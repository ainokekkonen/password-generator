#password generator

import secrets
import string
from tkinter import *
from tkinter import ttk

def password_generator(length):

    random_password = ''.join([secrets.choice(string.ascii_letters + string.digits + string.punctuation) for _ in range(length)])
    return random_password

while True:
    keepgoing = input("Generate a new password? (y/n): ").lower()
    if keepgoing == "y":
        try:
            wanted = int(input("Wanted password length (between 5-20 characters): "))
            print(password_generator(wanted))

            if wanted >= 20:
                print("Too many characters, enter max 20 characters.")
                wanted = int(input("Wanted password length (between 5-20 characters): "))

            elif wanted <= 5:
                print("Not enough characters, enter min 5 characters.")
                wanted = int(input("Wanted password length (between 5-20 characters): "))

        except ValueError as e:
            print("Please only enter numbers.")
            wanted = int(input("Wanted password length (between 5-20 characters): "))

    elif keepgoing == "n":
        print("Thanks for generating passwords! :3")
        break

    else :
        print("Please enter 'y' or 'n'")
        keepgoing = input("Generate a new password? (y/n): ").lower()




