# Exercise 2 - P4: Last Digit and Number Without It
# Hint: use % and //

num = int(input("Enter an integer: "))

last_digit = num % 10
remaining = num // 10

print(f"Last digit: {last_digit}")
print(f"Number without last digit: {remaining}")
