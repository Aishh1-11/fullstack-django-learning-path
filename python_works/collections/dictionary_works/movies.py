
movie = {
    "id" : 1,
    "title" : "Kanthara",
    "language" : "Kannada",
    "runtime" : 120,
    "genre" : "action"
}

for v in movie.values():
    print(v)

print(movie.get("language"))

for k,v in movie.items():
    print(k,v)

# movie["runtime"] = 150
# print(movie)

# movie.update(runtime=150)
# print(movie)

movie.update(runtime = 160,director = "Rishab shetty")
print(movie)