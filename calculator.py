

def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def division(a,b):
    if b == 0:
        return "not divided by 0"
    return a/b

def main():
    try:
        a = int(input("Enter the First Number :"))
        b = int(input("Enter the Second Number :"))

    except ValueError:
        print("invalid...please enter the numbers")

    while True:
        print("************************")
        print("1.Addition\n2.Subtraction\n3.multiplication\n4.Division\n5.Exit")

        choice = input("Enter your choice :")


        if choice =="1":
            print("Result of add :", add(a,b))
        elif choice =="2":
            print("Result of subtract :", subtract(a,b))
        elif choice =="3":
            print("Result of Multiplication :", multiply(a,b))
        elif choice =="4":
            print("Result of Division :", division(a,b))
        elif choice =="5":
            print("byee")
            break
        else:
            print("invalid choice")



if __name__ == "__main__":
    main()