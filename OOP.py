class Student():
    school_name="Blue Bell Academy"

    def __init__(self,name,grade):
        self.name = name
        self.grade = grade

    def showdetails(self):   
        print(f"This is {self.name} from {Student.school_name}, Grade = {self.grade}")

    @classmethod
     
    def change_school(cls,new_school):
         cls.school_name= new_school

    @staticmethod 

    def is_passing(grade):
        return grade > 38
    
s1 = Student("Pujitha",56) 
s2 = Student("Pinki",57)

s1.showdetails()
s2.showdetails()

print("Is Pujitha passing",Student.is_passing(s1.grade))
print("Is Pinki passing",Student.is_passing(s2.grade))

Student.change_school("Khan Academy")

s1.showdetails()
s2.showdetails()



    