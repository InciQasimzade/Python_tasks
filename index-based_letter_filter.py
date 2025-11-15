word= input("Enter a word: ")
# for index in range(len(word)):
#     if index % 2 == 0:
#         print(word[index])


for index, value in enumerate(word):
    if index % 2 == 0:
        print(value)