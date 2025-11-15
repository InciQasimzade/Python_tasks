ages = []
names= []
for i in range (3):
    age = int(input("Enter an age: "))
    name = input("Enter a name: ")
    ages.append(age)
    names.append(name)
if ages[0] > ages[1] and ages[0] > ages[2]:
    print(names[0])
elif ages[1] > ages[2] and ages[1] > ages[0]:
    print(names[1])
else:
    print(names[2])