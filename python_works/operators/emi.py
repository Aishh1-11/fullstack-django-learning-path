loan_amount = int(input("Enter the Loan amount:"))

loan_tenure = int(input("Enter the loan tenure:"))

intrest_rate = int(input("Enter the intrest rate:"))

"""
EMI = P*R*(1+R)^n / (1+R)^n-1

p = Loan amount
R = Monthlyy intrest rate (annul rate / (12*100))
n = loan tenure in months 

"""

p = loan_amount

r = intrest_rate/(12*100)

n = loan_tenure*12

emi = (p*r*(1+r)**n)/ ((1+r)**n-1)

print("EMI is ",emi)

total_payable_amount=emi*n
total_intrest=total_payable_amount-p

print("Total payable amount:", total_payable_amount)

print("Total intrest:", total_intrest)