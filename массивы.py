Monday=["0_0","Arabic 2x","Literasy","Siences","Art","English 2x"]
Answer=input("In what lesson are you interested?    \n")
Neznay="You dont have this lesson today"
print (Monday[int(Answer)])
for Lesson in Monday:
    if Lesson=="Art":
        Neznay=("At this day you will have Art")
print(Neznay)
Monday.append("math")
print(Monday)