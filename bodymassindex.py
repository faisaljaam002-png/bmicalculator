#assignment
a=float(input("Enter Your Weight In Kg: "))
b=float(input("Enter Your Height in meter: "))

bmi=a/(b**2)
print("Your bmi is: ",bmi)

if bmi <= 18.5:
    print("your are underweight.") 
elif bmi <= 25:
    print("Your are normal.")
elif bmi <= 30:
    print("Your are overweight.")
else:
    print("You are obese.")

c=int(input("Enter your age: "))

if bmi>=40 and c>=40:
    print("You are unfit.")
else:
    print("You are fit.")

