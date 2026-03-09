text = "python has more than 3 frameworks 1 django 2 flask >@"

vowels = "aeiou"
vow_count = 0
alpha_count = 0
dig_count = 0

for ch in text :
    if ch.isdigit():
        dig_count += 1

    elif ch.isalpha():
        alpha_count += 1

        if ch in vowels:
            vow_count += 1

cons_count = alpha_count - vow_count

print("Aphabet count =",alpha_count, "Digit count = ",dig_count, "Consonant count =", cons_count,"Vowel count=",vow_count)

