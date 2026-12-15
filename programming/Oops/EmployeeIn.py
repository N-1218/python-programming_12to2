class Company():
    company_name="tech"
    def __init__(self,name):
        self.company_name=name
        print("Company Constructor")


class Employee(Company):
    e_name=None
    def __init__(self, e_name):
        self.e_name=e_name
        super().__init__(self.company_name)
        print("employee name : ",self.e_name)
        print("-------------------------------------------")
        
emp=Employee("sonal")
emp1=Employee("tej")
emp2=Employee("anushka")
emp3=Employee("Kailas")
print(emp.company_name)

       

