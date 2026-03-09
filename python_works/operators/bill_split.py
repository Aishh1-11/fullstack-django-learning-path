bill_amount=int(input("Enter The Bill:"))

tip_amount=int(input("Enter Tip amount:"))

head_count=int(input("Enter head count:"))

gst_amount=(5/100)*bill_amount


print("The individal spilit is ",(gst_amount+tip_amount)/head_count )

