

# Define the class that will create student info

class Student:

    def __init__(self, name, age, gender, weight):

        # Store the name inside this student object
        self.name = name

        self.age = age

        self.gender = gender
        self.weight = weight

    


    def intro(self):

        print("My name is",self.name)

    def age(self):
        print(f"I am {self.age} years old ")


student1 = Student("John", 19, "Male")
student2  = Student("Jenny", 29, "Female")

student2.intro()
student2.age()
