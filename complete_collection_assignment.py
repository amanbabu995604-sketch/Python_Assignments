##======= Lists ========

# #Q1
# subjects = ["Maths", "Physics"]
# subjects.append("Chemistry")
# subjects.append("Biology")
# print(subjects)

# #Q2
# subjects = ["Maths", "Physics"]
# electives = ["Art", "Music"]
# subjects.append(electives)
# print(subjects)
# print(len(subjects))
# subjects.pop()
# print(subjects)
# subjects.extend(electives)
# print(subjects)
# print(len(subjects))

# #Q3
# subjects = ["Maths", "Physics", "Chemistry"]
# subjects.insert(1,"Biology")
# subjects.insert(0,"English")
# subjects.insert(100,"Computer")
# print(subjects)

# #Q4
# marks = [85, 90, 78, 90, 88]
# marks.remove(90)
# print(marks)
# marks.remove(78)
# print(marks,  len(marks))

# #Q5
# subjects = ["Maths", "Physics", "Chemistry", "Biology"]
# last = subjects.pop()
# first = subjects.pop(0)
# middle = subjects.pop(1)
# print(last, first, middle)
# print(subjects, len(subjects))

# #Q6
# subjects = ["Maths", "Physics", "Chemistry"]
# a = subjects.copy()
# subjects.clear()
# print(subjects, len(subjects))
# print(a, len(a))

# #Q7
# a = ["Maths", "Physics"]
# b = a 
# c = a.copy()
# b.append("Chemistry")
# c.append("Biology")
# print(a)
# print(b)
# print(c)
# print(a is b, a is c)

# #Q8
# marks = [85, 90, 78, 90, 88, 90]
# a = marks.count(90)*100//len(marks)
# print(marks.count(90))
# print(marks.count(100))
# print(a)

# #Q9
# marks = [85, 90, 78, 90, 88, 90]
# print(marks.index(90))
# print(marks.index(90,2))
# print(marks.index(90,4))

# #Q10
# subjects = ["Maths", "Physics", "Chemistry"]
# print(subjects.reverse())
# print(subjects)
# print(subjects[::-1])

# #Q11
# marks = [85, 90, 78, 92, 88]
# marks.sort()
# print(marks)
# marks.reverse()
# print(marks)
# print(marks.sort()) #It has already done its task but under print the direct call it gives none.

# #Q12
# names = ["Priya", "aman", "Rahul", "neha", "Om"]
# names.sort()
# print(names)
# names.sort(key=str.lower)
# print(names)
# names.sort(key=len)
# print(names)

# #Q13
# marks = [85, 90, 78,92]
# marks1 = sorted(marks, reverse=True)
# print(marks1)
# print(marks)
# marks.sort(reverse=True)
# print(marks)

# #Q14
# subjects = ["Maths", "Physics"]
# subjects.append("Chemistry")
# subjects.insert(1,"Biology")
# subjects.extend(["English", "History"])
# subjects.remove("Physics")
# a =subjects.pop()
# b =subjects.pop(0)
# print(subjects)
# print(a,b, len(subjects))

# #Q15
# marks = [85,90,78,92,88]
# a = marks.copy()
# a.sort(reverse =True)
# print(a)
# print(marks)
# print(a[0:3],a.index(88))


####===== Tuples =========

# #Q16
# semesters = ("Fall", "Winter", "Spring","Summer")
# print(len(semesters), type(semesters))
# print(semesters[0], semesters[-1])
# print("Winter" in semesters , "Monsoon" in semesters)

# #Q17
# days = ("Mon", "Tue","Wed","Thu", "Fri", "Sat", "Sun")
# print(days[:3])
# print(days[-2:])
# print(days[2:5])
# print(days[::-1])
# print(days[::2])

# #Q18
# marks = (85, 90, 78, 90 ,88, 90)
# print(marks.count(90))
# print(marks.count(100))
# print(marks.count(90)*100//len(marks))

# #Q19
# marks = (85, 90, 78, 90 ,88, 90)
# print(marks.index(90))
# print(marks.index(90,2))
# print(marks.index(90,4))

# #Q20
# days = ("Mon", "Tue", "Wed")
# print(days + ("Thu", "Fri"))
# print(days*2)
# print(days + ("Sat",))
# print(len(days*3))

# #Q21
# x = ("Fall")
# y = ("Fall",)
# z = tuple("Fall")
# print(type(x), len(x))
# print(type(y), len(y))
# print(z, len(z)) # x is a string, y is a tuple in which comma with elements is important. and z here convertinto tuple also

# #Q22
# record = ("Aman", 20, "CSE", 8.7)
# name, age, branch, cgpa = record
# print(name, age, branch, cgpa)
# name, branch = branch, name
# print(name, branch)

# #Q23
# semesters = ("fall", "Winter", "Spring")
# lst = list(semesters)
# print(lst)
# lst[1] = "Autumn"
# lst.append("Summer")
# lst.remove("Spring")
# lst = tuple(lst)
# print(lst, len(lst))

