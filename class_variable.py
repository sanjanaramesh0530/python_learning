class Student:
    class_year = 2024  # Class variable shared by all instances
    num_students = 0  
    def __init__(self, name, age, house):
        self.name = name  # Instance variable unique to each instance
        self.age = age    # Instance variable unique to each instance
        self.house = house  # Instance variable unique to each instance
        Student.num_students += 1

student1 = Student("Harry", 17, "Gryffindor")  
student2 = Student("Hermione", 17, "Gryffindor")
student3 = Student("Ron", 17, "Gryffindor")
student4 = Student("Draco", 17, "Slytherin")
student5 = Student("lavender", 17, "gryffindor")  

print(student1.name, student2.age, student3.house, student4.class_year)
print("Total number of students:", Student.num_students)