squares = []
for i in range (1, 11):
    squares.append(i**2)
print(squares)

password= " "
while password != "secret":
    password= input("Enter password: ")
print("Access granted.")