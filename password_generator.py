import random

letters = list("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
numbers = list("0123456789")
symbols = list("!@#$&%^*()-_=+")

print("Welcome to the Password Generator 🔐")

nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input("How many symbols would you like?\n"))
nr_numbers = int(input("How many numbers would you like?\n"))

password = []

for _ in range(nr_letters):
    password.append(random.choice(letters))

for _ in range(nr_symbols):
    password.append(random.choice(symbols))

for _ in range(nr_numbers):
    password.append(random.choice(numbers))

random.shuffle(password)

password_string = ""
for char in password:
    password_string += char

print(f"Your password is: {password_string}")

