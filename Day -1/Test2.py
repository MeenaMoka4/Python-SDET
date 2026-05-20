age=21#integer
name="meena"#string
is_pass=True#boolean(bool)
subject=["Maths","Science","English"]#list
credit=(1,2,3)#tupple
mentors={"a","Maths"}#dictionary 
a=10
print(isinstance(a,int))   

######        Type Casting             #################
x="10"
print(type(x))
y=int(x)
print(type(y))

a=int(input("Enter first number"))
b=int(input("Enter second number"))
print(a+b)

x=10
y=10.5
print(type(x+y))#convert to float

a=input("Enter the number for a")
b=input("Enter the number for b")
c=input("Enter the number for c")
addition = ((a+b)+(a=c))
substraction =(a*b*c)+(a-b)
division = b/c
power=c**2
modulus=a%c

#comparison/ Realtional operator
greater= (a>b) = (b<a)
less = a<b
equal = a==b
not_equal = a!=b


#Logical operator
logical_and= (a>b) and  (b>c)
logical_or= (a<b)  or (b>c)
logical_not= not(a<b)

#output

print("addition",addition)
print("substracation",substracation)
print("division",division)
print("power",power)
print("modulus",modulus)

print("Greater than",greater)
print("Less than",less)
print("Equal",equal)

#logical Operator

print("logical_and",logical_and)
print("logical_or",logical_or)
print("logical_not",logical_not)