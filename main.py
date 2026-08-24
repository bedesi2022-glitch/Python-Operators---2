print( "=== SMART SCHOOL DAY PLANNER ===")
print("Answer 3 questions and I will pick your day!\n")
day      = input("What day is it (Monday to Sunday): ").strip().capitalize() 
weather  = input("What is the weather (Sunny / Rainy / Cloudy): ").strip().lower()
homework = input("Is your homework done (yes / no): ").strip().lower()
print()
print(f"=== Your Plan For {day} === ")
print("-"*35)
if day in ("Saturday" , "Sunday"):
    print("day type     : Weekend - Enjoy your free time!")
elif day == "Monday":
     print("day type     : First day of the week.pack your weekly planner.")
elif day == "Friday":
     print("day type     : Last school day.Return your library books today.")
elif day == ("Tuesday" , "Wednesday " , "Thursday"):
     print("day type     : Regular school day.Stay focused! ")
else:
     print("day type     : Day not recognised.Please check the spelling.")
if weather == "Sunny" and homework == "Yes":
     print("After school: Head to the park - great weather and homework is done!")
if weather == "Rainy" or weather == "Cloudy":
     print("Weather tip : Pack your umbrella - it may get wet outside.")
if not (homework == "yes"):
     print("Homework   : not done yet.Finish it before going out!")
if weather == "Rainy" and not (homework == "yes"):
     print("Best plan   :Stay in, finish homework, then watch your favourite show.")
elif weather == "Sunny" and homework == "yes" and not (day in("Saturday" , "Sunday")):
     print("Best plan  :All set for a great school day - you are prepared!")
elif day in ("Saturday" , "Sunday") and weather == "Sunny":
     print("Best plan   :perfect weekend weather - head outside and have fun!")
else:
     print("Best plan  :Tke one step at a time - you have got this!")

print()
print("Plan complete have a wonderful day!")