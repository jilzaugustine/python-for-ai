#This is an example of polymorphiosm as same method name but different functionality.
#this is also an example of method overriding

class generic:
    def __init__(self,name):
        self.name=name
    def make_sound(self):
        return f"{self.name} makes generic sound"

animal=generic("something")
print(animal.make_sound())


class Dog(generic):
    def make_sound(self):
        return f"{self.name} makes woof sound"
    
class Cat(generic):
    def make_sound(self):
        return f"{self.name} makes meow sound"

Dog1=Dog("julie")
Cat1=Cat("Taz")
print(Dog1.make_sound())
print(Cat1.make_sound())