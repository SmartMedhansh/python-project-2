
# PART 1
import keyword

# PART 2
person_name = input("Enter your name: ")
goal_name = input("Enter one skill you want to get better at: ")
target_month = input("Enter the month you want to reach it by: ")

# PART 3
daily_minutes = 30

# PART 4
print("\nMY PERSONAL GOAL PLAN\n")

# PART 5
print("Name:", person_name)
print("Goal:", goal_name)
print("Target month:", target_month)
print("Daily practice:", daily_minutes, "minutes")

# PART 6
print("Status:", end=" ")
print("Not started")
print("Reminder:", end=" - ")
print("Practise every day!")

# PART 7
print("In one sentence:")
print(person_name, "wants to get better at", goal_name, "by", target_month,
      "and will practise", daily_minutes, "minutes every day.")
print(keyword.kwlist)
```