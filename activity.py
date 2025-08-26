#Activity Two
# Parent Class
class Animal:
    def __init__(self, name):
        self.name = name

    def move(self):
        print(f"{self.name} is moving...")  # Default behavior


# Child Classes
class Dog(Animal):
    def move(self):
        print(f"{self.name} is running on the ground!")

class Bird(Animal):
    def move(self):
        print(f"{self.name} is flying in the sky!")

class Fish(Animal):
    def move(self):
        print(f"{self.name} is swimming in the water!")

class Snake(Animal):
    def move(self):
        print(f"{self.name} is slithering quietly!")


# Create objects
a1 = Dog("Bosco")
a2 = Bird("Tweety")
a3 = Fish("Nemo")
a4 = Snake("Slither")

# Call the same method -> different results
animals = [a1, a2, a3, a4]

for a in animals:
    a.move()
