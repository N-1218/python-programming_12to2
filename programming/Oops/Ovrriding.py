class Company():
    def display(self):
        print("Company class")
class Emp(Company):
    def display(self):
        super().display()
        print("Emp class")
    def print(self):
        print("print statemnt")

emp=Emp()
emp.display()

