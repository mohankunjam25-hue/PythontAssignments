class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name} makes a sound")


class Dog(Animal):
    def speak(self):
        print(f"{self.name} says Woof!")


class Cat(Animal):
    def speak(self):
        print(f"{self.name} says Meow!")


# Creating objects
dog = Dog("Tommy")
cat = Cat("Kitty")

# Storing objects in a list
animals = [dog, cat]

# Looping through the list
for animal in animals:
    animal.speak()
