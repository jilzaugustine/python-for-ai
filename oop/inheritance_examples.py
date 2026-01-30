class Animals:
    def __init__(self,name):
        self.name=name
    def sleep(self):
        return f"{self.name} can sleep"
    def eat(self):
        return f"{self.name} can sleep"

class Dog(Animals):
    def __init__(self, name,breed):
        super().__init__(name)
        self.name=name
        self.breed=breed
    def bark(self):
        return f"{self.name} the {self.breed} breed can bark"
my_dog=Dog("Julie")
print(my_dog.bark())
    
