from abc import ABC ,abstractmethod
class Parent(ABC):
    @abstractmethod
    def display(self):
        pass

class Child(Parent):
    def display(self):
        # super().display()
        print("child display")    



child=Child()
child.display()
# parent=Parent()
# parent.display()    