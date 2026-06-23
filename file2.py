class Person:
    def survive(self):
        print("survives")
class Teacher(Person):
    def teach(self):
        print("teaching")
class Student(Person):
    def study(self):
        print("studying")
class TeachingAssistant(Teacher, Student):
    def assist(self):
        print("Assisting")
ta=TeachingAssistant()
ta.survive()
ta.teach()
ta.study()
ta.assist()
print(TeachingAssistant.__mro__)
