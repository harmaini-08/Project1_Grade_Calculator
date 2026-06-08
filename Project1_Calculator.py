total_marks=500

print("total_marks:", total_marks)
obtained_marks=float(input("enter obtained marks: "))
percentage=(obtained_marks/total_marks)*100
print("percentage=",percentage, "%")
#grade calculation
if percentage >=90:
    grade="A+"
elif percentage >=80:
    grade="A"
elif percentage >=70:
    grade="B"
elif percentage >=60:
    grade="C"
elif percentage >=50:
    grade="D"
else:
    grade="fail"
print("garde=",grade)                         