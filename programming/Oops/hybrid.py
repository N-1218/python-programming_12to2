class A():
    print("class A")

class B(A):
    print("class B")

class C(A):
    print("class C")
 
class D(A,B,C):
    print("class D")


obj=D() 




