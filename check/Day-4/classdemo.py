class student:
    #constructor class
    #parameterized Constructor
    def __init__(self,name,age):
        self.name=name
        self.age=age
        

     #method
    def display(self):
        print(self.name)#Instance variable
        print(self.age)#Instance variable

s1=student("Meena",25)#trigerring the constructor by instantiating the class
print(s1.display)
