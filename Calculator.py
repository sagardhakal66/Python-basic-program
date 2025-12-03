def ADD(x,y):
    return x+y

def SUBTRACT(x,y):
    return x-y


def MULTIPLY(x,y):
    return x*y

def DIVIDE(x,y):
    if y==0:
        return "ERROR!!!! number cant be divided by zero"
    return x/y
    

print("Simple Calculator By Sagar Dhakal") 

while True:
    print("\nSelect any arthmetic operations:")
    print("1.Addition(+)")
    print("2.Subtraction(-)")
    print("3.Multiplication(*)")
    print("4.Division(/)")
    print("5.Exit")

    choice= input("\n Enter your choice(1-5):")
    
    if choice not in ['1','2','3','4','5']:
        print("Invalid choices Please select from number 1 to 5 only")
        continue

    if choice == '5':
        print("Exit the calculator by sagar dhakal")
        break

    try:
        n1=float(input("Enter the first Number: "))
        n2=float(input("Enter Second Number: "))

    except ValueError:
        print("Invalid input you need to enter number only") 
        continue
    if choice=='1':
        result=ADD(n1,n2)
        print(f"Result: {n1}+{n2}={result}")

    elif choice=='2':
        result=SUBTRACT(n1,n2)
        print(f"Result: {n1}-{n2}={result}")

    elif choice=='3' :
        result=MULTIPLY(n1,n2)
        print(f"Result:{n1}*{n2}={result}")

    elif choice=='4' :
        result=DIVIDE(n1,n2)
        print(f"Result:{n1}/{n2}={result}")    
   
    else :
        print("Invalid choice !please have a valid choice")


