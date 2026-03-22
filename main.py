class Student():
    # properties / attributes
    name = ""
    age = 12
    schoolclass = "6th A"
    house = "Sapphire"
    classteacher = "Poonam Ma'am"

    #constructer
    def __init__(self):
        print("Making a new student")

    #Another Function
    def change_details(self):
        #print("Please enter your age: ")
        self.age = int(input("Please enter your age: "))
        #print("Please enter the name of the student")
        self.name = input("Please enter the name of the student")

    #Another Function
    def show_Details(self):
        print("The details of student are:")
        print(self.name)
        print(self.age)
        print(self.schoolclass)
        print(self.house)
        print(self.classteacher)

#Student class definition is over
#Making 2 objects / instances of Student class
obj1 = Student()
obj1.change_details()
obj1.show_Details()

obj2 = Student()
obj2.change_details()
obj2.show_Details()