# BMI Calculation

"""
under weight
Normal weight
over weight
Obese

BMI = Weight in kg / height in m ^ 2
"""

height_in_cm = int(input("Enter height in cm:"))

weight_in_kg = int(input("Enter weight in kg:"))

height_in_m = height_in_cm/100

bmi = weight_in_kg / (height_in_m**2)

bmi = round(bmi)

print("BMI:",bmi)

if bmi >= 30 :
    print("Obese")

elif bmi >= 25 :
    print("Over weight")

elif bmi > 20 :
    print("Normal weight")

else :
    print("Under weight")