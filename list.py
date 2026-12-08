# Complete example
my_list = [1, 2, 3, 4, 5]
print("Initial list:", my_list)

# Accessing
print("First element:", my_list[0])
print("Last element:", my_list[-1])

# Modifying
my_list[2] = 10
print("List after modification:", my_list)
 
# Adding
my_list.append(6)
my_list.insert(1, 7)
my_list.extend([8, 9])
print("List after additions:", my_list)

# Removing
my_list.remove(10)
popped_element = my_list.pop()
del my_list[0]
print("List after removals:", my_list)

# Slicing
sub_list = my_list[1:4]
print("Sliced list:", sub_list)

# Length
print("Length of the list:", len(my_list))

# Sorting the list
my_list.sort()  # Sorts the list in ascending order
print("Sorted list:", my_list)

my_list.reverse()  # Reverses the list
print("Reversed list:",my_list)

# List comprehension
squared_list = [x**2 for x in range(5)]
print("List of squares from 0 to 4:",squared_list)
