#Constructor Inheritance


class Father():
    def __init__(self,name):
        self.name=name
        print("Father Constructor")


class Son(Father):
    def __init__(self, name):
        super().__init__(name)
        self.name=name
         
        print("Son Constructor") 


obj=Son("namrata")
print(obj.name)

