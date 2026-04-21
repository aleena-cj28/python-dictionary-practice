def get_grade():
    try:
        marks= float(input("Enter the Mark :"))

        if marks < 0 or marks > 100 :
            print("invalid mark")
        elif marks >= 90:
            print("Grade : A")    
        elif marks >= 75:
            print("Grade : B")  
        elif marks >= 50:
            print("Grade : C") 
        else:
            print("Fail")        

    except Exception:
        print("invalid input...Enter the number between 0 and 100")         


get_grade()
