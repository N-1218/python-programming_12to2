class Dog():
    def speak(self):
        print("bark")

class Cat():
    def speak(self):
        print("Meowwwwww")

class Cow():
    def speak(self):
        print("moooooooooo")


animal=[Dog(),Cat(),Cow()]    
                   
for animals in animal:
    animals.speak()
