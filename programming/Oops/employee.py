class Employee:
    # def setempid(self,empid):
    #     self.__empid=empid

    # def getempid(self):
    #     return self.__empid

    def __init__(self,empid):
     self.__empid=empid

@property
def emp(self):
    return self.__empid

@emp.setter
def empid(self, empid):
    self.__empid = empid


e=Employee(2)

print(e.empid)
e.empid=100
print(e.empid)




# employee=Employee() 
# employee.setempid(100)
# print(employee.getempid())       