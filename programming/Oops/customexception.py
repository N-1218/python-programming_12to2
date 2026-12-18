# class InvalidAgeError(Exception):
#     pass

# age= int(input("Enter age: "))
# try:
#   if age<18:
#     raise InvalidAgeError("age must be 18 above")
#   print("you are in ")

# except InvalidAgeError as e:
#    print("Error",e)
# except TypeError :
#    print("add numbers only")
# finally :
#    print("program end")



#With Parameter
class InvalidAgeError(Exception):
    def __init__(self, age):
       self.age=age
       super().__init__("Invalid age",{age},"age must be above 18")

age= int(input("Enter age: "))
try:
  if age<18:
    raise InvalidAgeError(age)
  print("you are in ")

except InvalidAgeError as e:
   print("Error:",e)
except TypeError :
   print("add numbers only")
finally :
   print("program end")
      
