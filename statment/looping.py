#for,while

#for i in range(10):
#   print(i)

#for i in range(5,10):
#   print(i)

#for i in range(1,10,3):
#    print(i)

k = 1
while k == 1:
    a = int(input("enter number:"))
    b = int(input("enter number:"))
    c = input("enter choice [+,-,*,/] :")
    match(c):
        case '+':
            print(f"addtion is : {a+b}")
    
        case '-':
            print(f"substraction is : {a-b}")
        case '*':
            print(f"maltipcation is : {a*b}")
        case '/':
            print(f"division is : {a/b}")
        case _:
            print("invaild choice")
    k = int(input("entre 1  you want to continue or enter 0 if you want to exit :"))
