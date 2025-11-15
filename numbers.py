numbers = [12, 124, 123, 647543, 26138264]
half1 = []
half2 = []
# for index, value in enumerate(numbers):
#     print(index + value)
for index, value in enumerate(numbers):
    if len(numbers) // 2 > index:
        half1.append(value)
    else:
        half2.append(value)
print(half1, half2)