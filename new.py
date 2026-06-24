numbers = []
while True:

    num = int(input("enter a number:Type 0 to end "))

    if num == 0:
            break
    else:


        numbers.append(num)

    print(numbers)


largest = numbers[0]
for n in numbers:
     print(n)
     if n > largest:
          largest = n
print(" Largest Number is :", largest)