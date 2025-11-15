#Task 1
words = {}
for i in range (3):
    key = input("Enter a key: ")
    value = input("Enter a value: ")
    words[key]= value
print(words)

#Task 2
colors = {
    "blue": 1,
    "red": 2,
    "yellow": 3,
    "green": 4
}
for key in colors:
    print(key)

#Task 3
for value in colors.values():
    print(value)

#Task 4
for key, value in colors.items():
    print(key, value)

#Task 5
num = {}
for i in range(1, 5):
    numbers = input("Enter a number: ")
    num[f"num{i}"] = numbers
print(num)

#Task 6
squares = {}
for i in range(1, 5):
    squares[i] = i**2
print(squares)

#Task 7
foods = {
    "bread": 1.00,
    "apple": 2.25,
    "banana": 4.78
}
ask = input("Enter the key: ")
if ask in foods:
    print(foods[ask])
else:
    print("Not found.")

#Task 8
names = {
    1: "Ali",
    2: "Husein",
    3: "Omar"
}
asking = int(input("Which name do you want to update?"))
newname = input("Enter the new name: ")
if asking == 1:
    names[1]= newname
    print(names)
elif asking == 2:
    names[2]= newname
    print(names)
elif asking == 3:
    names[3]= newname
    print(names)
else:
    print("not right...")

#Task 9
colors = {
    "blue": 1,
    "red": 2,
    "yellow": 3,
    "green": 4
}
colors_arr= []
for key, value in colors.items():
    colors_arr.append(key)
print(colors_arr)

#Task 10
colors = {
    "blue": 1,
    "red": 2,
    "yellow": 3,
    "green": 4
}
total = []
for i in colors.values():
    total.append(i)
print(sum(total))
