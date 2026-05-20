def a(name):
    print(name*name)

print(a(5))

def cal(x):
    return(x*x)
r=cal(5)
print("Result:",r)

def a(name):
    print(name)
print(a("Meena"))

def a(name):
    return name
print(a("Meena"))


##################Functional Programming###################

############map()##############
marks=[40,50,60,70]
percentage =list(map(lambda x : x/100,marks))
print(percentage)

####################filter()############

salary=[50000,67000,78000,45000,90000,55000]
highest_sal=(list(filter(lambda x:x>=70000,salary)))
highest_sal1=sorted(list(filter(lambda x:x>=70000,salary)))

print(highest_sal,highest_sal1)

#############reduce#################
from functools import reduce
salary=[10000,20000,450000,560000,15000]
total=reduce(lambda a,b:a+b,salary)
print(total)


######list comprihensions#
number=[1,2,3,4,5]
square=[]
for n in number:
    square.append(n*n)
print(square)

#########or we can write like this######
numbers=[1,2,3,4,5]
square=[n*n for n in number]
print(square)

############for even no####
numbers=[1,2,3,4,5]
even_no=[x for x in number if x%2==0]
print(even_no)


#############nested list comphrehensions########
matrix=[[1,2],
        [3,4],
        [5,6],
        [7,8]]
flate =[num for row in matrix for num in row]
print(flate)


##############handsonexample for functional programming#################
users=[
    {"name":"john","active":True},
    {"name":"Sam","active":False},
    {"name":"Alice","active":True},
    {"name":"jarad","active":False}
]

active_users=[
    user["name"] for user in users if user["active"]
]
print(active_users)