class dev1:
    def drawcircle(self):
        print("The circle is drawed" )
    def drawsquare(self):
        print("The squre is drawed")
class dev2(dev1):
    def drawcircle(self):
        print("The new circle is drawed" )
    pass

temp=dev2()
temp.drawcircle()
temp.drawsquare()


from abc import ABC,abstractmethod
class ibank(ABC):
    @abstractmethod
    def deposit(self):
        pass
    def withdraw(self):
        pass
class hdfc(ibank):
    def deposit(self):
        print("Min 5000")
    def withdraw(self):
        print("Min 500")
class icici(ibank):
    def deposit(self):
        print("Min 5000")
    def withdraw(self):
        print("Min 500")
temp=hdfc()
temp1=icici()

temp.deposit()
temp.withdraw()
temp1.deposit()
temp1.withdraw()

