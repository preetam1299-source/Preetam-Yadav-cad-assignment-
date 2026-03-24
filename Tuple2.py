# Tuple create
t = (1, 2, 3, 4, 5)

# Loop use
for i in t:
    print(i)

# Tuple to list (modify karne ke liye)
lst = list(t)
lst.append(6)

# List ko wapas tuple me convert
t = tuple(lst)

print("Updated Tuple:", t)