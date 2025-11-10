class Animal:
    def __init__(self,name):
        self.name = name
    def speak(self):
        pass
class Mammal(Animal):
    def give_birth(self):
        return f"{self.name} is giving birth "
class Bird(Animal):
    def lays(self):
        return f"{self.name} is laying eggs "
class Platyus(Mammal,Bird):
    def speak(self):
        return f"{self.name} Says Quak Quak "

obj = Platyus("Perry")

print(obj.speak())
print(obj.give_birth())
print(obj.lays())