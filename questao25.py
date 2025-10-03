#1070
x = int(input())

count = 0
num = x

while count < 6:
    if num % 2 != 0:
        print(num)
        count += 1
    num += 1