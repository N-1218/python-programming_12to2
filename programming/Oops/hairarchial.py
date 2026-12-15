class G_Father():
    def display(self):
        print("G_Father class")

class Father(G_Father):
    def display(self):
        print("father class")
        return super().display()


class Kaka(G_Father):
    def display(self):
        print("uncle")
        return super().display()        

# ob=Father()
# ob.display()


u=Kaka()
u.display()