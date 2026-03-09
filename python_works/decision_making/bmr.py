gender = input("Enter Gender :")

age = int(input("Enter Age :"))

weight = int(input("Enter Weight in KG:"))

height_in_cm = int(input("Enter height in cm"))

activity_level = 1.2

"""
BMR = 

10 * weight(kg) + 6.25 * height(cm) - age(y) + 5(man)

10 * weight(kg) + 6.25 * height(cm) - age(y) - 161(woman)


"""

if gender == "female":

    bmr = 10 * weight + 6.25 * height_in_cm - age -161

elif gender == "male":

    bmr = 10 * weight + 6.25 * height_in_cm - age +5


calories = activity_level * bmr

print("Calories :",calories)

