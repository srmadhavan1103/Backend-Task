class student:
    def getdetails(self):
        self.id=int(input("Enter the student id: "))
        self.name=input("Enter the student name: ")
        self.sub1=int(input("Enter the sub1 mark: "))
        self.sub2=int(input("Enter the sub2 mark: "))
        self.sub3=int(input("Enter the sub3 mark: "))
        self.sub4=int(input("Enter the sub4 mark: "))
        self.sub5=int(input("Enter the sub5 mark: "))
    def display(self):
        total_mark=self.sub1+self.sub2+self.sub3+self.sub4+self.sub5
        avg=total_mark//5
        print("Student id:",self.id)
        print("Student name:",self.name)
        print("Total mark:",total_mark)
        print("Average mark:",avg)
temp=student()
temp.getdetails()
temp.display()