class Dog():
    name = ""
    age = 2
    breed = "Golden Retriever"

    def __init__(self):
        print("Dogs come in many different breeds.")

    def change_details(self):
        self.name = input("Please enter the name of your dog")
        self.age = int(input("Please enter the age of the dog: "))
        self.breed = input("Please enter the breed of the dog")

    def bark(self):
        print("Woof! Woof!")

    def print_details(self):
        print(self.name)
        print(self.age)
        print(self.breed)

obj1 = Dog()
obj1.change_details()
obj1.print_details()
obj1.bark()
    