class student: 
    name = input("Enter name: ")
    age = 20
    schoolclass = "10th B"
    classteacher = "Priya Srivastava Ma'am"

    #function
    def show_Details(self):
        print("The detals of student are:")
        print("Name :",self.name)
        print("Age :", self.age)
        print("School Class :", self.schoolclass)
        print("Class Teacher :", self.classteacher)

    #function to change details
    def change_details(self):
        print("\n\nPlease update your age: ")
        self.age = int(input())
        print("\n Details updated")



#creating object of class
student_1 = student()
student_1.show_Details()

print("\n")
# Callinng method to Cng details
print("Chg students details:")
student_1.show_Details()


print("\nAge of student : ", student.age)
print("Class teacher : ", student.classteacher,"\n")
print("School class : ", student.schoolclass, "\n")