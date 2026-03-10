
def factorial(n):
    if n==0:
        return 1
    return n * factorial(n-1)

def fibonacci(n):
    if n<=1:
        return n
    return fibonacci(n-1)+fibonacci(n-2)

def power(n,p):
    if p==0:
        return 1
    return n * power(n,p-1)

def table(n):
    for i in range(1,11):
        print(n," x ",i," = ",n*i)

while(True):
    print("---------------------")
    print("Math Utility ToolKit")
    print("---------------------")
    print("1. Factorial")
    print("2. fibonacci")
    print("3. Power")
    print("4. Multiplication")
    print("5. Exit")

    choice = int(input("Enter choice : "))

    if choice == 1:
        n = int(input("Enter the Number : "))
        print("Factorial : ",factorial(n))
    elif choice == 2:
        n = int(input("Enter the Number : "))
        print("Fibonacci :",fibonacci(n))
    elif choice == 3:
        n = int(input("Enter the Number : "))
        p = int(input("Enter the Power : "))
        print("Power : ",power(n,p))
    elif choice == 4:
        n = int(input("Enter the Number : "))
        table(n)
    elif choice == 5:
        print("Exiting program...")
        break
    else:
        print("Invalid choice,Please try again.")