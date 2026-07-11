numyay1 = int(input("please enter the first number "))
numyay2 = int(input("please enter the second number "))
print("please select the operation")
print("1. addition")
print("2. subtraction")
print("3. multiplication")
print("4. division")
choice = input("enter here: ")


def addition(mumyay1 , mumyay2):
    return mumyay1 + mumyay2
def subtraction(mumyay1 , mumyay2):
    return mumyay1 - mumyay2
def multiplication(mumyay1 , mumyay2):
    return mumyay1 * mumyay2
def division(mumyay1 , mumyay2):
    return mumyay1 / mumyay2

if choice == "1":
    print(numyay1,"+",numyay2,"=",addition(numyay1,numyay2))
elif choice == "2":
    print(numyay1,"-",numyay2,"=",subtraction(numyay1,numyay2))
elif choice == "3":
    print(numyay1,"*",numyay2,"=",multiplication(numyay1,numyay2))
elif choice == "4":
    print(numyay1,"/",numyay2,"=",division(numyay1,numyay2))
else:
    print(" you loki dumb read the code")