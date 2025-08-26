#Defining a class
class Student:
    #Attributes
    def __init__(self, name, age, student_id):
        self.name = name
        self.age = age
        self.student_id = student_id

    #Method to display student details
    def display(self):
        print(f"Name: {self.name}, Age: {self.age}, Student ID: {self.student_id}")
        
  #Creating a child class
class PrimaryStudent(Student):
      def __init__(self, name, age, student_id, grade):
          super().__init__(name, age, student_id)
          self.grade = grade

      #Polymorphism
      def display(self):
          super().display()
          print(f"Grade: {self.grade}")
class HighSchoolStudent(Student):
    def __init__(self, name, age, student_id, grade, major):
        super().__init__(name, age, student_id)
        self.grade = grade
        self.major = major

    def display(self):
        super().display()
        print(f"Major: {self.major}")
#Creating objects
student1 = Student("Mary", 14, "S001")
student2 = PrimaryStudent("Wanjiku", 10, "P123", "5th Grade")
student3 = HighSchoolStudent("Brian", 16, "H456", "10th Grade", "Science")

#Displaying details
student1.display()
student2.display()
student3.display()

