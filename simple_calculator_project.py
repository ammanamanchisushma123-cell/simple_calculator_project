num1 = int(input())
num2 = int(input())
operator = input("give operator: ")

if operator == "+":
    print(f"addition of the value:{num1+num2}")
elif operator == "-":
    print(f"subtraction of the value:{num1-num2}")
elif operator == "*":
    print(f"multiplication of the value:{num1*num2}")
elif operator == "/":
    print(f"division of the value:{num1/num2}")
else:
    print("invalid")



