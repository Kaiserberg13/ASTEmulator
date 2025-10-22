def calculator():
    print("Simple Calculator")
    print("Operations: +, -, *, /")
    
    try:
        # Get input from user
        num1 = float(input("Enter first number: "))
        op = input("Enter operation (+, -, *, /): ")
        num2 = float(input("Enter second number: "))
        
        # Perform calculation based on operation
        if op == '+':
            result = num1 + num2
            print(f"{num1} + {num2} = {result}")
        elif op == '-':
            result = num1 - num2
            print(f"{num1} - {num2} = {result}")
        elif op == '*':
            result = num1 * num2
            print(f"{num1} * {num2} = {result}")
        elif op == '/':
            if num2 == 0:
                print("Error: Cannot divide by zero!")
            else:
                result = num1 / num2
                print(f"{num1} / {num2} = {result}")
        else:
            print("Error: Invalid operation!")
            
    except ValueError:
        print("Error: Please enter valid numbers!")

if __name__ == "__main__":
    calculator()