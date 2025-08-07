import math
import random
print("""
      Welcome to Bipob's calculator!!!
--------------------------------------------------
      To perform operation use:
      + to add
      - to subtract
      * to multiply
      / to divide
      % to percenatge
      "table" to create a multiplication table
      "exit" to end the program
      "ceil" to round up
      "floor: to round down
      "random" to get random value between 2 points
      """)
while True:
    opr = input("Enter the operation to perform: ").lower()
    if opr == 'exit':
        print("Closing the program.....")
        break
    elif opr =="table":
        try:
            a = int(input("Enter the number for multiplication table: "))
            b = int(input("Enter the required multiples: "))
            c = 1
            print(f"The multiplication table of {a} upto {b} multiples is given belowEXIT: ")
        except ValueError:
            print("Invald numer, Try again!!")
            continue
            while c <=b:
                print(f"{a}*{c}={a*c}")
                c = c+1
    elif opr in['ceil','floor']:
        try:
            x= float(input("Enter a value in points: "))
        except ValueError:
            print("Invalid numer! Please Try Again")
            continue
        if opr == 'ceil':
            print(f"{math.ceil(x)} is the round up value.")
        elif opr=='floor':
            print(f"{math.floor(x)} is the round down value.")
        else:
            print('Invalid input, Please try again')
    elif opr == "random":
        try:
            low=float(input("Enter the lowest value: "))
            high=float(input("Enter the highest value: "))
            if low>=high:
                print(f"The number you enetered is invalid..")
            else:
                random_num= math.ceil(random.uniform(low,high))
                print(f"A random guess from the given range is {random_num}")
        except ValueError:
            print("Invalid inputs please try again..")
            continue
    elif opr == '%':
        p = float(input("Enter a number: "))
        q = float(input(f"Enter the percetage of {p} to find: "))
        print(f"{q}% of {p} is {(p*q)/100}")
    elif opr in ['+', '-', '*', '/']:
        try:
            num1 = float(input('Enter the first number: '))
            num2 = float(input('Enter the second number: '))
        except ValueError:
            print("Invalid Input PLease try again")
            continue
        if opr == '+':
            print(f"The sum of {num1} and {num2} is {num1 + num2}")
        elif opr == '-':
            print(f"The difference of {num1} and {num2} is {num1 - num2}")
        elif opr == '*':
            print(f"The product of {num1} and {num2} is {num1 * num2}")
        elif opr == '/':
            print(f"The division of {num1} and {num2} is {num1 / num2}")
    else:
        print("Invalid input, Please try again")

        