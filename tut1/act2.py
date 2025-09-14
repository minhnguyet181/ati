# 1. GPA calculator
name = input("Enter your name: ")
math = float(input("Math score: "))
physics = float(input("Physics score: "))
chem = float(input("Chemistry score: "))
gpa = (math + physics + chem) / 3
print(f"{name}'s GPA:", round(gpa, 2))

# 2. Even or Odd
n = int(input("Enter an integer: "))
print("Even" if n % 2 == 0 else "Odd")

# 3. Classify score
score = float(input("Enter score: "))
if score >= 8.5:
    print("Excellent")
elif score >= 7:
    print("Good")
elif score >= 5:
    print("Average")
else:
    print("Fail")