# #Q25
# students = (("Aman", 88), ("Priya", 92), ("Rahul", 75))
# print(students[1][0], students[1][1])
# print(students[-1][1])
# a = students[:2] + (("Neha", 95),)
# print(a)
# print(len(a), a[2][1])

# #Q25
# marks = (85, 90, 78, 92, 88)
# print(min(marks), max(marks), sum(marks))
# print(round(sum(marks)/len(marks),2))
# print(sorted(marks))
# print(tuple(sorted(marks, reverse=True)))

# #Q26
# marks = (85, 90, 78, 85, 90)
# pairs = (("Aman", 88), ("Priya", 92))
# a = list(marks)
# a.append(95)
# print(tuple(a))
# print(sorted(set(marks)))
# print(dict(pairs))

# #Q27
# seats = {}
# seats[(1, "A")] = "Aman"
# seats[(1, "B")] = "Priya"
# seats[(2, "A")] = "Rahul"
# print(seats)
# print(seats[(1, "B")], len(seats))
# print(sorted(seats.keys()))


###============ Sets ===============

# #Q28
# classes = {"CS101", "CS102", "CS103", "CS101"}
# print(len(classes), type(classes))
# print("CS102" in classes, "CS104" not in classes)
# print(sorted(classes))

# #Q29
# classes = {"CS101", "CS102"}
# classes.add("CS103")
# classes.add("CS101")
# print(sorted(classes), len(classes))

# #Q30
# classes = {"CS101"}
# letters = set()
# classes.update(["CS101", "CS103"])
# classes.update({"CS104", "CS102"})
# print(sorted(classes), len(classes))
# letters.update("abc")
# print(sorted(letters))

# #Q31
# classes = {"CS101", "CS102", "CS103"}
# classes.remove("CS102")
# classes.discard("CS999")
# classes.discard("CS103")
# print(sorted(classes), len(classes))
# #classes.remove("CS999")
# #print(classes)  #this would a keyerror 

# #Q32
# nums = {1, 2, 3, 4, 5}
# taken = nums.pop()
# print(taken)
# print(sorted(nums), len(nums))
# # pop() an arbitrary item from a set!

# #Q33
# classes = {"CS101", "CS102", "CS103"}
# backup = classes.copy()
# classes.clear()
# print(classes , len(classes))
# print(sorted(backup), len(backup))

# #Q34
# a = {"CS101", "CS102"}
# alias = a
# duplicate = a.copy()
# alias.add("CS103")
# duplicate.add("CS999")
# print(sorted(alias))
# print(sorted(duplicate))
# print(a is alias, a is duplicate)

# #Q35
# morning = {"Aman", "Priya"}
# evening = {"Priya", "Karan"}
# print(sorted(morning.union(evening)))
# print(sorted(morning | evening))
# print(sorted(morning.union(["Neha", "Aman"])))
# print(sorted(morning))

# #Q36
# morning = {"Aman", "Priya", "Rahul"}
# evening = {"Priya", "Rahul", "Karan"}
# print(sorted(morning.intersection(evening)))
# print(sorted(morning & evening))
# print(len(sorted(morning & evening)))

# #Q37
# morning = {"Aman", "Priya", "Rahul"}
# evening = {"Priya", "Karan"}
# print(sorted(morning.difference(evening)))
# print(sorted(evening.difference(morning)))
# print(sorted(morning - evening), sorted(evening - morning))

# #Q38
# day1 = {"Aman", "Priya", "Rahul"}
# day2 = {"Priya", "Karan"}
# print(sorted(day1.symmetric_difference(day2)))
# print(sorted(day1 ^ day2))
# print(len(sorted(day1 ^ day2)))

# #Q39
# club = {"Aman", "Priya"}
# batch = {"Aman", "Priya", "Rahul", "Neha"}
# guest = {"Karan"}
# print(club.issubset(batch))
# print(batch.issuperset(club))
# print(club.isdisjoint(guest))
# print(club <= batch, batch >= club)

# #Q40
# a = {"CS101", "CS102"}
# b = {"CS102", "CS103"}
# merged = a.union(b)
# print(sorted(merged), sorted(a))
# a.update(b)
# print(sorted(a), len(a))

# #Q41
# enrolled = {"Aman", "Priya", "Rahul"}
# attended = {"Priya", "Rahul", "Karan"}
# enrolled.intersection_update(attended)
# print(sorted(enrolled), len(enrolled))
# print(sorted(attended))

# #Q42
# enrolled = {"Aman", "Priya", "Rahul"}
# dropped = {"Priya"}
# # enrolled.difference_update(dropped)
# print(enrolled - dropped)
# print(sorted(enrolled), len(enrolled))
# print(sorted(dropped))

#Q43
# day1 = {"Aman", "Priya", "Rahul",}
# day2 = {"Priya", "Karan"}
# # day1.symmetric_difference_update(day2)
# print(sorted(day1 ^ day2))
# print(sorted(day1), len(day1))
# print(sorted(day2), len(day2))

