names = []
for i in range (4):
    name1 = input("Enter a name: ")
    names.append(name1)

for i in range(len(names)-1, -1, -1):
    print(names[i], end='')