def calculator():
    while True:
        while True:
            first = input("Enter First Number: ")

            try:
                first_num = eval(first)  
                break
            except ValueError:
                print("Please enter only numbers")

        while True:
            second = input("Enter Second Number: ")
            try:
                second_num = eval(second)
                break
            except ValueError:
                print("please Enter only numbers")

        while True:
            ope = input("Please Choose operation(+, -, *, /, **): ")
            if ope not in ('+', '-', '*', '/'):
                print("Please choose a correct operation!")
                continue
            if ope == '/' and second_num == 0:
                print("Number cannot be devided by zero!")
                continue
            break

        if ope == '+':
            result = first_num + second_num
        elif ope == '-':
            result = first_num - second_num
        elif ope == '*':
            result = first_num * second_num
        elif ope == '/':
            result = first_num / second_num
        elif ope == '**':
            result = first_num ** second_num
        print(f"{first_num} {ope} {second_num} = {result}")


        start_over = input("Do you want to use calculator again ? (y/n): ")
        if start_over.lower() != 'y':
            print("Goodbye Thanks for using calculator!")
            break
                


calculator()