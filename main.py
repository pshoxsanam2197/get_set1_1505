# 13-m
class School:
    def __init__(self,name, students):
        self.name = name
        self.__studnets = students

    def get_studnets(self):
        return self.__studnets

    def set_students(self, new_students):
        self.__studnets = new_students

s1 = School('45-maktab', 800)
print(s1.name)
print(s1.get_studnets())

s1.set_students(1000)
print(s1.get_studnets())
