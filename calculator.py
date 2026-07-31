while True:
    num1 = float(input("Enter your first number: "))
    operator = input("Enter your arithmetic operator (+. -. /, *, //, %): ")
    num2 = float(input("Enter your second number: "))
    global stop
    if operator == '+':
        print(f'Answer = {round(num1 + num2, 2)}')
        stop = input('Continue or Stop: ')
    elif operator == '-':
        print(f'Answer = {round(num1 - num2, 2)}')
        stop = input('Continue or Stop: ')
    elif operator == '/':
        if num2 == 0:
            print("Cannot divide by zero.")
            continue
        print(f'Answer = {round(num1 / num2, 2)}')
        stop = input('Continue or Stop: ')
    elif operator == '*':
        print(f'Answer = {round(num1 * num2, 2)}')
        stop = input('Continue or Stop: ')
    elif operator == '//':
        print(f'Answer = {round(num1 // num2, 2)}')
        stop = input('Continue or Stop: ')
    elif operator == '%':
        print(f'Answer = {round(num1 % num2, 2)}')
        stop = input('Continue or Stop: ')
    if stop == 'Stop' or 'stop':
        break



