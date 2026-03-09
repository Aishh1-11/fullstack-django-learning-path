vehicle_num = int(input("enter the last 4 digits of vehicle num:"))

last_digit = vehicle_num % 10

print( last_digit%2==0 and last_digit>5 )

