class Parent():
    def display(self):
        print("Parent method Overloading")


class Child():
    def display(self,name):
        self.name=name
        print("Child method Overloading ",self.name)

class Child2():
    def display(self,name,age):
        self.name=name
        self.age=age
        print("child display ",self.name,self.age)

child=Child()
child.display("sakshi")
parent=Parent()
parent.display()
child2=Child2()
child2.display("anushka",89)