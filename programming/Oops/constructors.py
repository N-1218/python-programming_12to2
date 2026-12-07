class Employee:
   
#    def __init__(self):
#      print("non para constructor")


#    def __init__(self, name,course):
#     self.name=name
#     self.course=course
#     print(" para constructor")

 def __init__(self, name,job):
        self.name=name
        self.course=job
        

 def print(self,salary):
     print("display function ")
     return self.name, self.course,salary

    # def display(self):
    #     print("display function ")


 
 
# emp=Employee()
emp1=Employee("namrata","python developer")
print(emp1.name)
print(emp1.course)
print(emp1.print(50000))


# emp2=Employee("sonal","java developer")
# print(emp2.name)
# print(emp2.course)
