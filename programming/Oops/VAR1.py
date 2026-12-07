class A:
    __b=""
    def setb(self,b):
        self.__b=b
    def getb(self):
        return self.__b

a=A()
a.setb("hello")
print(a.getb())  


# caa=A()
# caa.b="hello"
# print(caa.b)  