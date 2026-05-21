# Ask the user to enter three numbers
num1 = int(input("Enter First Number: "))
num2 = int(input("Enter Second Number: "))
num3 = int(input("Enter Third Number: "))
num4 = int(input("Enter Fourth Numbers: "))
if num1==num2==num3==num4:
	print ("All numbers are Equal ", num1)
	
elif num1>=num2 and num1>=num3 and num1>=num4:
	print(num1, "is the largest number")
	
elif num2>=num1 and num2>=num3 and num2>=num4:
	print(num2, "is the largest number")

elif num3>=num1 and num3>=num2 and num3>=num4:
	print(num3, "is the largest number")
	
elif num4>=num1 and num4>=num2 and num4>=num3:
	print(num4, "is the largest number")

		
		
		
		
	