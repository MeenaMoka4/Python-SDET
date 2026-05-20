###########No return value

def add(a,b):
    print(a+b)
result=add(5,10)
print(result)


#####3Function return multiple value
def student():
    return "Meena",29
name,age=student()
print(name)
print(age)

#type hint(return type hint)
def add (a:int,b:int):
    return a+b
x=add(6,7)
print(x)

#Nested function
def outer():
    print("Outer Function")
    def inner():
        print("Inner function")
    inner()
outer()

#Keyword arguments


def student(name,age):
    print(name,age)
student(name="ABC",age=22)# we can write like below line
student("Meena",25)


#*args
def log_failures(*test_ids):
    for tid in test_ids:
        print(f"Test {tid} failed")
log_failures(101,102,103,104)

#**Kwargs

def run_tests(*tags,**filters):
    print(f"Tags:{tags}")
    print(f"Filters:{filters}")
run_tests("Smoke",
          "regration",
          env="prod",
          priority="high"
          )

#Lambda Expression
# logs=[
#     {'time':12.3,'msg':'ek'},
#     {'time':12.3,'msg':'fail'}
#     ]
# sorted_log=sorted(logs,keys=lambda x:x['time'])

add=lambda a,b:a+b
print(add(2,3))


