shirts = [
  { "id": 1, "title": "Classic White Shirt", "brand": "Allen Solly", "price": 1499, "sizes": ["S", "M", "L", "XL"] },
  { "id": 2, "title": "Slim Fit Denim Shirt", "brand": "Levi's", "price": 2299, "sizes": ["M", "L", "XL"] },
  { "id": 3, "title": "Casual Checked Shirt", "brand": "U.S. Polo Assn.", "price": 1799, "sizes": ["S", "M", "L"] },
  { "id": 4, "title": "Formal Blue Shirt", "brand": "Van Heusen", "price": 1999, "sizes": ["M", "L", "XL", "XXL"] },
  { "id": 5, "title": "Printed Cotton Shirt", "brand": "Flying Machine", "price": 1299, "sizes": ["S", "M", "L"] },
  { "id": 6, "title": "Black Party Shirt", "brand": "Peter England", "price": 1599, "sizes": ["M", "L", "XL"] },
  { "id": 7, "title": "Linen Striped Shirt", "brand": "Raymond", "price": 2499, "sizes": ["S", "M", "L", "XL"] },
  { "id": 8, "title": "Half Sleeve Polo Shirt", "brand": "Tommy Hilfiger", "price": 2699, "sizes": ["M", "L"] },
  { "id": 9, "title": "Checked Flannel Shirt", "brand": "H&M", "price": 1399, "sizes": ["S", "M", "L", "XL"] },
  { "id": 10, "title": "Casual Printed Shirt", "brand": "Zara", "price": 1899, "sizes": ["S", "M", "L", "XL"] }
]

# display all shirt title
all_titles = [s.get("title") for s in shirts]
print(all_titles)


# display all shirt sizes

all_sizes = { size for s in shirts for size in s.get("sizes")}
print(all_sizes)


# display shirts with price >1500

size_gt_1500 = { s.get("title") for s in shirts if s.get("price")>1500}
print(size_gt_1500)


# display shirts available in size S

small_shirts = [ s.get("title") for s in shirts if "S" in s.get("sizes")]
print(small_shirts)


# display brands where price greater than 1500 and size not available in Xl

shirt_gt_1500_xl = [ s.get("brand") for s in shirts if s.get("price") > 1500 and "XL" not in s.get("sizes")]
print(shirt_gt_1500_xl)

# displya most costly shirt

max_price = max([s.get("price") for s in shirts ])
print(max_price)
costly_shirt = [ s.get("title") for s in shirts if s.get("price") == max_price]
print(costly_shirt)


# which size have most shirts available

all_sizes = [ size for s in shirts for size in s.get("sizes")]

size_count = { size:all_sizes.count(size) for size in all_sizes}
print(size_count)

# display sizes along with count options  