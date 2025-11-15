start = int(input("Enter a start number: "))
end = int(input("Enter an end number: "))
step = int(input("Enter the step number: "))
if start < end:
    while start < end:
        start += step
        print(start)
else:
    while end< start:
        start -= step
        print(start)

start = 5
end = 10
step = 1

if start > end:
    start, end = end, start
while start < end:
    print(start)
    start += 1