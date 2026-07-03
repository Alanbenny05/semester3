my_tuple = (10, "Alan", 3.14, True, "python", 50)

print("Original tuple:")
print(my_tuple)

print("\nTuple Slicing:")
print("First 3 elements:", my_tuple[0:3])
print("Element from index 2 to 4:", my_tuple[2:5])
print("Last 2 elements:", my_tuple[-2:])

print("\nIterating through the tuple:")
for item in my_tuple:
    print(item)

packed_tuple = (100, "Hello", 5.5)
print("\nPacked tuple:")
print(packed_tuple)

a, b, c = packed_tuple
print("\nTuple Unpacking:")
print("a =", a)
print("b =", b)
print("c =", c)