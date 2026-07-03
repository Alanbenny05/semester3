student = {
    "id":1,
    "name":"John",
    "age":25,
    "course":"python",
}
print("Original dictionary:")
print(student)

print("\nAccessing elements:")
print("Name:",student["name"])
print("Age:",student["age"])

student["City"] = "Kottayam"
print("\nAfter adding a new element:")
print(student)

student["age"] = 27
print("\nAfter updating an existing element:")
print(student)

del student["course"]
print("\nAfter removing an element:")
print(student)

print("\nAll key-value pairs:")
for key, value in student.items():
    print(key, ":", value)