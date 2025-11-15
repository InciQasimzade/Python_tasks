names = []
for i in range(5):
    name= input("Enter a name: ")
    names.append(name)

maxLength = ""
for name in names:
    if len(name) > len(maxLength):
        maxLength = name
print(maxLength)