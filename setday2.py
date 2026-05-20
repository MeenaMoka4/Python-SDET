#create
student={"Meena","Gohith","suresh","Babu"}

#read

for s in student:
    print(s)

#updating
student.add("Ram")
print(student)
student.update(["Babu","Subu"])
print(student)

#deleting
student.remove("Subu")
print(student)
student.pop()
student.clear()


######################################################################
a={1,2,3}
b={3,4,5}

#union opeartion
print(a|b)#Combine with uniqe values or removes duplicate values

#Intersection
print(a&b)# shows only common value

#difference
print(a-b)

#symmetric difference
print(a^b)

#spread
s=(*a,*b)
print(s)

#spread opeartor with removal duplicate value
#spread
s=(*a| *b)
print(s)
