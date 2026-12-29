#virtual function 

class Developer1:
    def drawcircle(self):
        print("Developer1: Drawing Circle")

    def drawsquare(self):
        print("Developer1: Drawing Square")


class Developer2(Developer1):
    def drawcircle(self):
        print("Developer2: New Circle Design")


class Developer3(Developer1):
    def drawcircle(self):
        print("Developer3: Advanced Circle Design")


obj1 = Developer1()
obj2 = Developer2()
obj3 = Developer3()

obj1.drawcircle()
obj2.drawcircle()
obj3.drawcircle()

obj2.drawsquare()




#Abstractmethod


from abc import ABC, abstractmethod

class iHospital(ABC):

    @abstractmethod
    def treatment(self):
        pass

    @abstractmethod
    def billing(self):
        pass


class apollo(iHospital):

    def treatment(self):
        print(" Apollo - Advanced Treatment ")

    def billing(self):
        print(" Apollo - Minimum bill 5000 ")


class vijaya(iHospital):

    def treatment(self):
        print(" Vijaya - Normal Treatment ")

    def billing(self):
        print(" Vijaya - Minimum bill 3000 ")


a = apollo()
v = vijaya()

a.treatment()
v.treatment()

a.billing()
v.billing()
