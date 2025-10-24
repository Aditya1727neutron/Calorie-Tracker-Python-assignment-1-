# ADITYA YADAV
# Date: 24 Oct 2025
# Project: Daily Calorie Tracker

print("Welcome to Daily Calorie Tracker! We will help you to measure your daily calorie consumption.")

meal1 = input("Enter first meal name: ")
cal1 = int(input("Enter calories for " + meal1 + ": "))

meal2 = input("Enter second meal name: ")
cal2 = int(input("Enter calories for " + meal2 + ": "))

meal3 = input("Enter third meal name: ")
cal3 = int(input("Enter calories for " + meal3 + ": "))

cal_list = [cal1, cal2, cal3]
total_calorie= sum(cal_list)
avg_cal = total_calorie / 3

daily_limit = float(input("Enter the daily limit for calorie intake: "))

if total_calorie > daily_limit:
    print("\nOops! You exceed today's calorie limit.")
else:
    print("\nAmazing job! Your discipline really paid off — you are within designated calories")

print("\nCalorie Summary:-\n")
print(meal1 + ":  " + str(cal1) + "\n")
print(meal2 + ":  " + str(cal2) + "\n")
print(meal3 + ":  " + str(cal3) + "\n")
print("Total: " + str(total_calorie))
print("Average: " + str(avg_cal))
