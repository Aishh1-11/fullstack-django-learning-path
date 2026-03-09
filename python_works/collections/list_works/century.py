years = [1899,1900,2000,2021,2022,2023,1991,1992]

century_years = []

non_century = []

for year in years :
    if year%100 ==0:
        century_years.append(year)
    else:
        non_century.append(year)



century_years.sort()
non_century.sort()

print("Century Years =",century_years,"Non century Years =",non_century)
