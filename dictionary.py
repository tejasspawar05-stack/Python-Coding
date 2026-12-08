# Combined Dictionary Example

# Creating a dictionary
person = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}

# Accessing values
print("Initial Dictionary:")
print("Name:", person["name"])
print("Age:", person["age"])
print("City:", person["city"])

# Adding a new key-value pair
person["email"] = "alice@example.com"
print("\nAfter adding email:")
print(person)

# Updating an existing value
person["age"] = 31
print("\nAfter updating age:")
print(person)

# Removing a key-value pair using del
del person["city"]
print("\nAfter removing city:")
print(person)

# Removing a key-value pair using pop()
email = person.pop("email")
print("\nAfter popping email:")
print(person)
print("Popped email:", email)

# Iterating through the dictionary
print("\nIterating through the dictionary:")
for key, value in person.items():
    print(f"{key}: {value}")

# Checking for a key
if "name" in person:
    print("\nName exists in the dictionary.")
else:
    print("\nName does not exist in the dictionary.")

# Final message
print("\nDictionary demonstration completed.")
