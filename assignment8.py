age_list=[24,25,26,27,28]

name_list=["Aswathy","Divya","Madhav","Revathy","Vajra"]

name_list.append("Yazhini")

age_list.insert(2,30)

name_list.remove("Yazhini")

age_list.pop(5)

age_list.extend([29,30,26])

age_list.sort(reverse=True)
print(age_list)

print("maximum age:",max(age_list))

print("minimum age:",min(age_list))

print("sum of age:",sum(age_list))

print("first element:",name_list[0])

print("Last element:",name_list[-1])

print(name_list[2:5])

print(name_list[::-1])

student_marks={
"Aarav":90, "Aditi":85,"Maanav":70,"Vinu":65,"Veena":95}

print("Veena Marks:",student_marks["Veena"])

student_marks["Janani"] = 80

student_marks.update({"Aditi":82})

print(student_marks.keys())

print(student_marks.values())

print(student_marks.items())

my_set={'a','e','i','o','u','a','a','i'}

print(my_set)

set1={1, 3, 5, 7, 9}

Set2={2, 3, 5, 8, 10}

print(set1.union(Set2))

print(set1.intersection(Set2))

score = int(input("enter your score (0 to 10):"))

if score >7: print("Above Average - Excellent performance! Keep it up.")
elif score >=4:
    print("Average - Good effort! Keep practicing, there's room for improvement")
else:print("Below Average - Need to Improve your performance, consistent practice will lead to better results")

