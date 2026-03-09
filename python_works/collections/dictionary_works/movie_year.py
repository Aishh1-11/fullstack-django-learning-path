movies = {"lokha":2025,"kanthara":2025,"hridayapoorvam":2025,"golam":2024,"gaganchari":2024}
 #{2025 : [lokha,kanthara,hridaya poorvam], 2024:[golam,gaganchari]}

year_wise ={}

for m,y in movies.items():

    if y in year_wise:

        year_wise[y] += [m]

    else:

        year_wise[y] = [m]


print(year_wise)
        


