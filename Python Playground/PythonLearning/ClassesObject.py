class Dog:
    species = "Caremal"

    def __init__(self, name,age):
        self.name = name
        self.age = age
    def calling(self, cal=8421413654):
        print("calling" + cal)
dog1.calling()
dog1=Dog("labra", 4)
print(dog1.name)
print(dog1.age)


