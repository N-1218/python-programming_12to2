#multi-level inheritance

class GrandFather():
    name=None
    last_name=None
    def details(self, name,last_name):
        self.name=name
        self.last_name=last_name
        print("GrandFather name is ",self.name)
        print("Last name is ",self.last_name)




class Father(GrandFather):
    f_name=None
    def f_details(self, f_name):
        super().details("abc","patil")
        self.f_name=f_name
        print("Father name is ",self.f_name)
        print("last name is ",self.last_name)

class Son(Father):
    s_name=None 
    def s_details(self,s_name):
        super().f_details("xyz")
        self.s_name=s_name
        print("my name is ",self.s_name,self.f_name,self.last_name)



# obj=Father()
# obj.f_details("xyz")   


obj=Son()
obj.s_details("ggg")
