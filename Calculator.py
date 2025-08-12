#Input the Number..
def Input():
    a = float(input("Enter First Number: "))
    b = float(input("Enter Second Number: "))
    return a,b
#Calculator Function...
def Simp_Calc():
    print("Simple Calculator")
    num1,num2 = Input()
    Opr = input("Enter Operation: ")
    if Opr == '+':
        print(f"{num1} + {num2} = {num1+num2}")
    elif Opr == '-':
        print(f"{num1} - {num2} = {num1-num2}")
    elif Opr == '*':
        print(f"{num1} * {num2} = {num1*num2}")
    elif Opr == '/':
        if (num2==0):
            print("Not Defined")
        else:
            print(f"{num1} / {num2} = {num1/num2}")
    else:
        print("Invalid Operation")
#Run the Calculator....
Simp_Calc()
