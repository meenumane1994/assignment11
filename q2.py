num = int(input("Enter a number: "))

count = 0

while num > 0:
    num = num // 10
    count += 1

print("Count of digits:", count)

'''
Enter a number: 7521
Count of digits: 4'''