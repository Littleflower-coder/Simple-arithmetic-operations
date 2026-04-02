
def add(num1,num2):#function for addition
 result= num1 + num2
 print(f"{num1} + {num2} = {result}")

def minus(num1,num2):#function for subtraction
 result= num1 - num2
 print(f"{num1} - {num2} = {result}")

def multiply(num1,num2):#function for multiplication
 result= num1 * num2
 print(f"{num1} * {num2} = {result}")

def division(num1,num2):#function for division
 if num2 != 0:
    result= num1/num2#prints this result if num2 is not 0 
    print(f"{num1}/{num2}= {result}")
 else:
        print(f"Impossible input!!")

def main():#Starts main which runs program
 num1= int(input("Enter the first number: "))#takes user input, converts to int and stores the values
 num2= int(input("Enter the second number: "))
 add(num1,num2)#calls each function
 minus(num1,num2)
 multiply(num1,num2)
 division(num1,num2)

if __name__ == "__main__":
    main()#end main
