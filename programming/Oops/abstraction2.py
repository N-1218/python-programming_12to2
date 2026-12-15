from abc import ABC,abstractmethod
class Parent(ABC):
    def __init__(self,name):
        self.name=name

    @abstractmethod
    def display(self):
        pass

class Child(Parent):
    def display(self):
        super().display()
        print("hello ")

child=Child("namrata")
child.display()        