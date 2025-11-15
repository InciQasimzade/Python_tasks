print("Welcome to our ATM")

name = input("Enter your name: ")
while not name.strip():
    name = input("Enter your name: ")

username = name
password = input(f'Hello {username}! Create a password: ')
if len(password) > 6:
    asking_password = input("It must be LESS than 6 digits, with letters and numbers...Try again: ")
elif len(password) < 6:
    asking_password = input("It must be MORE than 6 digits, with letters and numbers...Try again: ")
else:
    password = password
    print("Password granted.")
checking_password = input("Check your password: ")
while checking_password != password:
    checking_password = input("Not the same.....Check your password: ")
import time

print("Great! Entering to your account, please wait........")
time.sleep(2)
login = input("Welcome to ATM! This is login part. Please enter your username: ")
while login != username:
    login = input("Not the same...Try again: ")
import time

time.sleep(1.5)
login_password = input(f'Dear, {username}, enter your password to login to our bank: ')
while login_password != password:
    login_password = input("Not the same...Try again: ")
balance = 0
print(f'Welcome, {username}. Your balance is 0')
account = input('Would you like to deposit, withdraw or exit: ')
if account == "Deposit":
    deposit = int(input("How much do you want to give: "))
    balance = deposit + balance
    print(f'Your balance is {balance}.')

elif account == "Withdraw":
    withdraw = int(input("How much do you want to take: "))
    if withdraw > balance:
        withdraw = int(input('There is not that money in your balance. Try again: '))
    balance = balance - withdraw
    print(f'Your balance is {balance}.')
elif account == "Exit":
    print("See ya on next day.")
