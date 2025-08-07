# Voting Eligibility

n = int(input("Enter the number"))
if n >= 18:
  print("you are eligible for voting")
elif n < 18:
  print("you are not eligible for voting")
else:
  print("your entry is wrong")

# Generation checking

age = int(input("Enter your age"))

if age < 13:
  print("You are child")
elif age < 20:
  print("You are a Teen")
elif age < 60:
  print("You are an Adult")
else:
  print("You are a Senior")

# Choice of add, sub,multi and divide

print("1. Add")
print("2. Substraction")
print("3. Multiple")
print("4. Divide")

choice = int(input("Enter your choice"))
if choice ==1:
  print("Addition Selected")
elif choice ==2:
  print("Substraction Selected")
elif choice ==3:
  print("Multiple Selected")
elif choice ==4:
  print("Divide Selected")
else:
  print("Invalid Choice")

# Number is zero,positive and negative
            

num = int(input("Enter the number"))
if num ==0:
  print("Number is zero")
elif num % 2 ==0:
  print("Number is even")
else:
  print("Number is odd")

num = int (input("Enter the nuber"))
if num >0:
  print("Number is positive")
elif num <0:
  print("Number is negative")
else:
  print("Number is zero")