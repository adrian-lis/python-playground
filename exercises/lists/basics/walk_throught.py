fruits = ["bannana", "apple", "orange", "carrot"]

print()

# Basic loop for printing every item in list
for fruit in fruits:
    print(fruit)

print()

# Indexes and range loop
for i in range(len(fruits)):
    print(fruits[i])

print()

# enumerate loop
# This is especially useful when you need both the index and the value
for index, fruit in enumerate(fruits):
    print(index, fruit)
