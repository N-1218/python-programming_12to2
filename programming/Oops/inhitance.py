class Father():
    name=None
    age=None
    lastname=None
    def details(self, name, age,lastname):
        self.name=name
        self.age=age
        self.lastname=lastname
        print("father name is : ",self.name)
        print("Father Age is : ",self.age)
        print("lastname is : ",self.lastname)

    # def behaviour(self):
    #     print("Father Class")



class Son(Father):

    son_name=None
    son_age=None

    def son_details(self, son_name,son_age):
        # super().details("santosh",22,"Malusare")
        print("----------------------------")
        self.son_name=son_name
        self.son_age=son_age
        print("My name is ",self.son_name,self.name,self.lastname)
        print("my age is ",self.son_age)
    # def behaviour(self):
    #     super().behaviour()
    #     print("child Class")

    # def childbehave(self):
    #     print("child class")

obj=Son()
obj.details("santosh",22,"Malusare")

obj.son_details("Namrata",11)

           