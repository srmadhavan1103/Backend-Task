class class1:
    def initialize(self):
        self.a=100
        self.b=50
    def add(self):
        self.c=self.a+self.b
        print("The addition is",self.c)
class class2(class1):
    def sub(self):
        self.c=self.a-self.b
        print("The sub is",self.c)
class class3(class2):
    def mul(self):
        self.c=self.a*self.b
        print("The mul is",self.c)
temp=class3()
temp.initialize()
temp.add()
temp.sub()
temp.mul()