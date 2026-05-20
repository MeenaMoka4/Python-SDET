class Dog():
    def sound(self):
        print("dog barks")
class Cat():
    def sound(self):
        print("Cat meow")
class Cow:
    def sound(self):
        print("cow mow")
animals=[Dog(),Cat(),Cow()]
for animal in animals:
    animal.sound()

    ###########################################################################

class chrome:
    def launch(self):
        print("Chrome is launched sucessfully")
class edge:
    def launch(self):
        print("Edge is launched sucessfully")
class firefox:
    def launch(self):
        print("Firefox is launched sucessfully")

softwares=[chrome(),edge(),firefox()]
for software in softwares:
    software.launch()


    #private encapsulation
    class data:
        __D="python"
        D1=data()
        print(D1.__D)#####33we cannot call D as it is private 