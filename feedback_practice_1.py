
########################################------->>
## Personal ID Card
# name = "Aman"
# age = 19
# city = "Lucknow"
# color = "Blue"
# print(f"Name : {name} \nAge : {age} \nCity : {city} \nColor : {color}")

## Bill Calculator
# item_name = "Burger"
# price = 149.99
# qty = 3
# subtotal = price*qty
# gst = subtotal*18/100
# total = subtotal + gst
# print(f"Item : {item_name} \nPrice : {price} \nQty : {qty} \nSubtotal : {subtotal} \nGST(18%) : {gst} \nTotal : {total}")

## Circle Calculator
# radius = 7 
# pi = 3.14159
# area = pi*(radius**2)
# circumference = 2*pi*radius
# print(f"Radius : {radius} \nArea : {area} \nCircumference : {round(circumference,2)}")
# print(f"Radius : {radius} \nArea : {area} \nCircumference : {circumference:.2f}")

## Email Generator
# first_name = "Rahul"
# last_name = "Verma"
# year = 2024
# case1 = first_name[0:4].lower()
# case2 = last_name[-2:].lower()
# case3 = year % 100
# email = case1 + case2 + str(case3) + "@sitare.edu"
# print(f"Gernerated Email : {email}")

## String Analyzer
# text = "Hello, World! Welcome to Python"
# case1 = text.upper()
# case2 = text.lower()
# case3 = len(text)
# case4 = text.split()
# case5 = len(case4)
# case6 = case4[0]
# case7 = case4[4]
# print(f"Original : {text} \nUppercase : {case1} \nLowercase : {case2} \nLength : {case3} \nWord Count : {case5} \nFirst Word : {case6} \nLast Word : {case7}")

## Temperature Converter
# Cel = 37.5
# Fahren = Cel*9/5 + 32
# Kelv = Cel + 273.15
# print(f"37.5°C : {Fahren}°F \n37.5°C = {Kelv}°K") 

## Simple Interest Calculator
# P = 50000
# R = 8.5
# T = 3
# SI = P*R*T / 100
# total = P + SI
# print(f"Principal : ₹{P} \nRate : {R}% \nTime : {T}years \nInterest : ₹{SI} \nTotal Amt : ₹{total}")

## Receipt Formatter
# pen = 30
# notebook = 120
# eraser = 25
# total = pen + notebook + eraser
# print(f"Pen x3       ₹{pen} \nNotebook x2  ₹{notebook} \nEraser x5    ₹{eraser} \n------------------- \nTOTAL        ₹{total}")

## String Replacer
# sentence = "I like Java and Java is great"
# modified = sentence.replace("Java", "Python")
# word_count = modified.count("Python")
# print(f"Original : {sentence} \nModified : {modified} \nReplaced : {word_count}")

## number Breakdown
# number = 9876
# th = number // 1000
# hun = (number // 100) % 10
# tens = (number //10) % 10
# units = number % 10
# add = th + hun + tens + units 
# print(f"Number    : {number} \nThousands : {th} \nHundreds  : {hun} \nTens      : {tens} \nUnits     : {units} \nSum       : {add}")


## Data Type Converter
# value = "256"
# value1 = int(value)
# value2 = float(value1)
# value3 = bool(value2)
# value4 = str(value2)
# print(f"Original : {value}(type:str) \nTo int   : {value1}(type: int) \nTo float : {value2}(type: float) \nTo bool  : {value3}(type: bool) \nBack str : {value4}(type: str)")

## The Secret Code Generator 
# name = "Ravi Shankar"
# roll = 2024056
# branch = "electrical engineering"
# word = name.split()
# case1 = word[0][:2].upper()
# digit = str(roll)[-3:]
# word1 = branch.split()
# case2 = word1[1][5:7].upper()
# print(f"Code : {case1}-{digit}-{case2}-11")

## The Confusing Type Puzzle
# a = "5"
# b = 3
# c = float(b)
# d = str(b) + a
# e = int(a) + b
# f = bool(a)
# print(f"a = {a} | type: str \nb = {b} | type: int \nc = {c} | type: float \nd = {d} | type: str \ne = {e} | type: int \nf = {f} | type: bool")

## The Name Card Formatter
# data = " NAME:rahul kumar;ROLL:2024007;BRANCH:computer science;CGPA:8.75 "
# fix = data.split(";")
# name = fix[0].split(":")[1].title()
# roll = fix[1].split(":")[1].title()
# branch = fix[2].split(":")[1].title()
# cgpa = fix[3].split(":")[1].title()
# print(f"+-------------------------+ \n|Name   : {name}     |\n|Roll   : {roll}         |\n|Branch : {branch}|\n|CGPA   : {cgpa}           | \n+-------------------------+")