# Combined Flow Control Example

# Input a number from the user
number = int(input("Enter a number: "))

# Check if the number is positive, negative, or zero
if number > 0:
    print("The number is positive.")
elif number < 0:
    print("The number is negative.")
else:
    print("The number is zero.")

# Loop through numbers from 1 to the entered number
print("Odd numbers from 1 to", number)
for i in range(1, number + 1):
    if i % 2 == 0:
        continue  # Skip even numbers
    print(i)

# Using a while loop to count from 0 to 4
print("Counting from 0 to 4:")
count = 0
while count < 5:
    print("Count:", count)
    count += 1
    if count == 3:
        print("Count reached 3, exiting the loop.")
        break  # Exit the loop when count is 3

# Final message
print("Flow control demonstration completed.")