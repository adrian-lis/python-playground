# Get user input
orginal_user_input = input(str("Enter word for character count: ")).replace(" ", "")

# Convert string to list of chars
user_input = list(orginal_user_input)

# Sort List
user_input.sort()
counter = 1

for i in range(len(user_input) - 1):
    if user_input[i] == user_input[i + 1]:
        counter = counter + 1
    else:
        print(f"{user_input[i]} -> {counter}")
        counter = 1
print(f"{user_input[-1]} -> {counter}")
