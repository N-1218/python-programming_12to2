class Employee():
    def work(self):
        print("Python Developer")
class Employee1():
    def work(self):
        print("JavaDevloper")
class Employee2():
    def work(self):
        print("Data Sci and Data Analyst")

company=[Employee1(),Employee2(),Employee()]
for emp in company:
    emp.work()

