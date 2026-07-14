class Student:

    def __init__(self, name, marks):
        self.marks = marks
        self.name = name

    def __eq__(self, other):
        return self.marks == other.marks

s1 = Student("Ishan", 87)
s2 = Student("Jamaal", 90)
print(s1 == s2)
