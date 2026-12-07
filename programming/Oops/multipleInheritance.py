#multiple Inheritance

class Father():
    def details(self):
        print("father class")

class Mother():
    def m_details(self):

        print("Mother class")


class Son(Father,Mother):
    def s_details(self):
        super().details()
        super().m_details()
        print("child class")                


obj=Son()
obj.s_details()        