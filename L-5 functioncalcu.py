def sum(num1,num2):
    print(num1+num2)
    
def difference(num1,num2):
    print(num1-num2)
    
def product(num1,num2):
    print(num1*num2)
    
def quotient(num1,num2):
    print(num1/num2)
    
num1=int(input("Enter a number"))
num2=int(input("Enter another number"))
operation=int(input("what operation do you want? press 1-addition, 2-subtraction, 3-multiplication, 4-division"))

if operation==1:
    sum(num1,num2)
elif operation==2:
    difference(num1,num2)
elif operation==3:
    product(num1,num2)
elif operation==4:
    quotient(num1,num2)
