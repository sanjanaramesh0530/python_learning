class Animals:
    def __init__(self, name, is_alive):
        self.name = name
        self.is_alive = True

    def eat(self):
        print (f"{self.name} is eating.")

    def sleep(self):
        print (f"{self.name} is sleeping.")   

class Dog(Animals):
    def sound(self):
        print (f"{self.name} is barking.")

class Cat(Animals):
    pass

dog = Dog("ronald", True)
cat = Cat("tom", True)

print(dog.name)
print(cat.name)
dog.sound()
cat.sleep()