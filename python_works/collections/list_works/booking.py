orders=["bms","bms","bms","ptm","ptm","ptm","wkn","wkn","wkn","bms","ptm"]

total_tickt_sold = len(orders)
bms_count = 0
ptm_count = 0
wkn_count = 0

for od in orders :

    if od =="bms":
        bms_count += 1

    elif od == "ptm":
        ptm_count += 1

    elif od == "wkn":
        wkn_count += 1

max(bms_count,ptm_count ,wkn_count )



print("Total ticket sold :",total_tickt_sold)
print("Maximum tickets sold :",)