# #Q44
# rolls = [101, 105, 101, 107, 105, 109 ,101]
# distinct = set(rolls)
# print(len(distinct))
# print(len(rolls) - len(distinct))
# print(sorted(distinct))
# print(tuple(sorted(distinct)[0:3]))


# #Q45
# math_set = {"Aman", "Priya", "Rahul"}
# physics_set = {"Priya", "Rahul", "Karan"}
# chem_set = {"Priya", "Neha"}
# all_three = math_set & physics_set & chem_set
# print(sorted(all_three))
# all_students = math_set | physics_set | chem_set
# print(len(all_students),all_students)
# only_math = math_set - physics_set - chem_set
# only_physics = physics_set - math_set - chem_set
# only_chem = chem_set - math_set - physics_set
# exactly_one = only_math | only_physics | only_chem
# print(sorted(exactly_one))


####=========== Dictionaries =================


# #Q46
# student = {"name": "Aman", "roll_no": 101, "branch": "CSE"}
# print(list(student.keys()))
# print(list(student.values()))
# print(list(student.items()))
# print(student.items())

# #Q47
# student = {"name": "Aman", "branch": "CSE"}
# print(student.get("branch"))
# print(student.get("cgpa"))
# print(student.get("cgpa", "Not available"))
# print(student)
# print(len(student))

# #Q48
# student = {"name": "Aman", "cgpa": 8.7}
# print(student.setdefault("cgpa",0.0))
# print(student.setdefault("hostel","Block A"))
# print(student)
# #using setdefault(key, value) "cgpa" remains same but hostel gets added

# #Q49
# student = {"name": "Aman", "cgpa": 8.7}
# student.update({"cgpa": 9.1, "branch": "CSE"})
# print(student)
# student.update(hostel="Block A", cgpa=9.5)
# print(student, len(student))

# #Q50
# # student = {"name": "Aman", "roll_no": 101, "branch": "CSE"}
# # print(student.pop("roll_no"))
# # print(student.pop("cgpa","No such key"))
# # print(student, len(student))

# #Q51
# # student = {"name": "Aman", "roll_no": 101, "branch": "CSE"}
# # print(student.popitem())
# # print(student.popitem())
# # print(student, len(student))

# # #Q52
# # student = {"name": "Aman", "roll_no": 101}
# # backup = student.copy()
# # student.clear()
# # print(student, len(student))
# # print(backup, len(backup))

# #Q53
# # marks = {"Maths": 90, "Physics": 78}
# # alias = marks
# # duplicate = marks.copy()
# # alias["Chemistry"] = 92
# # duplicate["English"] = 85
# # print(marks)
# # print(duplicate)
# # print(marks is alias, marks is duplicate)

# #Q54
# # subjects = ["Maths", "Physics", "Chemistry"]
# # attendance = dict.fromkeys(subjects,0)
# # print(attendance)
# # print(dict.fromkeys(subjects), len(attendance))
# # print(list(attendance.keys()))

# #Q55
# shared = dict.fromkeys(["Aman","Priya"], [])
# print(shared)
# shared["Aman"].append(88) 
# print(shared)
# separate = {"Aman": [], "Priya": []}
# separate["Aman"].append(88)
# print(separate)
# ## using the fromkeys in shared, same value assign to all keywords but in separate we can assign the value individually to keyword.

# #Q56
# student = {"name": "Aman", "roll_no": 101}
# k = student.keys()
# v = student.values()
# print(list(k) , list(v))
# student.update(cgpa = 8.7)
# print(list(k), list(v))
# print(len(k))

# #Q57
# student = {"name": "Aman"}
# student.update({"roll_no": 101, "branch": "CSE"})
# student.setdefault("cgpa", 8.7)
# student.setdefault("branch", "ECE")
# removed = student.pop("roll_no")
# print(student)
# print(removed, len(student))
# print(list(student.keys()))
# print(list(student.values()))

# #Q58
# marks = {"Aman": [88, 92]}
# marks["Aman"].append(79)
# marks.setdefault("Priya", [95])
# print(marks)
# print(len(marks["Aman"]), sum(marks["Aman"]))
# print(marks.get("Rahul", []))

# #Q59
# records = [{"name": "Aman", "cgpa": 8.7}, {"name": "priya", "cgpa": 9.1}]
# print(records[1]["name"])
# records[0].update({"cgpa":8.9, "branch":"CSE"})
# print(records)
# records.append({"name":"Rahul", "cgpa": 7.5})
# print(records)
# print(len(records))
# print(records[2].get("branch", "Not Set"))

# #Q60
# subjects = ["Maths", "Physics","Chemistry"]
# register = dict.fromkeys(subjects, 0)
# register.update(Maths=42, Physics=38)
# register["chemistry"] = 45
# print(register)
# print(sum(register.values()))
# print(max(register, key=register.get))
# print(sorted(register.items()))
