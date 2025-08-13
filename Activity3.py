h=float(input("Enter your height:"))
w=float(input("Enter your weight:"))

bmi=w/(h/100)**2
print("Here is your bmi:")
if bmi<=25:
    print("You are under wieght")
elif bmi<=30:
    print("You are healthy")
elif bmi<=40:
    print("You are over weight")
elif bmi<=50:
    print("You are obese")
elif bmi<=60:
    print("You are severly obese")
else:
    print("Please see a Doctor")