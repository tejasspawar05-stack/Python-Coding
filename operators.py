# Combined Operators Demonstration

# Arithmetic Operators
a = 10
b = 3

addition = a + b  # 13
subtraction = a - b  # 7
multiplication = a * b  # 30
division = a / b  # 3.3333...
floor_division = a // b  # 3
modulus = a % b  # 1
exponentiation = a ** b  # 1000

# Comparison Operators
x = 5
y = 10

equal = (x == y)  # False
not_equal = (x != y)  # True
greater_than = (x > y)  # False
less_than = (x < y)  # True
greater_than_equal = (x >= y)  # False
less_than_equal = (x <= y)  # True

# Logical Operators
a = True
b = False

logical_and = a and b  # False
logical_or = a or b  # True
logical_not = not a  # False

# Bitwise Operators
x = 5  # (binary: 0101)
y = 3  # (binary: 0011)

bitwise_and = x & y  # 1 (binary: 0001)
bitwise_or = x | y  # 7 (binary: 0111)
bitwise_xor = x ^ y  # 6 (binary: 0110)
bitwise_not = ~x  # -6 (binary: 1010)
left_shift = x << 1  # 10 (binary: 1010)
right_shift = x >> 1  # 2 (binary: 0010)

# Assignment Operators
x = 5  # Assign
x += 2  # Add and assign (x = x + 2)
x -= 3  # Subtract and assign (x = x - 3)
x *= 2  # Multiply and assign (x = x * 2)
x /= 4  # Divide and assign (x = x / 4)

# Identity Operators
a = [1, 2, 3]
b = a
c = list(a)

is_same = (a is b)  # True
is_not_same = (a is not c)  # True

# Membership Operators
my_list = [1, 2, 3, 4, 5]

is_in = (3 in my_list)  # True
is_not_in = (6 not in my_list)  # True

# Print results
print("Arithmetic Operators:")
print(f"Addition: {addition}, Subtraction: {subtraction}, Multiplication: {multiplication}, Division: {division}, Floor Division: {floor_division}, Modulus: {modulus}, Exponentiation: {exponentiation}")

print("\nComparison Operators:")
print(f"Equal: {equal}, Not Equal: {not_equal}, Greater Than: {greater_than}, Less Than: {less_than}, Greater Than or Equal: {greater_than_equal}, Less Than or Equal: {less_than_equal}")

print("\nLogical Operators:")
print(f"Logical AND: {logical_and}, Logical OR: {logical_or}, Logical NOT: {logical_not}")

print("\nBitwise Operators:")
print(f"Bitwise AND: {bitwise_and}, Bitwise OR: {bitwise_or}, Bitwise XOR: {bitwise_xor}, Bitwise NOT: {bitwise_not}, Left Shift: {left_shift}, Right Shift: {right_shift}")

print("\nAssignment Operators:")
print(f"Final value of x after assignments: {x}")

print("\nIdentity Operators:")
print(f"Is Same: {is_same}, Is Not Same: {is_not_same}")

print("\nMembership Operators:")
print(f"Is In: {is_in}, Is Not In:{is_not_in}")
