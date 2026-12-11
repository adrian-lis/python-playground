# Adding elements to list #

numbers = [10, 20, 30, 1]
print(f"\nList before adding elements: {numbers}\n")

# Add one element at the end of the list
numbers.append(67)
print(f"List after adding element at the end of list: {numbers}\n")

# Insert at a specific position
numbers.insert(3, 420)
print(f"List after adding element at exact index: {numbers}\n")

# Change element at exact index
numbers[1] = "number"
print(f"List after changing '20' for 'number' by index: {numbers}")


print("\n" + "-" * 70 + "\n")

# Removing elemets from list #

fruits = ["banana", "apple", "potato"]
print(f"List before deleting elements: {fruits}\n")

# Remove exact item from list
fruits.remove("potato")
print(f"Deleate 'potato' from list: {fruits}\n")

# Remove element at exact index
del fruits[1]
print(f"Deleate element by index '1': {fruits}\n")

# Remove whole list
fruits.clear()
print(f"Fruits cleared list: {fruits}")

print("\n" + "-" * 70 + "\n")

# Modifying elements while walking through a list #
digits = [1, 2, 3, 4, 7, 8, 9]

print(f"List before multiplying by '2': {digits}\n")

for i in range(len(digits)):
    digits[i] = digits[i] * 2

print(f"List after multiplying by '2': {digits}")

print("\n" + "-" * 70 + "\n")

# Modifying elements while walking through a list and changing numbers that are smaller than '0' to '0'
intigers = [10, -5, 20, -3, 30]

print(f"List before change negative numbers to '0': {intigers}")

for i in range(len(intigers)):
    if intigers[i] < 0:
        intigers[i] = 0

print(f"\nintigers list after change negative numbers to '0': {intigers}")

print("\n" + "-" * 70)
