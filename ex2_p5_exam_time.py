# Exercise 2 - P5: Exam Time (Minutes to Hours and Minutes)
# Example: 135 -> 2 h 15 min

total_minutes = int(input("Enter time in minutes: "))

hours = total_minutes // 60
minutes = total_minutes % 60

print(f"{hours} h {minutes} min")
