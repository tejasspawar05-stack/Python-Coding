#creating strings
name="Anjana Sarkar"
point="Good Things Take Time."
#accessing characters
print("First character of name:",name[0])
print("Last character of name:",name[-1])
print("First character of point:",point[0])
print("Last character of point:",point[-1])
#string slicing
print("Slicing string (10:15):",name[10:15])
#string concatenation
msg="Listen! "+name+" point is "+point+"."
print("Concatenated string:",msg)
#String formatting
formatted_msg=f"{name} Listen! {point}"
print("Formatted string:",formatted_msg)
#string methods
print("Uppercase point:",point.upper())
print("Lowercase point:",point.lower())
print("Replaced point:",point.replace("Things","Result"))
print("Occurence of T in point:",point.count("T"))
print("Index of 'Th' in point:",point.find("Th"))
print("Point ends with 'e.':",point.endswith("e."))
#iterating through string
print("Characters in name:")
for char in name:
   print("char")
