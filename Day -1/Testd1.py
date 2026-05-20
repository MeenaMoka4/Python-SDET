#memory management
a=[1,2]
b=a
#1,2 list is having two references
del a # still b is having same refernce of a 

#garbage collection
x=100
del x  # no more refernce value ,python free the memory automatically
#deleting all the refernce and objects are called garbage collector
x=10
x=30
#x value is later operated with the new value and the 10 is cleared
p=200
print(id(p)) # address of the variable