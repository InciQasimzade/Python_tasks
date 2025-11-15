arr = [0, 1]
n = int(input("Enter a number: "))
for i in range(1, n):
    a = arr[i-1] + arr[i]
    arr.append(a)
print(arr)